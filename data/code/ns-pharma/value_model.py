"""value_model.py - 3-year business case for the adverse-event case intake agent.

Halvorsen Pharma is a made-up mid-size innovator drug company. EVERY input is a hypothetical assumption
flagged in the article. Only one benefit is counted in money: case-processing time freed (in-house staff
or outsourced case-processing fees). Fewer late reports and better duplicate detection are real but are
NOT counted, because compliance risk cannot be priced honestly. Validation is a large cost in GxP work.
Ranges are (low, likely, high); a seeded triangular Monte Carlo gives P10/P50/P90.
"""
import random
random.seed(13)
A = {
    "cases_y1":     (40_000, 60_000, 90_000),   # individual case safety reports received per year
    "growth":       (0.03, 0.07, 0.12),         # new products and markets add cases
    "intake_min":   (35, 50, 70),               # minutes per case for intake, triage, data entry and coding
    "time_saved":   (0.30, 0.45, 0.60),         # share of that time the agent removes
    "staff_cost":   (70_000, 90_000, 110_000),  # loaded cost per case processor (or outsourced equivalent), $/yr
    "hours_per_fte": (1_700, 1_800, 1_900),
}
COSTS = {  # two ways to deliver it (hypothetical): build on our cloud, or configure the safety database vendor's intake module + build gaps
    "build":     {"build_and_validation_y1": 2_000_000, "platform": 300_000, "run_team": 700_000, "revalidation_and_qa": 400_000},
    "configure": {"build_and_validation_y1": 700_000, "platform": 350_000, "run_team": 250_000, "revalidation_and_qa": 150_000},
}
FIXED = COSTS["build"]
ADOPT = [0.4, 0.85, 1.0]
TOKENS_PER_CASE, PRICE = 30_000, 3.0         # tokens per case, $ per 1M tokens (hypothetical)

def tri(k):
    lo, mid, hi = A[k]
    return random.triangular(lo, hi, mid)

def run(draw):
    v = {k: (draw(k) if callable(draw) else A[k][draw]) for k in A}
    rows, ben, cost = [], 0, 0
    for y in range(3):
        n = v["cases_y1"] * (1 + v["growth"]) ** y * ADOPT[y]
        b = n * v["intake_min"] * v["time_saved"] / 60 / v["hours_per_fte"] * v["staff_cost"]
        infer = n * TOKENS_PER_CASE / 1e6 * PRICE
        c = infer + FIXED["platform"] + FIXED["run_team"] + FIXED["revalidation_and_qa"] + (FIXED["build_and_validation_y1"] if y == 0 else 0)
        rows.append((y + 1, n, b, infer, c)); ben += b; cost += c
    return ben, cost, rows

for option in ("build", "configure"):
    FIXED = COSTS[option]
    print(f"--- option: {option}")
    for name, i in (("low", 0), ("likely", 1), ("high", 2)):
        ben, cost, rows = run(i)
        print(f"{name:6} case: 3-yr benefit ${ben/1e6:5.2f}M  cost ${cost/1e6:4.2f}M  net ${(ben-cost)/1e6:5.2f}M")
    nets = sorted(run(tri)[0] - run(tri)[1] for _ in range(20_000))
    p = lambda q: nets[int(q * len(nets))] / 1e6
    print(f"Monte Carlo (20,000 draws): net 3-yr P10 ${p(.10):.2f}M  P50 ${p(.50):.2f}M  P90 ${p(.90):.2f}M; draws with net < 0: {sum(n < 0 for n in nets)/len(nets):.0%}")
    keep = A["time_saved"]
    be = None
    for x in range(10, 101):
        A["time_saved"] = (x / 100,) * 3
        b, c, _ = run(1)
        if b >= c: be = x; break
    A["time_saved"] = keep
    print(f"break-even share of intake time saved (other inputs likely): {str(be) + '%' if be else 'not reached even at 100%'}\n")
print("Not counted in money: fewer late 15-day reports, fewer missed duplicates, surge capacity after spikes.")
