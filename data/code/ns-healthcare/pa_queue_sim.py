"""pa_queue_sim.py - SIMULATION: what changes when an agent assembles and checks prior authorization requests?

Synthetic month of requests at a health system. Today, specialists assemble each packet from the
record when they get to it; some packets go out incomplete and come back pended or denied, adding
days. With the agent, the packet is assembled within hours and checked against the payer's documented
criteria; a specialist reviews and submits EVERY packet (the agent never submits alone) and missing
clinical notes still need a clinician. All parameters are hypothetical.
"""
import random
random.seed(17)
N = 20_000

def journey(agent):
    if agent:
        assemble = random.uniform(0.1, 0.5)                    # days until the packet is ready for review
        complete = random.random() < 0.94                      # completeness check catches most gaps
        if not complete and random.random() < 0.5:             # gap flagged: clinician adds the note
            assemble += random.uniform(0.5, 2); complete = True
    else:
        assemble = random.lognormvariate(0.9, 0.6)             # waits in a work queue (~2.5 days median)
        complete = random.random() < 0.92                       # ~8% go out incomplete
    payer = random.uniform(1, 7)                               # payer decision time for a standard request
    days, denied = assemble + payer, False
    if not complete:
        if random.random() < 0.45:
            denied = True                                       # denied for missing documentation
        days += random.uniform(3, 8)                            # pend, rework and resubmit
    return days, complete, denied

def summarise(label, agent):
    r = sorted((journey(agent) for _ in range(N)), key=lambda x: x[0])
    d = [x[0] for x in r]
    print(f"{label:30} median {d[N//2]:4.1f} d  p90 {d[int(N*.9)]:4.1f} d  first-pass complete {sum(x[1] for x in r)/N:5.1%}  "
          f"documentation denials {sum(x[2] for x in r)/N:5.1%}  over 14 days {sum(x > 14 for x in d)/N:5.1%}")

print(f"{N:,} standard prior authorization requests (synthetic)")
summarise("today", False)
summarise("agent + specialist review", True)
wrong = sum(random.random() < 0.01 for _ in range(N))        # packets with a wrong attachment
caught = sum(random.random() < 0.9 for _ in range(wrong))
print(f"\nwrong document attached by the agent: {wrong} of {N:,}; caught at specialist review: {caught} "
      f"-> {wrong - caught} would reach a payer, which is why a person reviews every packet")
