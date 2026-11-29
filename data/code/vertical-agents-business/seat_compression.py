# Toy model: what happens to a vendor's revenue from one customer as AI handles more of the work.
# Example inputs only. Seat pricing shrinks with the team; outcome pricing grows with the work done by AI.
TICKETS_PER_MONTH = 50_000
TICKETS_PER_AGENT = 1_000      # tickets one human agent handles a month (example)
SEAT_PRICE = 150               # $ per human seat per month (example)
OUTCOME_PRICE = 0.99           # $ per AI resolution
def money(v): return "$" + format(round(v), ",")
print(f"{'year':>4} {'AI share':>8} {'humans':>6} {'seat rev':>9} {'outcome rev':>11} {'customer total':>14}")
base = None
for year, ai in enumerate((0.10, 0.30, 0.50, 0.65, 0.75), start=1):
    humans = round(TICKETS_PER_MONTH * (1 - ai) / TICKETS_PER_AGENT)
    seat = humans * SEAT_PRICE
    outcome = TICKETS_PER_MONTH * ai * OUTCOME_PRICE
    human_cost = humans * 4_000   # loaded $ per human agent per month (example)
    total = human_cost + seat + outcome
    base = base or total
    print(f"{year:>4} {ai:>8.0%} {humans:>6} {money(seat):>9} {money(outcome):>11} {money(total):>14}")
print(f"Customer's monthly support cost, year 5 vs year 1: {total / base:.0%}")
