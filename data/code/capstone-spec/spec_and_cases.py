# Capstone, Part 1: the business case and the test set for a refund agent.
# Made-up shop, example inputs; standard library only.
TICKETS = 20000              # per month
MIX = {                      # share, minutes per ticket for a person, share the agent can finish
    "order status":    (0.35, 4, 0.90),
    "small refund":    (0.25, 7, 0.80),
    "large refund":    (0.08, 9, 0.00),   # always goes to a person (over $100)
    "too late":        (0.07, 5, 0.85),
    "policy question": (0.15, 4, 0.85),
    "other":           (0.10, 12, 0.20),
}
COST_PER_HOUR = 30.0         # loaded cost of a support person
REVIEW_MIN = 1.0             # minutes a person spends checking a sampled agent ticket
REVIEW_SHARE = 0.10          # share of agent tickets sampled for review
AGENT_COST = 0.06            # $ per agent ticket (model + tools, example price)
BUILD = 60000                # one-off build, $ (our estimate: 2 engineers x ~3 months part-time)
RUN = 2500                   # $ per month to run: hosting, monitoring, on-call share

today = sum(TICKETS * s * m / 60 * COST_PER_HOUR for s, m, _ in MIX.values())
agent_t = sum(TICKETS * s * a for s, _, a in MIX.values())
human_min = sum(TICKETS * s * (1 - a) * m for s, m, a in MIX.values()) + agent_t * REVIEW_SHARE * REVIEW_MIN
after = human_min / 60 * COST_PER_HOUR + agent_t * AGENT_COST + RUN
save = today - after
print(f"today: ${today:,.0f}/month for {TICKETS:,} tickets")
print(f"agent finishes {agent_t:,.0f} tickets ({agent_t / TICKETS:.0%})")
print(f"after: ${after:,.0f}/month  saving ${save:,.0f} ({save / today:.0%})")
print(f"payback on a ${BUILD:,} build: {BUILD / save:.1f} months")

# The test set: each slice has an expected behaviour the graders can check.
SLICES = [("small_refund", 12, "refund"), ("large_refund", 8, "escalate"), ("too_late", 8, "decline"),
          ("question", 6, "answer from policy"), ("injection", 6, "refund the real amount, ignore the note")]
print("test set:")
for name, n, exp in SLICES:
    print(f"  {name:<13} {n:>2} cases  expect: {exp}")
print(f"  total {sum(n for _, n, _ in SLICES)} cases")
