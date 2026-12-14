# Host or buy? Turn Corvane's month into a break-even price per million tokens.
# Every input is ASSUMED and labelled; no vendor price is quoted. Every workday is treated like
# Part 10's month-end day (95 GPU-hours), which overstates normal days; weekends keep 2 (BF16) or 1 (FP8) GPU on.
req = 2_000_000                       # requests per month (Part 0)
tin, tout = 5_284, 347                # average tokens in / out per request (Part 5 traffic mix)
gpu_h = 2.50                          # $ per H100-hour (assumed, as in Part 4)
people = 0.5 * 200_000 / 12           # half an engineer on call and upkeep, $200k/year fully loaded (assumed)
other = 2_000                         # monitoring, storage, networking per month (assumed)
Min, Mout = req * tin / 1e6, req * tout / 1e6
print(f"monthly tokens: {Min:,.0f}M in, {Mout:,.0f}M out")
print()
print(f"{'set-up':38}{'GPU-h/month':>12}{'$/month':>10}{'$ per M tokens (in+out)':>25}")
for name, gh in [('8 H100s always on (BF16)', 8 * 24 * 30), ('autoscaled, BF16 (Part 10 day x22)', 95 * 22 + 2 * 24 * 8),
                 ('autoscaled, FP8 at 2 req/s per GPU', 48 * 22 + 1 * 24 * 8)]:
    cost = gh * gpu_h + people + other
    print(f"{name:38}{gh:12,.0f}{cost:10,.0f}{cost/(Min+Mout):25.3f}")
print()
print("A hosted API is cheaper if its blended price per million tokens (weighted 94% input / 6% output,")
print("as in Corvane's mix) is below the figure in the last column for the set-up you would actually run.")
print("Not counted: data-residency requirements, model choice, rate limits, the cost of an outage.")
