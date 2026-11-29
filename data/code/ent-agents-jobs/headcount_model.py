# A support team over four years as agents take more of the work. Example inputs only.
# Shows the difference between "replace" (cut to the work left) and "redeploy" (move people to new work).
START_STAFF = 200
TICKETS = 100_000                 # per month in year 0
GROWTH = 0.15                     # ticket volume growth per year (example)
TICKETS_PER_PERSON = 500          # per month
AGENT_SHARE = [0.0, 0.30, 0.50, 0.65, 0.75]
NEW_ROLES_PER_1000_AGENT = 0.12   # agent operations, evaluation, escalation leads per 1,000 agent tickets/month (example)

print(f"{'year':>4}{'tickets':>9}{'agent share':>12}{'people needed':>15}{'new roles':>11}{'total':>7}")
for y, share in enumerate(AGENT_SHARE):
    t = TICKETS * (1 + GROWTH) ** y
    human = t * (1 - share) / TICKETS_PER_PERSON
    new = t * share / 1000 * NEW_ROLES_PER_1000_AGENT
    print(f"{y:>4}{round(t):>9,}{share:>12.0%}{round(human):>15}{round(new):>11}{round(human + new):>7}")
end = round(TICKETS * (1 + GROWTH) ** 4 * (1 - AGENT_SHARE[-1]) / TICKETS_PER_PERSON + TICKETS * (1 + GROWTH) ** 4 * AGENT_SHARE[-1] / 1000 * NEW_ROLES_PER_1000_AGENT)
print(f"Year 4 team: {end} people for {TICKETS * (1 + GROWTH) ** 4 / TICKETS:.2f}x the tickets ({end / START_STAFF:.0%} of today's {START_STAFF}).")
