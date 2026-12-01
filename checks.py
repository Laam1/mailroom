from mailroom import read_subscribers, count_total, count_by_group

subscribers = read_subscribers("data/subscribers.csv")
assert count_total(subscribers) == 24
counts = count_by_group(subscribers)
assert counts["tea-curious"] == 8
assert counts["gift-buyers"] == 8
assert counts["daily-drinkers"] == 8
print("All checks passed")
