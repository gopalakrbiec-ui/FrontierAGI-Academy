"""queue_sim.py - SIMULATION: does ranking the submission queue beat first-in, first-out?

Synthetic month of broker submissions. Each has a hidden appetite fit and a hidden chance to bind
if quoted in time. Underwriters can fully review only a fixed number per month; anything not
reviewed in time is lost to a faster competitor. The agent extracts each submission and scores
appetite x winnability with noise. Policy: the agent never declines anything; it only orders the
queue and flags 'likely out of appetite' for a person to confirm. All parameters are hypothetical.
"""
import random
random.seed(21)
N, CAPACITY = 3_400, 1_300            # submissions per month, full reviews underwriters can do
subs = []
for i in range(N):
    fit = random.random() < 0.55                         # inside appetite?
    win = random.betavariate(2, 5) if fit else 0.0       # chance to bind if quoted promptly
    prem = random.lognormvariate(10.3, 0.7)              # premium if bound ($)
    subs.append((i, fit, win, prem))

def outcome(order, capacity=CAPACITY):
    reviewed = order[:capacity]
    bound = sum(prem * win for _, fit, win, prem in reviewed)
    good_missed = sum(1 for _, fit, win, _ in order[capacity:] if fit and win > 0.4)
    return bound, good_missed, sum(fit for _, fit, _, _ in reviewed)

fifo = outcome(subs)
print(f"{N:,} submissions, capacity {CAPACITY:,} full reviews, {sum(s[1] for s in subs):,} inside appetite")
print(f"{'policy':34} {'exp. bound premium':>18} {'in-appetite reviewed':>21} {'strong risks never reviewed':>28}")
print(f"{'first in, first out':34} {fifo[0]/1e6:17.2f}M {fifo[2]:21,} {fifo[1]:28,}")
def ranked_by(noise, label):
    def est(s):
        _, fit, win, prem = s
        f = min(1, max(0, (0.85 if fit else 0.15) + random.gauss(0, noise)))
        w = min(1, max(0, win + random.gauss(0, noise / 2)))
        return f * (0.2 + w) * prem ** 0.3
    b, miss, fits = outcome(sorted(subs, key=lambda s: -est(s)))
    print(f"{label:34} {b/1e6:17.2f}M {fits:21,} {miss:28,}")
    return b
today = ranked_by(0.55, "today: quick human skim (noisy)")
for noise in (0.30, 0.15, 0.05):
    b = ranked_by(noise, "agent ranking, score noise " + str(noise))
    print(f"{'':34} {'+' + format((b / today - 1), '.0%') + ' vs today':>18}")
# a person confirms every 'likely out of appetite' flag; how many in-appetite ones would a bad flag catch?
flags = [s for s in subs if random.random() < (0.9 if not s[1] else 0.04)]
print(f"\n'likely out of appetite' flags: {len(flags):,}, of which actually in appetite: {sum(s[1] for s in flags):,} "
      f"-> why a person confirms every decline")
