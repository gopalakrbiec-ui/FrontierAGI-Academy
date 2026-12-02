"""triage_sim.py - SIMULATION of calibrated triage for AML alerts.

Synthetic alerts only. The agent builds a case file for every alert and gives a
calibrated probability that the alert is worth escalating. A human still decides
every alert. Alerts under a threshold go to a 'fast lane' (shorter review with the
case file); the rest get a full review. The question: how far can the threshold
rise before people start missing more true positives than today?
All parameters are hypothetical.
"""
import random
random.seed(11)
N = 20_000                             # synthetic alerts (about 3% truly worth escalating)
BASE_MIN, FULL_MIN, FAST_MIN = 35, 22, 7   # minutes: today, full review w/ case file, fast lane
CATCH_BASE, CATCH_FULL, CATCH_FAST = 0.95, 0.97, 0.80  # chance a reviewer escalates a true positive
QA = 0.10                              # share of fast-lane alerts re-reviewed in full (QA sample)

alerts = []
for _ in range(N):
    p = random.betavariate(0.55, 17)      # model score = true chance the alert is worth escalating
    y = random.random() < p               # so the score is calibrated by construction (a simulation shortcut)
    alerts.append((y, p))

# calibration check: predicted vs observed in 5 buckets
print("calibration (synthetic):")
for lo in (0, .01, .05, .1, .2):
    hi = {0: .01, .01: .05, .05: .1, .1: .2, .2: 1.01}[lo]
    b = [(y, p) for y, p in alerts if lo <= p < hi]
    if b:
        print(f"  score {lo:.2f}-{min(hi,1):.2f}: {len(b):6,} alerts, mean score {sum(p for _,p in b)/len(b):.2f}, "
              f"truly suspicious {sum(y for y,_ in b)/len(b):.2%}")

tp = sum(y for y, _ in alerts)
base_hours = N * BASE_MIN / 60
base_miss = tp * (1 - CATCH_BASE)
print(f"\ntoday: {N:,} alerts, {tp} true positives, {base_hours:,.0f} analyst-hours, expected misses {base_miss:.1f}")
print(f"\n{'threshold':>9} {'fast lane':>9} {'hours':>7} {'saved':>6} {'exp. misses':>11} {'vs today':>8}")
best = None
for t in (0.002, 0.005, 0.01, 0.02, 0.03, 0.05, 0.08):
    fast = [(y, p) for y, p in alerts if p < t]
    full = [(y, p) for y, p in alerts if p >= t]
    hours = (len(fast) * FAST_MIN + len(full) * FULL_MIN + len(fast) * QA * FULL_MIN) / 60
    tp_fast = sum(y for y, _ in fast); tp_full = sum(y for y, _ in full)
    miss_fast = tp_fast * (1 - CATCH_FAST) * (1 - QA * CATCH_FULL)
    miss = tp_full * (1 - CATCH_FULL) + miss_fast
    ok = miss <= base_miss
    if ok: best = (t, hours)
    print(f"{t:9.3f} {len(fast)/N:9.0%} {hours:7,.0f} {1-hours/base_hours:6.0%} {miss:11.1f} {'ok' if ok else 'WORSE':>8}")
print(f"\nhighest threshold that does not raise expected misses: {best[0]:.3f} "
      f"({1-best[1]/base_hours:.0%} fewer analyst-hours)")
