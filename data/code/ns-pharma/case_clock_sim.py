"""case_clock_sim.py - SIMULATION: adverse-event reports against the 15-day clock.

Synthetic quarter of reports at a drug company. A serious, unexpected case must reach the regulator
within 15 calendar days of first receipt (21 CFR 314.80(c)(1)(i); 15 days for serious cases in the EU).
Today, reports wait in an intake queue that swells after spikes (a literature batch, a media story).
Late reports come less from queues than from triage errors: a serious, unexpected case wrongly rejected
(for example because the reporter called it unrelated, as in FDA's March 2026 warning letter) is only found
at the weekly quality check. With the agent, intake, the four-criteria check, duplicate search, seriousness
flags and coding suggestions happen within hours, and a "reporter says unrelated is not a reason to reject"
rule check runs on every case; a case processor and a safety physician still review every case.
All parameters are hypothetical.
"""
import random
random.seed(31)
DAYS = 90
def arrivals():
    out = []
    for d in range(DAYS):
        n = 160 + (900 if d in (20, 55) else 0)            # two spikes: a literature batch and a media story
        out += [d + random.random() for _ in range(int(random.gauss(n, n * 0.1)))]
    return out

def simulate(agent):
    reps = arrivals(); capacity = 175 if not agent else 260     # cases fully processed per day
    queue, late, serious, days_list, dup_missed = [], 0, 0, [], 0
    reps.sort(); i = 0
    for day in range(DAYS + 60):
        while i < len(reps) and reps[i] < day + 1:
            r = reps[i]; i += 1
            s = random.random() < 0.08                         # serious and unexpected
            dup = random.random() < 0.06                       # duplicate of an existing case
            prio = 0 if (agent and s) else 1                   # agent flags seriousness at intake
            wrong = s and random.random() < (0.05 if not agent else 0.01)   # wrongly rejected at triage
            queue.append((prio, r, s, dup, wrong))
        queue.sort(key=lambda x: (x[0], x[1]))
        done, queue = queue[:capacity], queue[capacity:]
        for prio, r, s, dup, wrong in done:
            finish = day + 1 + (2 if s else 0)                 # medical review adds ~2 days for serious cases
            if wrong: finish += 7 + random.uniform(7, 14)      # found at the weekly quality check, then reworked
            if s:
                serious += 1; days_list.append(finish - r)
                if finish - r > 15: late += 1
            if dup and random.random() < (0.30 if not agent else 0.05): dup_missed += 1
    days_list.sort()
    return len(reps), serious, late, days_list[len(days_list) // 2], days_list[int(len(days_list) * .95)], dup_missed

print(f"{'process':28}{'reports':>9}{'serious+unexp.':>15}{'late (>15 d)':>13}{'median d':>9}{'p95 d':>7}{'duplicates missed':>19}")
for label, ag in (("today", False), ("agent intake + human review", True)):
    n, s, l, med, p95, dm = simulate(ag)
    print(f"{label:28}{n:9,}{s:15,}{l:9,} ({l/s:4.0%}){med:9.1f}{p95:7.1f}{dm:19,}")
print("\nThe agent never assesses causality or decides reportability on its own: a case processor and a safety")
print("physician review every case. Seriousness flagged at intake lets serious cases jump the queue.")
