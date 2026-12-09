import sys
from datetime import date, timedelta


def read_subscribers(path: str) -> list[list[str]]:
    with open(path) as file:
        lines: list[str] = file.read().strip().split("\n")
    subscribers: list[list[str]] = []
    for line in lines[1:]:
        subscribers.append(line.split(","))
    return subscribers


def count_total(subscribers: list[list[str]]) -> int:
    return len(subscribers)


def count_by_group(subscribers: list[list[str]]) -> dict[str, int]:
    counts: dict[str, int] = {}
    for row in subscribers:
        group: str = row[3]
        if group in counts:
            counts[group] = counts[group] + 1
        else:
            counts[group] = 1
    return counts


def count_joined_between(subscribers: list[list[str]], start: str, run_date: str) -> int:
    count: int = 0
    for row in subscribers:
        joined: str = row[4]
        if joined >= start and joined <= run_date:
            count = count + 1
    return count


def count_joined_since(subscribers: list[list[str]], run_date: str, days: int) -> int:
    start: str = str(date.fromisoformat(run_date) - timedelta(days=days))
    return count_joined_between(subscribers, start, run_date)


def next_send(run_date: str) -> str:
    day: date = date.fromisoformat(run_date)
    month: str = run_date[5:7]
    while str(day)[5:7] == month:
        day = day + timedelta(days=1)
    while day.weekday() != 0:
        day = day + timedelta(days=1)
    return str(day)


def get_option(name: str, default: str) -> str:
    if name in sys.argv:
        return sys.argv[sys.argv.index(name) + 1]
    return default


if len(sys.argv) > 1 and sys.argv[1] == "subscribers":
    run_date: str = get_option("--run-date", str(date.today()))
    subscribers = read_subscribers("data/subscribers.csv")
    print("Total:", count_total(subscribers))
    counts = count_by_group(subscribers)
    for group in counts:
        print(group + ":", counts[group])
    if "--since-days" in sys.argv:
        days: int = int(get_option("--since-days", "0"))
        print("Joined in the last", days, "days:", count_joined_since(subscribers, run_date, days))
    if "--since" in sys.argv:
        start: str = get_option("--since", run_date)
        print("Joined since", start + ":", count_joined_between(subscribers, start, run_date))

if len(sys.argv) > 1 and sys.argv[1] == "next-send":
    run_date: str = get_option("--run-date", str(date.today()))
    print("Next send:", next_send(run_date))
