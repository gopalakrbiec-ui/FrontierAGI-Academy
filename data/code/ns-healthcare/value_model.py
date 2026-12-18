"""value_model.py - 3-year business case for the prior authorization agent.

Meridale Health is a made-up mid-size US health system. EVERY input is a hypothetical assumption
flagged in the article. Two benefits are counted: staff time freed on assembling and chasing prior
authorizations, and write-offs avoided when fewer requests are denied for missing documentation.
Ranges are (low, likely, high); a seeded triangular Monte Carlo gives P10/P50/P90.
"""
import random
random.seed(9)
A = {
    "pa_y1":            (180_000, 240_000, 300_000),  # prior authorization requests per year
    "growth":           (0.02, 0.05, 0.08),
    "staff_min":        (20, 30, 40),                 # staff minutes per request today (assemble, submit, chase)
    "time_saved":       (0.30, 0.50, 0.60),           # share of that time the agent removes
    "staff_cost":       (65_000, 80_000, 95_000),     # fully loaded cost per authorization specialist, $/yr
    "hours_per_fte":    (1_700, 1_800, 1_900),
    "denial_rate":      (0.06, 0.09, 0.12),           # initial denial rate today
    "doc_share":        (0.25, 0.40, 0.55),           # share of denials caused by missing or wrong documentation
    "avoided":          (0.30, 0.50, 0.70),           # share of those the completeness check prevents
    "writeoff_p":       (0.05, 0.10, 0.15),           # chance a documentation denial ends as a write-off
    "writeoff_amt":     (1_500, 3_000, 4_500),        # average write-off, $
}
FIXED = {"build_y1": 1_500_000, "platform": 300_000, "run_team": 600_000, "privacy_and_governance": 250_000}
ADOPT = [0.5, 0.9, 1.0]
TOKENS_PER_PA, PRICE = 40_000, 3.0                    # tokens per request, $ per 1M tokens (hypothetical)

def tri(k):
    lo, mid, hi = A[k]
    return random.triangular(lo, hi, mid)

def run(draw):
    v = {k: (draw(k) if callable(draw) else A[k][draw]) for k in A}
    rows, ben, cost = [], 0, 0
    for y in range(3):
        n = v["pa_y1"] * (1 + v["growth"]) ** y * ADOPT[y]
        time_b = n * v["staff_min"] * v["time_saved"] / 60 / v["hours_per_fte"] * v["staff_cost"]
        avoided = n * v["denial_rate"] * v["doc_share"] * v["avoided"]
        wo_b = avoided * v["writeoff_p"] * v["writeoff_amt"]
        infer = n * TOKENS_PER_PA / 1e6 * PRICE
        c = infer + FIXED["platform"] + FIXED["run_team"] + FIXED["privacy_and_governance"] + (FIXED["build_y1"] if y == 0 else 0)
        rows.append((y + 1, n, time_b, avoided, wo_b, infer, c))
        ben += time_b + wo_b; cost += c
    return ben, cost, rows

for name, i in (("low", 0), ("likely", 1), ("high", 2)):
    ben, cost, rows = run(i)
    print(f"{name:6} case: 3-yr benefit ${ben/1e6:5.2f}M  cost ${cost/1e6:4.2f}M  net ${(ben-cost)/1e6:5.2f}M")
    if name == "likely":
        for y, n, tb, av, wb, inf, c in rows:
            print(f"        year {y}: {n:,.0f} requests via agent, staff time ${tb/1e6:.2f}M, {av:,.0f} documentation denials avoided "
                  f"(write-offs ${wb/1e6:.2f}M), inference ${inf/1e3:.0f}k, cost ${c/1e6:.2f}M")
nets = sorted(run(tri)[0] - run(tri)[1] for _ in range(20_000))
p = lambda q: nets[int(q * len(nets))] / 1e6
print(f"\nMonte Carlo (20,000 draws): net 3-yr P10 ${p(.10):.2f}M  P50 ${p(.50):.2f}M  P90 ${p(.90):.2f}M")
print(f"share of draws with net < 0: {sum(n < 0 for n in nets)/len(nets):.0%}")
A["avoided"] = (0, 0, 0)
b0, c0, _ = run(1)
print(f"likely case with NO denial benefit (staff time only): net ${(b0-c0)/1e6:.2f}M")
