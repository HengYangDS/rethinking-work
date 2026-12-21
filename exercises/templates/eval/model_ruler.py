"""A ruler that reaches a model: three tasks, each with a standard written down first.

Each task asks for one DuckDB query on the historical-snapshot case, and its standard is a CSV
file the case wrote before any run, which the query's output must equal line by line:

- differences: where the research snapshot differs from what the source held at the cutoff
  (expected-differences.csv). The two briefs in briefs/ are written for this task and differ by
  one paragraph, the one that states the columns.
- quality: what is reported apart from the differences: a return missing at the cutoff, a
  security with no row at the cutoff, one outside the universe (expected-quality.csv).
- values: each security in the universe with the return available at the cutoff
  (expected-values.csv).

    python3 model_ruler.py [--json] --case <historical-snapshot> --check
    python3 model_ruler.py [--json] --case <historical-snapshot> --ask 3
    python3 model_ruler.py [--json] --case <historical-snapshot> --task values --score FILE

--check calls no model: for each task it scores the task's known-good and known-bad queries in
queries/ and exits 0 only when every known-good passes and every known-bad fails with rows
differ. --ask N gives each brief to the host N times
(`claude -p`, no tools), scores each returned query, writes each call's verdict as an info log
record on standard error, prints the passes and the host's cost estimate, and writes the queries
and a results.tsv under ./runs, after removing every .sql file there, an earlier run's or the
reader's. Arguments after `--` go to the host unchanged, for example `-- --model <id>`. --score
scores one file, a query or an answer that holds one, written by anyone, against the task --task
names (differences when none is named), and exits 0 only when it passes.

Every command prints one result through presentation.py beside it: a human frame, or the JSON
document with --json. A refusal is a result with one problem and exits 2.

A returned query runs only after the three tables are loaded and DuckDB's safe mode is switched
on, in a directory of its own that is removed afterwards: it reads the tables and no file of the
case, starts no command and leaves nothing behind. A query that prints anything on standard
error fails, whatever else it printed, and so does one that runs for more than a minute.
"""

import errno
import json
import math
import pathlib
import re
import shutil
import subprocess
import sys
import tempfile
import threading

# The ruler runs under `python -I`, which leaves its own folder off `sys.path`; it is added so the
# presentation module beside it imports.
if __package__ in (None, ""):
    sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))

import presentation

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


# Each task: its standard in the case directory, and its known-good and known-bad queries in
# queries/. A known-bad query has the right columns and the wrong rows; failing for another
# reason (a parse error, say) would not show that the ruler tells a near miss from the right one.
TASKS = {
    "differences": ("expected-differences.csv", "known-good.sql", "known-bad.sql"),
    "quality": ("expected-quality.csv", "quality-good.sql", "quality-bad.sql"),
    "values": ("expected-values.csv", "values-good.sql", "values-bad.sql"),
}


# The two briefs the differences task compares; they differ by the paragraph that states columns.
BRIEFS = ("columns-open", "columns-stated")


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
            encoding="utf-8",
            errors="replace",
            timeout=timeout,
        )
    except FileNotFoundError:
        raise Missing(program) from None


OUTPUT_LIMIT = 4 * 1024 * 1024


def capped(program, arguments, cwd, timeout, limit=OUTPUT_LIMIT):
    """Run a program reading its output up to `limit` bytes; past it the program is stopped.
    DuckDB's memory limit does not bound this process, so a query that returns millions of rows
    would otherwise fill memory here instead of failing that one query."""
    try:
        proc = subprocess.Popen(
            [program, *arguments],
            cwd=cwd,
            stdin=subprocess.DEVNULL,
            stdout=subprocess.PIPE,
            stderr=subprocess.PIPE,
        )
    except FileNotFoundError:
        raise Missing(program) from None
    buffers = {"out": bytearray(), "err": bytearray()}
    over = threading.Event()

    def pump(stream, buffer):
        while chunk := stream.read(65536):
            if len(buffers["out"]) + len(buffers["err"]) + len(chunk) > limit:
                over.set()
                proc.kill()
                return
            buffer.extend(chunk)

    readers = [
        threading.Thread(target=pump, args=(proc.stdout, buffers["out"])),
        threading.Thread(target=pump, args=(proc.stderr, buffers["err"])),
    ]
    for reader in readers:
        reader.start()
    try:
        code = proc.wait(timeout=timeout)
    except subprocess.TimeoutExpired:
        proc.kill()
        proc.wait()
        raise
    for reader in readers:
        reader.join()
    out = buffers["out"].decode("utf-8", "replace")
    err = buffers["err"].decode("utf-8", "replace")
    if over.is_set():
        return subprocess.CompletedProcess(arguments, code, out, err + "\noutput too large")
    return subprocess.CompletedProcess(arguments, code, out, err)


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
    """The query in an answer: its first fenced block when it has one, else the whole text.
    A fence counts only on a line of its own, so backticks inside raw SQL do not end a block."""
    block = re.search(r"(?m)^[ \t]*```[^\n]*\n(.*?)(?:^[ \t]*```|\Z)", answer, re.DOTALL)
    return (block.group(1) if block else answer).strip()


def score(case, sql, task="differences"):
    """(passed, reason) for one query against the standard of one task."""
    if not sql.strip():
        return False, "no query"
    if "\x00" in sql:
        return False, "query contains a NUL character"
    # -no-init: a reader's own ~/.duckdbrc would print on standard error and fail every query.
    options = ("-no-agent", "-no-init", "-csv", "-nullvalue", "NULL")
    # Safe mode still lets a query write under .tmp in the working directory, so that directory
    # is one of the run's own.
    with tempfile.TemporaryDirectory() as scratch:
        try:
            run = capped(
                "duckdb",
                [*options, "-c", load(case), "-c", ".safe_mode", "-c", sql],
                cwd=scratch,
                timeout=60,
            )
        except subprocess.TimeoutExpired:
            return False, "query timed out"
        except OSError as error:
            if error.errno == errno.E2BIG:
                return False, "query too long to pass as one argument"
            raise
    if run.returncode != 0 or run.stderr.strip():
        return False, "query failed: " + (run.stderr.strip().splitlines() or ["no message"])[0][:80]
    got = run.stdout.splitlines()
    if not got:
        return False, "no output"
    want = (pathlib.Path(case) / TASKS[task][0]).read_text(encoding="utf-8").splitlines()
    if got == want:
        return True, "same as expected"
    return False, "columns differ" if got[:1] != want[:1] else "rows differ"


# How long one headless host call may take before it is stopped and reported as timed out.
ASK_TIMEOUT = 180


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
            run = start("claude", "-p", brief, *options, cwd=empty, timeout=ASK_TIMEOUT)
        except subprocess.TimeoutExpired:
            return "", None, "timed out"
    try:
        reply = json.loads(run.stdout)
    except ValueError:
        reply = None
    if not isinstance(reply, dict):
        return "", None, first_line(run.stderr) or first_line(run.stdout)
    cost = reply.get("total_cost_usd")
    try:
        cost = None if cost is None else float(cost)
    except TypeError, ValueError, OverflowError:
        cost = None
    if cost is not None and not math.isfinite(cost):
        cost = None
    # A host that reports an error (not signed in, a refused call), or exits non-zero, has given
    # no answer; the cost it reports, if any, is still kept.
    if run.returncode != 0 or reply.get("is_error"):
        return (
            "",
            cost,
            first_line(str(reply.get("result") or "")) or first_line(run.stderr),
        )
    return str(reply.get("result") or ""), cost, ""


def first_line(text):
    lines = text.strip().splitlines()
    return lines[0][:80] if lines else ""


def check(case):
    rows = []
    lines = []
    verdicts = []
    for task, (_, good, bad) in TASKS.items():
        for name, query, expected, because in (
            ("known-good", good, True, "same as expected"),
            ("known-bad", bad, False, "rows differ"),
        ):
            passed, reason = score(
                case, (HERE / "queries" / query).read_text(encoding="utf-8"), task
            )
            verdicts.append(passed == expected and reason == because)
            verdict, wanted = ("pass" if value else "fail" for value in (passed, expected))
            if not verdicts[-1]:
                wanted += f" with {because}"
            rows.append(
                {
                    "task": task,
                    "name": name,
                    "verdict": verdict,
                    "reason": reason,
                    "should": wanted,
                }
            )
            lines.append(f"{task:<12}{name:<12}{verdict}  ({reason}; should {wanted})")
    ok = all(verdicts)
    return presentation.Result(
        command="model_ruler.py --check",
        ok=ok,
        status=0 if ok else 1,
        fields=(("checks", presentation.Section("checks", tuple(rows), tuple(lines))),),
    )


def measure(case, repeats, host_arguments):
    logger = presentation.configure("model_ruler.py")
    # Nothing is written and no call is made until both programs are there and the ruler scores.
    for program in ("claude", "duckdb"):
        if shutil.which(program) is None:
            raise Missing(program)
    passed, reason = score(case, (HERE / "queries" / "known-good.sql").read_text(encoding="utf-8"))
    if not passed:
        raise presentation.Refused(
            presentation.Problem(
                title="the ruler cannot score",
                evidence=f"the ruler cannot score here: known-good {reason}",
                impact="no call was made and nothing was written",
                fix="check that duckdb runs and the case holds its tables, then run again",
            ),
            status=2,
        )
    # Both briefs the comparison needs are read before anything is removed or written.
    missing = [name for name in BRIEFS if not (HERE / "briefs" / f"{name}.txt").is_file()]
    if missing:
        raise presentation.Refused(
            presentation.Problem(
                title="a brief is missing",
                evidence=f"briefs/ lacks {', '.join(f'{name}.txt' for name in missing)}",
                impact="no call was made and nothing was written",
                fix="restore the missing briefs beside the ruler and run the command again",
            ),
            status=2,
        )
    briefs = [
        (name, (HERE / "briefs" / f"{name}.txt").read_text(encoding="utf-8")) for name in BRIEFS
    ]
    answered = 0
    runs = pathlib.Path("runs")
    if runs.is_symlink():
        raise presentation.Refused(
            presentation.Problem(
                title="the runs folder is a symbolic link",
                evidence="the runs folder is a symbolic link;"
                " refusing to remove or write through it",
                impact="no call was made and nothing was written through the link",
                fix="remove the link and run the command again",
            ),
            status=2,
        )
    if runs.exists() and not runs.is_dir():
        raise presentation.Refused(
            presentation.Problem(
                title="the runs path is not a directory",
                evidence="the runs path is not a directory; refusing to replace it",
                impact="no call was made and the path was left as it was",
                fix="move the file out of the way and run the command again",
            ),
            status=2,
        )
    runs.mkdir(exist_ok=True)
    # The previous run's queries go before this one's arrive, so no reader takes an old query for
    # one the results.tsv beside it reports.
    for old in runs.glob("*.sql"):
        old.unlink()
    summary = []
    with (runs / "results.tsv").open("w", encoding="utf-8", newline="") as results:
        print("brief\trun\tverdict\treason\tcost_usd", file=results, flush=True)
        for stem, brief in briefs:
            passes, cost, unknown, silent = 0, 0.0, 0, 0
            for number in range(1, repeats + 1):
                answer, spent, why = ask(brief, host_arguments)
                sql = extract(answer)
                (runs / f"{stem}-{number}.sql").write_text(sql + "\n", encoding="utf-8")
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
                    f"{stem}\t{number}\t{verdict}\t{clean(reason)}\t{shown}",
                    file=results,
                    flush=True,
                )
                logger.info(
                    f"{stem} run {number}: {verdict} ({clean(reason)})",
                    extra={
                        "brief": stem,
                        "run": number,
                        "verdict": verdict,
                        "reason": clean(reason),
                        "cost_usd": spent,
                    },
                )
            summary.append(
                {
                    "brief": stem,
                    "passes": passes,
                    "repeats": repeats,
                    "cost_usd": cost if math.isfinite(cost) else None,
                    "unknown_cost": unknown,
                    "silent": silent,
                }
            )
    lines = tuple(_summary_line(row) for row in summary)
    return presentation.Result(
        command="model_ruler.py --ask",
        ok=answered > 0,
        status=0 if answered else 1,
        fields=(("briefs", presentation.Section("briefs", tuple(summary), lines)),),
    )


def _summary_line(row):
    """One brief's summary as the frame prints it: an overflowed total is unknown."""
    brief, passes, repeats = row["brief"], row["passes"], row["repeats"]
    if row["cost_usd"] is None:
        money = "cost unknown: the host's estimates overflow the total"
    else:
        margin = "at least " if row["unknown_cost"] else ""
        money = f"{margin}{row['cost_usd']:.2f} USD (host's estimate)"
        if row["unknown_cost"]:
            calls = "call" if row["unknown_cost"] == 1 else "calls"
            money += f"; cost unknown for {row['unknown_cost']} {calls}"
    if row["silent"]:
        money += f"; {row['silent']} without an answer"
    return f"{brief:<16}{passes}/{repeats} passed, {money}"


def clean(text):
    """One TSV field: tabs and line breaks, which a host's message may carry, become spaces."""
    return " ".join(text.split())


def report_score(case, path, task):
    try:
        answer = extract(pathlib.Path(path).read_text(encoding="utf-8"))
    except (OSError, UnicodeDecodeError) as bad:
        raise presentation.Refused(
            presentation.Problem(
                title="the query file cannot be read",
                evidence=f"{path}: {bad}",
                impact="nothing was scored",
                fix="pass a readable UTF-8 file holding a query or an answer, then run again",
            )
        ) from None
    passed, reason = score(case, answer, task)
    return presentation.Result(
        command="model_ruler.py --score",
        ok=passed,
        status=0 if passed else 1,
        fields=(("verdict", "pass" if passed else "fail"), ("reason", reason)),
    )


def main(arguments):
    host_arguments = []
    if "--" in arguments:
        cut = arguments.index("--")
        arguments, host_arguments = arguments[:cut], arguments[cut + 1 :]
    command = "model_ruler.py"
    parser = presentation.Parser(prog="model_ruler.py", description=__doc__.split("\n\n")[0])
    parser.add_argument(
        "--case", required=True, help="the pack's cases/historical-snapshot directory"
    )
    mode = parser.add_mutually_exclusive_group(required=True)
    mode.add_argument(
        "--check",
        action="store_true",
        help="score each task's known queries; no model is called",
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
    parser.add_argument(
        "--task",
        choices=TASKS,
        default="differences",
        help="the task --score scores against; the briefs --ask gives are for differences",
    )
    parser.add_argument(
        "--json",
        action="store_true",
        help="print the JSON document on standard output, and nothing else",
    )
    try:
        presentation.refuse_help(arguments)
        options = parser.parse_args(arguments)
        if not all(
            (pathlib.Path(options.case) / standard).is_file() for standard, *_ in TASKS.values()
        ):
            parser.error(f"{options.case} is not the historical-snapshot case directory")
        if options.ask is not None and options.task != "differences":
            parser.error("--ask gives the briefs, which are written for the differences task")
        if options.score is not None and not pathlib.Path(options.score).is_file():
            parser.error(f"{options.score!r} not found")
        if options.ask is not None and options.ask < 1:
            parser.error("--ask needs a number of at least 1")
        if options.check:
            command = "model_ruler.py --check"
            result = check(options.case)
        elif options.score is not None:
            command = "model_ruler.py --score"
            result = report_score(options.case, options.score, options.task)
        else:
            command = "model_ruler.py --ask"
            result = measure(options.case, options.ask, host_arguments)
        return presentation.emit(result, json_output=options.json)
    except presentation.Refused as refused:
        return presentation.emit(
            refused.result(command), json_output=presentation.wants_json(arguments)
        )
    except Missing as missing:
        refused = presentation.Refused(
            presentation.Problem(
                title=f"{missing} is not installed",
                evidence=f"{missing} is not installed or not on the PATH",
                impact="nothing was scored and no model was called",
                fix=f"install {missing} and put it on the PATH, then run the command again",
            ),
            status=2,
        )
        return presentation.emit(
            refused.result(command), json_output=presentation.wants_json(arguments)
        )


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
