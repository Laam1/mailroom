from mailroom import read_subscribers, count_total, count_by_group, count_joined_since, count_joined_between, next_send

subscribers = read_subscribers("data/subscribers.csv")
assert count_total(subscribers) == 24
counts = count_by_group(subscribers)
assert counts["tea-curious"] == 8
assert counts["gift-buyers"] == 8
assert counts["daily-drinkers"] == 8
assert count_joined_since(subscribers, "2026-11-20", 30) == 7
amara: list[list[str]] = [["Amara", "Diallo", "amara.diallo@example.com", "tea-curious", "2026-10-21", "waitlist form"]]
assert count_joined_since(amara, "2026-11-20", 30) == 1
assert count_joined_between(subscribers, "2026-10-01", "2026-11-20") == 12
assert next_send("2026-11-20") == "2026-12-07"
assert next_send("2026-12-20") == "2027-01-04"
print("All checks passed")
