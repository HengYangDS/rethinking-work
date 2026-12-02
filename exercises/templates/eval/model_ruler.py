"""A ruler that reaches a model: one task, a standard written down first, two briefs.

Task: write one DuckDB query that lists where a research snapshot differs from what the source
held at the cutoff. Standard: the query's output equals the case's expected-differences.csv,
line by line. The two briefs in briefs/ differ by one paragraph, the one that states the columns.

    python3 model_ruler.py --case <historical-snapshot directory> --check
    python3 model_ruler.py --case <historical-snapshot directory> --ask 3
    python3 model_ruler.py --case <historical-snapshot directory> --score <query file>

--check calls no model: it scores queries/known-good.sql and queries/known-bad.sql and exits 0
only when the first passes and the second fails. --ask N gives each brief to the host N times
(`claude -p`, no tools), scores each returned query, prints the passes and the host's cost
estimate, and writes the queries and a results.tsv under ./runs, replacing results.tsv and the
queries of the same numbers from an earlier run. Arguments after `--` go to the host unchanged,
for example `-- --model <id>`. --score scores one file, a query or an answer that holds one,
written by anyone, and exits 0 only when it passes.

A returned query runs only after the three tables are loaded and DuckDB's safe mode is switched
on, in a directory of its own that is removed afterwards: it reads the tables and no file of the
case, starts no command and leaves nothing behind. A query that prints anything on standard
error fails, whatever else it printed, and so does one that runs for more than a minute.
"""

import argparse
import json
import pathlib
import re
import subprocess
import sys
import tempfile

HERE = pathlib.Path(__file__).resolve().parent
TABLES = {
    "source_observations": (
        "source-observations.csv",
        "{'row_no': 'BIGINT', 'security_id': 'VARCHAR', 'event_date': 'DATE', "
        "'published_at': 'TIMESTAMPTZ', 'ingested_at': 'TIMESTAMPTZ', 'revision': 'INTEGER', "
        "'return_bps': 'BIGINT'}",
    ),
    "universe": ("universe.csv", "{'security_id': 'VARCHAR'}"),
    "research_snapshot": (
        "research-snapshot.csv",
        "{'security_id': 'VARCHAR', 'event_date': 'DATE', 'return_bps': 'BIGINT'}",
    ),
}


class Missing(Exception):
    """A program the ruler starts is not installed."""


def start(program, *arguments, cwd, timeout):
    try:
        return subprocess.run(
            [program, *arguments],
            cwd=cwd,
            stdin=subprocess.DEVNULL,
            capture_output=True,
            text=True,
            timeout=timeout,
        )
    except FileNotFoundError:
        raise Missing(program) from None


def load(case):
    """The statements that load the case's three CSV files as tables, by absolute path."""
    case = pathlib.Path(case).resolve()
    return "SET TimeZone = 'UTC'; " + " ".join(
        "CREATE TABLE {} AS FROM read_csv('{}', header = true, columns = {});".format(
            table, str(case / name).replace("'", "''"), columns
        )
        for table, (name, columns) in TABLES.items()
    )


def extract(answer):
    """The query in an answer: its first fenced block when it has one, else the whole text."""
    block = re.search(r"```[^\n]*\n(.*?)(?:```|\Z)", answer, re.DOTALL)
    return (block.group(1) if block else answer).strip()


def score(case, sql):
    """(passed, reason) for one query against the case's expected differences."""
    if not sql.strip():
        return False, "no query"
    options = ("-no-agent", "-csv", "-nullvalue", "NULL")
    # Safe mode still lets a query write under .tmp in the working directory, so that directory
    # is one of the run's own.
    with tempfile.TemporaryDirectory() as scratch:
        try:
            run = start(
                "duckdb",
                *options,
                "-c",
                load(case),
                "-c",
                ".safe_mode",
                "-c",
                sql,
                cwd=scratch,
                timeout=60,
            )
        except subprocess.TimeoutExpired:
            return False, "query timed out"
    if run.returncode != 0 or run.stderr.strip():
        return False, "query failed: " + (run.stderr.strip().splitlines() or ["no message"])[0][:80]
    got = run.stdout.splitlines()
    want = (pathlib.Path(case) / "expected-differences.csv").read_text().splitlines()
    if got == want:
        return True, "same as expected"
    return False, "columns differ" if got[:1] != want[:1] else "rows differ"


def ask(brief, host_arguments):
    """(answer, cost in USD or None) of one headless host run without tools, in an empty
    directory."""
    options = (
        "--tools",
        "",
        "--strict-mcp-config",
        "--disallowedTools",
        "mcp__*",
        "--output-format",
        "json",
        *host_arguments,
    )
    with tempfile.TemporaryDirectory() as empty:
        try:
            run = start("claude", "-p", brief, *options, cwd=empty, timeout=180)
            reply = json.loads(run.stdout)
        except (subprocess.TimeoutExpired, ValueError):
            return "", None
    if not isinstance(reply, dict):
        return "", None
    # A host that reports an error (not signed in, a refused call) has given no answer.
    answer = "" if reply.get("is_error") else str(reply.get("result") or "")
    cost = reply.get("total_cost_usd")
    return answer, None if cost is None else float(cost)


def check(case):
    verdicts = []
    for name, expected in (("known-good", True), ("known-bad", False)):
        passed, reason = score(case, (HERE / "queries" / f"{name}.sql").read_text())
        verdicts.append(passed == expected)
        verdict, wanted = ("pass" if value else "fail" for value in (passed, expected))
        print(f"{name:<12}{verdict}  ({reason}; should {wanted})")
    return 0 if all(verdicts) else 1


def measure(case, repeats, host_arguments):
    runs = pathlib.Path("runs")
    runs.mkdir(exist_ok=True)
    with (runs / "results.tsv").open("w") as results:
        print("brief\trun\tverdict\treason\tcost_usd", file=results, flush=True)
        for path in sorted((HERE / "briefs").glob("*.txt")):
            passes, cost, unknown = 0, 0.0, 0
            for number in range(1, repeats + 1):
                answer, spent = ask(path.read_text(), host_arguments)
                sql = extract(answer)
                (runs / f"{path.stem}-{number}.sql").write_text(sql + "\n")
                passed, reason = score(case, sql) if answer else (False, "no answer from the host")
                passes, unknown = passes + passed, unknown + (spent is None)
                cost += spent or 0
                shown = "unknown" if spent is None else f"{spent:.4f}"
                verdict = "pass" if passed else "fail"
                print(
                    f"{path.stem}\t{number}\t{verdict}\t{reason}\t{shown}",
                    file=results,
                    flush=True,
                )
                print(f"{path.stem:<16}{number}  {verdict}  ({reason})", flush=True)
            plural = "s" if unknown > 1 else ""
            least = "at least " if unknown else ""
            note = f"; cost unknown for {unknown} call{plural}" if unknown else ""
            print(
                f"{path.stem:<16}{passes}/{repeats} passed, "
                f"{least}{cost:.2f} USD (host's estimate){note}",
                flush=True,
            )
    return 0


def main(arguments):
    host_arguments = []
    if "--" in arguments:
        cut = arguments.index("--")
        arguments, host_arguments = arguments[:cut], arguments[cut + 1 :]
    parser = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    parser.add_argument(
        "--case", required=True, help="the pack's cases/historical-snapshot directory"
    )
    mode = parser.add_mutually_exclusive_group(required=True)
    mode.add_argument(
        "--check", action="store_true", help="score the two known queries; no model is called"
    )
    mode.add_argument(
        "--ask",
        type=int,
        metavar="N",
        help="give each brief to the host N times; calls a model and costs money",
    )
    mode.add_argument(
        "--score",
        metavar="FILE",
        help="score one query, or an answer that holds one; no model is called",
    )
    options = parser.parse_args(arguments)
    if not (pathlib.Path(options.case) / "expected-differences.csv").is_file():
        parser.error(f"{options.case} is not the historical-snapshot case directory")
    if options.score and not pathlib.Path(options.score).is_file():
        parser.error(f"{options.score} not found")
    if options.ask is not None and options.ask < 1:
        parser.error("--ask needs a number of at least 1")
    try:
        if options.check:
            return check(options.case)
        if options.score:
            passed, reason = score(options.case, extract(pathlib.Path(options.score).read_text()))
            print(f"{'pass' if passed else 'fail'}  ({reason})")
            return 0 if passed else 1
        return measure(options.case, options.ask, host_arguments)
    except Missing as missing:
        print(f"{missing} is not installed or not on the PATH", file=sys.stderr)
        return 2


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
