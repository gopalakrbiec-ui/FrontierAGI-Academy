# Capstone, Part 5: one simulated month of the agent in production.
# Example prices and rates; a new product line on day 18 causes drift.
import random
rng = random.Random(3)
cost = model_calls = agent_done = escal = fails = 0
weekly = []
for day in range(1, 31):
    n = 650 + rng.randint(-60, 60)
    drift = 0.12 if day >= 18 else 0.0           # new product: questions the policy text does not cover
    for _ in range(n):
        calls = rng.choice([2, 3, 3, 4])
        model_calls += calls; cost += calls * 0.018 + 0.004   # model + tool calls per ticket
        r = rng.random()
        if r < 0.10: escal += 1
        elif r < 0.10 + 0.03 + drift * 0.5: fails += 1        # answered badly, caught by online judge
        else: agent_done += 1
    if day % 7 == 0 or day == 30:
        weekly.append((day, fails)); 
tickets = agent_done + escal + fails
print(f"tickets {tickets:,}: agent finished {agent_done:,} ({agent_done / tickets:.0%}), escalated {escal:,}, flagged bad {fails:,}")
print(f"model calls {model_calls:,}; agent bill ${cost:,.0f} (${cost / tickets:.3f} per ticket) + $2,500 running = ${cost + 2500:,.0f}")
prev = prev_d = 0
for d, f in weekly:
    print(f"  days {max(prev_d + 1, 1):>2}-{d:<2}: flagged {f - prev:>4}")
    prev_d = d
    prev = f
print("action: add the new product to the policy text, add 6 test cases from flagged tickets, re-run the gate")
