# Cost-benefit case for the refund agent: 3-year cost for three routes, plus a sensitivity table.
# Made-up shop, example inputs; standard library only. Ticket volume grows 8% a year in every route.
TICKETS = 20000 * 12          # tickets per year in year 1
MIN_PER_TICKET = 6.02         # average minutes a person spends per ticket (from spec_and_cases.py mix)
HOURLY = 30.0                 # loaded cost of a support person, $ per hour
PEAK_TEMPS = 48000            # $ per year on temporary staff at peak today
GROWTH = 1.08

def people(tickets, share, review_min):
    handled_by_people = tickets * (1 - share) * MIN_PER_TICKET
    review = tickets * share * 0.10 * review_min        # 10% of agent tickets sampled
    return (handled_by_people + review) / 60 * HOURLY

def year_cost(route, y, share=0.72, review_min=1.0, price=0.06):
    t = TICKETS * GROWTH ** (y - 1)
    if route == "do nothing":
        return people(t, 0, 0) + PEAK_TEMPS
    if route == "buy a product":     # vendor priced per resolved ticket; less control over rules
        s = 0.65
        return people(t, s, review_min) + t * s * 0.99 + 12000 + PEAK_TEMPS * 0.25
    # build our own: model + tools per ticket, $30k/yr hosting+tools, engineer upkeep from year 2
    return people(t, share, review_min) + t * share * price + 30000 + (40000 if y > 1 else 0) + PEAK_TEMPS * 0.25

BUILD = {"do nothing": 0, "buy a product": 25000, "build our own": 95000}
print("3-year cost by route ($k):")
totals = {}
for r in BUILD:
    ys = [year_cost(r, y) for y in (1, 2, 3)]
    totals[r] = BUILD[r] + sum(ys)
    print(f"  {r:<14} build {BUILD[r]/1e3:>4.0f}  y1 {ys[0]/1e3:>4.0f}  y2 {ys[1]/1e3:>4.0f}  y3 {ys[2]/1e3:>4.0f}  total {totals[r]/1e3:>5.0f}")
for r in ("buy a product", "build our own"):
    print(f"  {r}: saves ${(totals['do nothing'] - totals[r])/1e3:,.0f}k over 3 years")

print("sensitivity, build our own, year 1:")
for label, share, review, price in [("as planned", 0.72, 1, 0.06), ("review takes 5 min", 0.72, 5, 0.06),
                                     ("model price doubles", 0.72, 1, 0.12), ("agent finishes only 50%", 0.50, 1, 0.06),
                                     ("pessimistic: 35%, 5 min, $0.12", 0.35, 5, 0.12)]:
    saving = year_cost("do nothing", 1) - year_cost("build our own", 1, share, review, price)
    pb = BUILD["build our own"] / (saving / 12)
    print(f"  {label:<31} saves ${saving/1e3:>4.0f}k a year, payback {pb:4.1f} months")
