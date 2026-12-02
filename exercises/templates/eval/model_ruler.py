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
import shutil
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
    """The statements that load the case's three CSV files as tables, by absolute path, with
    bounds on what a returned query may take of the machine."""
    case = pathlib.Path(case).resolve()
    settings = (
        "SET threads = 2; SET memory_limit = '2GB'; SET max_temp_directory_size = '2GB'; "
        "SET TimeZone = 'UTC'; "
    )
    return settings + " ".join(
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
    # -no-init: a reader's own ~/.duckdbrc would print on standard error and fail every query.
    options = ("-no-agent", "-no-init", "-csv", "-nullvalue", "NULL")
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
    if not got:
        return False, "no output"
    want = (pathlib.Path(case) / "expected-differences.csv").read_text().splitlines()
    if got == want:
        return True, "same as expected"
    return False, "columns differ" if got[:1] != want[:1] else "rows differ"


def ask(brief, host_arguments):
    """(answer, cost in USD or None, the host's message when there is no answer) of one headless
    host run without tools, in an empty directory."""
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
        except subprocess.TimeoutExpired:
            return "", None, ""
    try:
        reply = json.loads(run.stdout)
    except ValueError:
        reply = None
    if not isinstance(reply, dict):
        return "", None, first_line(run.stderr) or first_line(run.stdout)
    cost = reply.get("total_cost_usd")
    cost = None if cost is None else float(cost)
    # A host that reports an error (not signed in, a refused call) has given no answer.
    if reply.get("is_error"):
        return "", cost, first_line(str(reply.get("result") or ""))
    return str(reply.get("result") or ""), cost, ""


def first_line(text):
    lines = text.strip().splitlines()
    return lines[0][:80] if lines else ""


def check(case):
    verdicts = []
    # The known-bad query has the right columns and the wrong rows; failing for another reason
    # (a parse error, say) would not show that the ruler tells a near miss from the right query.
    for name, expected, because in (
        ("known-good", True, "same as expected"),
        ("known-bad", False, "rows differ"),
    ):
        passed, reason = score(case, (HERE / "queries" / f"{name}.sql").read_text())
        verdicts.append(passed == expected and reason == because)
        verdict, wanted = ("pass" if value else "fail" for value in (passed, expected))
        if not verdicts[-1]:
            wanted += f" with {because}"
        print(f"{name:<12}{verdict}  ({reason}; should {wanted})")
    return 0 if all(verdicts) else 1


def measure(case, repeats, host_arguments):
    # Nothing is written and no call is made until both programs are there and the ruler scores.
    for program in ("claude", "duckdb"):
        if shutil.which(program) is None:
            raise Missing(program)
    passed, reason = score(case, (HERE / "queries" / "known-good.sql").read_text())
    if not passed:
        print(f"the ruler cannot score here: known-good {reason}", file=sys.stderr)
        return 1
    answered = 0
    runs = pathlib.Path("runs")
    runs.mkdir(exist_ok=True)
    with (runs / "results.tsv").open("w") as results:
        print("brief\trun\tverdict\treason\tcost_usd", file=results, flush=True)
        for path in sorted((HERE / "briefs").glob("*.txt")):
            passes, cost, unknown, silent = 0, 0.0, 0, 0
            for number in range(1, repeats + 1):
                answer, spent, why = ask(path.read_text(), host_arguments)
                sql = extract(answer)
                (runs / f"{path.stem}-{number}.sql").write_text(sql + "\n")
                if answer:
                    passed, reason = score(case, sql)
                else:
                    passed = False
                    reason = "no answer from the host" + (f": {why}" if why else "")
                passes, unknown = passes + passed, unknown + (spent is None)
                answered, silent = answered + bool(answer), silent + (not answer)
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
            note += f"; {silent} without an answer" if silent else ""
            print(
                f"{path.stem:<16}{passes}/{repeats} passed, "
                f"{least}{cost:.2f} USD (host's estimate){note}",
                flush=True,
            )
    return 0 if answered else 1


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
