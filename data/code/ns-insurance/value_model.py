"""value_model.py - 3-year business case for the commercial submission intake and triage agent.

Corvane Insurance is a made-up mid-size commercial insurer. EVERY input is a hypothetical
assumption flagged in the article. Two benefits are counted: underwriter time freed on intake,
and margin on extra premium bound because more submissions get a timely quote.
Ranges are (low, likely, high); a seeded triangular Monte Carlo gives P10/P50/P90.
"""
import random
random.seed(5)
A = {
    "submissions_y1":   (30_000, 40_000, 50_000),   # broker submissions per year
    "growth":           (0.03, 0.06, 0.10),         # yearly growth in submissions
    "intake_min":       (35, 55, 80),               # minutes per submission spent on intake today
    "intake_saved":     (0.40, 0.60, 0.75),         # share of intake time the agent removes
    "uw_cost":          (130_000, 160_000, 200_000),# fully loaded underwriter / assistant cost, $/yr
    "hours_per_fte":    (1_500, 1_600, 1_700),
    "quote_rate_gain":  (0.01, 0.03, 0.06),         # extra share of submissions quoted (capacity + speed)
    "bind_ratio":       (0.20, 0.25, 0.30),         # bound / quoted
    "avg_premium":      (25_000, 35_000, 50_000),   # $ per bound policy
    "margin":           (0.04, 0.07, 0.10),         # contribution margin counted on new premium
}
FIXED = {"build_y1": 1_600_000, "platform": 300_000, "run_team": 700_000, "model_governance": 200_000}
ADOPT = [0.5, 0.9, 1.0]
TOKENS_PER_SUB, PRICE = 120_000, 3.0               # tokens per submission file, $ per 1M tokens (hypothetical)

def tri(k):
    lo, mid, hi = A[k]
    return random.triangular(lo, hi, mid)

def run(draw):
    v = {k: (draw(k) if callable(draw) else A[k][draw]) for k in A}
    rows, ben, cost = [], 0, 0
    for y in range(3):
        subs = v["submissions_y1"] * (1 + v["growth"]) ** y * ADOPT[y]
        time_b = subs * v["intake_min"] * v["intake_saved"] / 60 / v["hours_per_fte"] * v["uw_cost"]
        prem = subs * v["quote_rate_gain"] * v["bind_ratio"] * v["avg_premium"]
        rev_b = prem * v["margin"]
        infer = subs * TOKENS_PER_SUB / 1e6 * PRICE
        c = infer + FIXED["platform"] + FIXED["run_team"] + FIXED["model_governance"] + (FIXED["build_y1"] if y == 0 else 0)
        rows.append((y + 1, subs, time_b, prem, rev_b, infer, c))
        ben += time_b + rev_b; cost += c
    return ben, cost, rows

for name, i in (("low", 0), ("likely", 1), ("high", 2)):
    ben, cost, rows = run(i)
    print(f"{name:6} case: 3-yr benefit ${ben/1e6:5.2f}M  cost ${cost/1e6:4.2f}M  net ${(ben-cost)/1e6:5.2f}M")
    if name == "likely":
        for y, s, tb, pr, rb, inf, c in rows:
            print(f"        year {y}: {s:,.0f} submissions via agent, time freed ${tb/1e6:.2f}M, extra premium ${pr/1e6:.1f}M "
                  f"(margin ${rb/1e6:.2f}M), inference ${inf/1e3:.0f}k, cost ${c/1e6:.2f}M")
nets = sorted(run(tri)[0] - run(tri)[1] for _ in range(20_000))
p = lambda q: nets[int(q * len(nets))] / 1e6
print(f"\nMonte Carlo (20,000 draws): net 3-yr P10 ${p(.10):.2f}M  P50 ${p(.50):.2f}M  P90 ${p(.90):.2f}M")
print(f"share of draws with net < 0: {sum(n < 0 for n in nets)/len(nets):.0%}")
saved_only = run(1)
A["quote_rate_gain"] = (0, 0, 0)
b0, c0, _ = run(1)
print(f"likely case with NO revenue benefit (time savings only): net ${(b0-c0)/1e6:.2f}M")
