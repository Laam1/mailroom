import sys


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


if len(sys.argv) > 1 and sys.argv[1] == "subscribers":
    subscribers = read_subscribers("data/subscribers.csv")
    print("Total:", count_total(subscribers))
    counts = count_by_group(subscribers)
    for group in counts:
        print(group + ":", counts[group])
