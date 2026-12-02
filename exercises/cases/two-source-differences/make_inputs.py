"""Write this case's six input files from its formula.

Usage: python3 -I make_inputs.py <directory>

Two invented vendors record the same closes by different conventions. Source A: four decimals,
unadjusted, the last close repeated on a suspended day, a security's rows ending on its last
trading day. Source B: two decimals, history back-adjusted by the ratio of each split whose
ex-date falls on or before the day the file was built, an empty close on a suspended day, and
only the securities on the list of the day the file was built. One close in B's first batch is
a whole unit above what B's conventions give and belongs to none of them.
Prices come from a fixed formula, so every run writes the same files. All values are invented.
"""

import csv
import pathlib
import sys
from datetime import date, timedelta
from decimal import ROUND_HALF_UP, Decimal

SECURITIES = [f"T{number:02d}" for number in range(1, 9)]
FOUR_PLACES, TWO_PLACES = Decimal("0.0001"), Decimal("0.01")


def weekdays(first, count):
    day, days = first, []
    while len(days) < count:
        if day.weekday() < 5:
            days.append(day)
        day += timedelta(days=1)
    return days


DAYS = weekdays(date(2026, 3, 2), 15)
BATCHES = {"": DAYS[:10], "next": DAYS[10:]}
# (security, kind, first day, last day, ratio). A split takes effect on its first day; a
# delisting's first day is the last trading day.
EVENTS = {
    "": [
        ("T03", "suspension", date(2026, 3, 10), date(2026, 3, 11), ""),
        ("T05", "split", date(2026, 3, 11), None, "2"),
        ("T07", "delisting", date(2026, 3, 6), None, ""),
    ],
    "next": [
        ("T02", "suspension", date(2026, 3, 18), date(2026, 3, 18), ""),
        ("T06", "split", date(2026, 3, 19), None, "5"),
        ("T04", "delisting", date(2026, 3, 17), None, ""),
    ],
}
ALL_EVENTS = EVENTS[""] + EVENTS["next"]
# B's close for this security and day is one unit too high; no convention explains it.
WRONG = ("T08", date(2026, 3, 5))


def events(security, kind):
    return [event for event in ALL_EVENTS if event[0] == security and event[1] == kind]


def traded(security, day):
    return not any(first <= day <= last for _, _, first, last, _ in events(security, "suspension"))


def listed(security, day):
    return not any(
        day > last_trading_day for _, _, last_trading_day, _, _ in events(security, "delisting")
    )


def traded_close(security, day):
    """The close as traded: the formula's price, divided by every split already in effect."""
    number, position = int(security[1:]), DAYS.index(day)
    price = Decimal(10 + 7 * number) * (1 + Decimal((number * 3 + position * 5) % 13 - 6) / 1000)
    for _, _, ex_date, _, ratio in events(security, "split"):
        if day >= ex_date:
            price /= Decimal(ratio)
    return price


def close_a(security, day):
    while not traded(security, day):
        if day == DAYS[0]:
            raise ValueError(f"{security} has no traded day on or before {day}")
        day = DAYS[DAYS.index(day) - 1]
    return traded_close(security, day).quantize(FOUR_PLACES, ROUND_HALF_UP)


def close_b(security, day, built):
    """B as built on the day `built`: back-adjusted for the splits whose ex-date has come by
    then."""
    if not traded(security, day):
        return ""
    price = close_a(security, day)
    for _, _, ex_date, _, ratio in events(security, "split"):
        if day < ex_date <= built:
            price /= Decimal(ratio)
    price = price.quantize(TWO_PLACES, ROUND_HALF_UP)
    return price + 1 if (security, day) == WRONG else price


def write(path, header, rows):
    with path.open("w", newline="") as file:
        csv.writer(file, lineterminator="\n").writerows([header, *rows])


def main(directory):
    closes = ["security_id", "trade_date", "close"]
    for name, days in BATCHES.items():
        folder, built = directory / name, days[-1]
        folder.mkdir(parents=True, exist_ok=True)
        write(
            folder / "source-a.csv",
            closes,
            [
                [security, day.isoformat(), close_a(security, day)]
                for security in SECURITIES
                for day in days
                if listed(security, day)
            ],
        )
        write(
            folder / "source-b.csv",
            closes,
            [
                [security, day.isoformat(), close_b(security, day, built)]
                for security in SECURITIES
                if listed(security, built)
                for day in days
            ],
        )
        write(
            folder / "reference-events.csv",
            ["security_id", "event", "first_date", "last_date", "ratio"],
            [
                [security, kind, first.isoformat(), last.isoformat() if last else "", ratio]
                for security, kind, first, last, ratio in EVENTS[name]
            ],
        )


if __name__ == "__main__":
    main(pathlib.Path(sys.argv[1]))
