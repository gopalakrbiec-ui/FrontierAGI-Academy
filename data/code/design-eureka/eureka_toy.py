# A toy version of Eureka's loop: propose K reward functions, "train" a policy on each, score it with the
# task's fitness, keep the best, write a reward reflection (how each reward component behaved) and propose
# the next batch around the best. No LLM and no robot: the task is "reach position 10 as fast as possible"
# (fitness also charges for energy) and the policy picks a step size each tick to maximise the proposed reward. Made-up numbers; mechanism only.
import random
STEPS = [0.25 * i for i in range(1, 17)]                # possible step sizes 0.25 .. 4.0

def train_and_score(w):
    pos, ticks, log = 0.0, 0, {"progress": 0.0, "speed": 0.0, "energy": 0.0}
    while abs(10 - pos) > 0.3 and ticks < 40:
        def r(s):
            d = abs(10 - (pos + s)); c = {"progress": -d, "speed": s, "energy": -s * s * 0.1}
            return sum(w[k] * c[k] for k in c), c
        s = max(STEPS, key=lambda s: r(s)[0])
        for k, v in r(s)[1].items(): log[k] += v
        pos += s; ticks += 1
    used = -log["energy"] * 10                                     # total energy spent (sum of step squared)
    fitness = 0.0 if abs(10 - pos) > 0.3 else round(1 - ticks / 40 - used / 100, 3)   # task metric: reach it fast, cheaply
    return fitness, ticks, {k: round(v / max(ticks, 1), 2) for k, v in log.items()}

def propose(rng, around=None, k=16):
    if around is None:   # first, "zero-shot" batch: plausible but cautious rewards (small speed term, big energy term)
        return [{"progress": rng.uniform(0.2, 1), "speed": rng.uniform(0, 0.1), "energy": rng.uniform(0.5, 1.5)} for _ in range(k)]
    return [{c: max(0.0, around[c] + rng.gauss(0, 0.15)) for c in around} for _ in range(k)]   # mutate the best

human = {"progress": 0.2, "speed": 0.0, "energy": 1.0}      # cautious hand-written reward: big energy penalty
f, t, _ = train_and_score(human)
print(f"human reward: fitness {f:.3f} ({t} ticks)")
rng, best, best_w = random.Random(5), -1.0, None
for it in range(1, 6):                                       # N = 5 iterations of K = 16 samples, as in the paper
    for w in propose(rng, best_w):
        f, t, refl = train_and_score(w)
        if f > best: best, best_w, best_t, best_refl = f, w, t, refl
    print(f"iteration {it}: best fitness {best:.3f} ({best_t} ticks)  reflection (mean per tick): {best_refl}")
print("best weights: " + ", ".join(f"{k} {v:.2f}" for k, v in best_w.items()))
