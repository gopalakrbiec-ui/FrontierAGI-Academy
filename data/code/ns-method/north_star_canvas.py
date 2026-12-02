"""north_star_canvas.py - the two calculations every North Star engagement repeats.

1) Rank ideas with explicit weights, then re-rank under other buyer profiles to see
   which ideas are robust and which only win under one set of weights.
2) Turn a value tree with (low, likely, high) inputs into P10/P50/P90 with a seeded
   Monte Carlo, plus the break-even point for the most uncertain input.
The six ideas and every number are made-up examples, not data.
"""
import random
random.seed(3)
CRIT = ["value", "volume", "data", "integ", "reg", "errtol", "proof", "adopt"]
IDEAS = {  # example ideas from different clients, scored 1-5 (5 = best / easiest / safest)
    "Invoice exception agent":      [4, 5, 4, 3, 4, 4, 4, 4],
    "Contract playbook review":     [4, 3, 3, 4, 3, 3, 4, 3],
    "Autonomous pricing agent":     [5, 4, 3, 2, 2, 1, 2, 2],
    "Staff policy Q&A bot":         [2, 5, 4, 5, 4, 3, 5, 5],
    "Field-technician copilot":     [4, 3, 2, 2, 4, 3, 3, 3],
    "Customs classification agent": [4, 4, 3, 3, 2, 2, 3, 3],
}
PROFILES = {
    "balanced":       [.22, .10, .14, .10, .14, .10, .12, .08],
    "risk-averse":    [.15, .08, .14, .08, .25, .18, .06, .06],
    "speed-to-value": [.20, .14, .16, .14, .08, .06, .16, .06],
}
def score(s, w): return sum(a * b for a, b in zip(s, w)) / 5 * 100
print("1) ranking (score 0-100) under three buyer profiles")
print(f"{'idea':30}" + "".join(f"{p:>16}" for p in PROFILES))
rank = {p: sorted(IDEAS, key=lambda i: -score(IDEAS[i], w)) for p, w in PROFILES.items()}
for i in rank["balanced"]:
    print(f"{i:30}" + "".join(f"{score(IDEAS[i], w):10.1f} (#{rank[p].index(i)+1})" for p, w in PROFILES.items()))
print("robust (top 3 everywhere):", [i for i in IDEAS if all(rank[p].index(i) < 3 for p in PROFILES)])

print("\n2) value tree for the invoice exception agent (example)")
V = {"invoices_per_year": (300_000, 400_000, 500_000), "exception_rate": (0.08, 0.12, 0.16),
     "minutes_per_exception": (12, 18, 25), "time_saved": (0.25, 0.45, 0.60), "cost_per_hour": (40, 55, 70)}
def value(d): return d["invoices_per_year"] * d["exception_rate"] * d["minutes_per_exception"] / 60 * d["time_saved"] * d["cost_per_hour"]
for nm, k in (("low", 0), ("likely", 1), ("high", 2)):
    print(f"   {nm:6}: ${value({x: v[k] for x, v in V.items()})/1e3:,.0f}k per year")
draws = sorted(value({x: random.triangular(v[0], v[2], v[1]) for x, v in V.items()}) for _ in range(10_000))
print(f"   Monte Carlo: P10 ${draws[1000]/1e3:,.0f}k  P50 ${draws[5000]/1e3:,.0f}k  P90 ${draws[9000]/1e3:,.0f}k per year")
run_cost = 250_000
likely = {x: v[1] for x, v in V.items()}
need = run_cost / (value(likely) / likely["time_saved"])
print(f"   with a running cost of ${run_cost/1e3:.0f}k/yr, break-even needs {need:.0%} of exception time saved")
