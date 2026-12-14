# Two cluster problems, simulated with assumed inputs. (1) Routing and prefix caches. (2) Autoscaling.
import random
random.seed(11)
# 1) 8 replicas; 400 staff-assistant sessions, 6 turns each; a replica keeps the 40 most recent session prefixes.
R, CAP, SESS, TURNS = 8, 40, 400, 6
events = [s for s in range(SESS) for _ in range(TURNS)]
random.shuffle(events)
def route(policy):
    caches = [[] for _ in range(R)]; load = [0] * R; hits = 0; rr = 0
    for s in events:
        if policy == 'round-robin': r = rr % R; rr += 1
        elif policy == 'random': r = random.randrange(R)
        elif policy == 'session hash': r = s % R
        else:                                    # cache-aware: replica holding the prefix, unless it is much busier
            holders = [i for i in range(R) if s in caches[i]]
            least = min(range(R), key=lambda i: load[i])
            r = holders[0] if holders and load[holders[0]] - load[least] < 10 else least
        hits += s in caches[r]
        if s in caches[r]: caches[r].remove(s)
        caches[r].append(s); caches[r][:] = caches[r][-CAP:]; load[r] += 1
    return hits / len(events), max(load) / (len(events) / R)
print("1) Routing 2,400 chat turns over 8 replicas")
print(f"{'policy':14}{'prefix-cache hits':>18}{'busiest replica vs average':>28}")
for p in ['round-robin', 'random', 'session hash', 'cache-aware']:
    h, imb = route(p)
    print(f"{p:14}{h:17.0%}{imb:27.2f}x")
print("   (the best possible hit rate is 5/6 = 83%: the first turn of a session can never hit)")
print()
# 2) A working day: demand in drafter-equivalent requests/s per minute; 1 request/s per replica (Part 6).
def demand(m):                                   # assumed shape: 8:00-18:00 office hours, lunch dip, month-end peak 7.6
    h = m / 60
    if h < 7 or h >= 19: return 0.3
    base = 7.6 * (0.55 + 0.45 * (1 - abs(h - 12.5) / 5.5))
    return base * (0.75 if 12 <= h < 13 else 1.0)
COLD = 10                                        # assumed minutes from "start a replica" to serving (pull + load + warm-up)
def autoscale(lag):
    on, pending, short, gpu_min = 1, [], 0, 0
    for m in range(24 * 60):
        need = -(-demand(m) // 1)
        pending = [(t, k) for t, k in pending if not (t <= m and (on := on + k) is not None)]
        if need > on + sum(k for _, k in pending): pending.append((m + lag, int(need - on - sum(k for _, k in pending))))
        if need < on - 1: on -= 1                # scale down one at a time
        short += max(0, need - on); gpu_min += on
    return gpu_min / 60, short
fixed = 8 * 24
print("2) One month-end day, capacity 1 request/s per H100 (Part 6 simulation)")
print(f"   always 8 GPUs:            {fixed:5.0f} GPU-hours, no shortfall")
for lag in [1, COLD, 30]:
    g, s = autoscale(lag)
    print(f"   autoscale, {lag:2}-min start-up: {g:5.0f} GPU-hours, shortfall {s:5.0f} replica-minutes")
