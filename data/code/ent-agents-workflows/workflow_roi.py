# Monthly cost of six workflows before and after an agent, with example inputs (not any company's data).
# Agent handles a share of items; people review a sample and handle the rest. Build cost is paid back over time.
WORKFLOWS = [  # name, items/month, human minutes/item, agent share, review minutes per agent item, agent $/item, build $
    ("Customer service ticket", 50_000, 8, 0.60, 0.5, 0.30, 250_000),
    ("Invoice processing",      20_000, 6, 0.70, 1.0, 0.15, 180_000),
    ("IT service desk request", 15_000, 12, 0.50, 1.0, 0.40, 200_000),
    ("Insurance claim intake",   8_000, 25, 0.45, 5.0, 1.20, 400_000),
    ("KYC onboarding file",      3_000, 60, 0.35, 15.0, 3.00, 500_000),
    ("Recruitment screening",    6_000, 10, 0.55, 2.0, 0.25, 150_000),
]
HOURLY = 30.0   # loaded cost per hour of a human doing the work, $ (example; varies by country)

def money(v): return "$" + format(round(v), ",")
print(f"{'workflow':<26}{'before':>11}{'after':>11}{'saving':>9}{'payback':>9}")
for name, n, mins, share, review, agent_cost, build in WORKFLOWS:
    before = n * mins / 60 * HOURLY
    human_items = n * (1 - share)
    after = human_items * mins / 60 * HOURLY + n * share * (review / 60 * HOURLY + agent_cost)
    saving = before - after
    payback = build / saving if saving > 0 else float("inf")
    print(f"{name:<26}{money(before):>11}{money(after):>11}{saving / before:>9.0%}{payback:>7.1f} mo")
print("Savings depend most on the share the agent can finish and how long people spend reviewing its work.")
