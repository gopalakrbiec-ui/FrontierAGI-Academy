# Before comparing engines, write down the test. A synthetic month-end hour for Corvane:
# Poisson arrivals, request sizes drawn around the drafter's 6,000 in / 500 out. All inputs assumed.
import random
random.seed(7)
RATE = 7.6                       # requests per second at peak (Part 0)
SECONDS = 3600
t, reqs = 0.0, []
while True:
    t += random.expovariate(RATE)
    if t > SECONDS: break
    team = random.choices(['drafter', 'claims', 'assistant', 'broker-email'], [0.35, 0.25, 0.3, 0.1])[0]
    pin, pout = {'drafter': (6000, 500), 'claims': (9000, 400), 'assistant': (2500, 150), 'broker-email': (1500, 250)}[team]
    reqs.append((t, team, max(200, int(random.gauss(pin, pin * 0.25))), max(20, int(random.gauss(pout, pout * 0.3)))))
print(f"requests in the hour      {len(reqs):,}")
for team in ['drafter', 'claims', 'assistant', 'broker-email']:
    r = [x for x in reqs if x[1] == team]
    print(f"  {team:13}{len(r):6,}  avg in {sum(x[2] for x in r)/len(r):6,.0f}  avg out {sum(x[3] for x in r)/len(r):4,.0f}")
tin, tout = sum(x[2] for x in reqs), sum(x[3] for x in reqs)
print(f"tokens in / out           {tin/1e6:.1f}M / {tout/1e6:.2f}M  (ratio {tin/tout:.0f}:1)")
busiest = max(sum(1 for x in reqs if m * 60 <= x[0] < m * 60 + 60) for m in range(60))
print(f"busiest minute            {busiest} requests ({busiest/60:.1f}/s)")
print()
print("Pass marks for any engine (Part 0 targets): p95 first token < 1 s, p95 time per token < 33 ms,")
print("measured on this mix, not on a single prompt repeated.")
