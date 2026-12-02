"""value_model.py - 3-year business case for the AML alert investigation agent.

Harbourline Bank is a made-up mid-size bank. EVERY input below is a hypothetical
assumption (flagged in the article), chosen to be plausible, not measured.
Ranges are (low, likely, high); a seeded triangular Monte Carlo gives P10/P50/P90.
"""
import random
random.seed(7)
A = {  # name: (low, likely, high)
    "alerts_y1":          (150_000, 180_000, 210_000),   # L1 alerts per year
    "alert_growth":       (0.05, 0.10, 0.18),            # yearly growth in alerts
    "minutes_per_alert":  (25, 35, 45),                  # today's L1 handling time
    "time_saved":         (0.20, 0.40, 0.55),            # share of handling time the agent removes
    "analyst_cost":       (80_000, 95_000, 115_000),     # fully loaded $/year
    "productive_hours":   (1_450, 1_550, 1_650),         # per analyst per year
    "tokens_per_alert":   (40_000, 80_000, 140_000),     # LLM tokens read+written per case file
    "usd_per_m_tokens":   (1.0, 3.0, 6.0),               # blended price
}
FIXED = {  # one-off and yearly costs, likely case ($)
    "build_y1": 1_400_000,        # FDE team, integration, eval set, pilot
    "validation": 300_000,        # independent model validation, yearly
    "platform": 250_000,          # observability, gateway, vector store, yearly
    "run_team": 600_000,          # 4 FTE: ML ops, QA reviewers, product owner
}
ADOPT = [0.5, 0.9, 1.0]           # share of alerts going through the agent in years 1-3

def tri(k):
    lo, mid, hi = A[k]
    return random.triangular(lo, hi, mid)

def run(draw):
    v = {k: (draw(k) if callable(draw) else A[k][draw]) for k in A}
    ben = cost = 0
    rows = []
    for y in range(3):
        alerts = v["alerts_y1"] * (1 + v["alert_growth"]) ** y
        hours_saved = alerts * ADOPT[y] * v["minutes_per_alert"] * v["time_saved"] / 60
        b = hours_saved / v["productive_hours"] * v["analyst_cost"]
        infer = alerts * ADOPT[y] * v["tokens_per_alert"] / 1e6 * v["usd_per_m_tokens"]
        c = infer + FIXED["validation"] + FIXED["platform"] + FIXED["run_team"] + (FIXED["build_y1"] if y == 0 else 0)
        rows.append((y + 1, alerts, hours_saved / v["productive_hours"], b, infer, c))
        ben += b; cost += c
    return ben, cost, rows

for name, i in (("low", 0), ("likely", 1), ("high", 2)):
    ben, cost, rows = run(i)
    print(f"{name:6} case: 3-yr benefit ${ben/1e6:5.2f}M  cost ${cost/1e6:4.2f}M  net ${(ben-cost)/1e6:5.2f}M")
    if name == "likely":
        for y, al, fte, b, inf, c in rows:
            print(f"        year {y}: {al:,.0f} alerts, {fte:4.1f} analyst-years freed, benefit ${b/1e6:.2f}M, "
                  f"inference ${inf/1e3:.0f}k, total cost ${c/1e6:.2f}M")

nets = sorted(run(tri)[0] - run(tri)[1] for _ in range(20_000))
p = lambda q: nets[int(q * len(nets))] / 1e6
print(f"\nMonte Carlo (20,000 draws): net 3-yr P10 ${p(.10):.2f}M  P50 ${p(.50):.2f}M  P90 ${p(.90):.2f}M")
print(f"share of draws with net < 0: {sum(n < 0 for n in nets)/len(nets):.0%}")

# break-even: time saved needed for net = 0 in the likely case
lo, hi = 0.0, 1.0
for _ in range(40):
    mid = (lo + hi) / 2
    A["time_saved"] = (mid, mid, mid)
    b, c, _ = run(1)
    lo, hi = (mid, hi) if b < c else (lo, mid)
print(f"break-even time saved per alert (likely inputs): {hi:.0%}")
