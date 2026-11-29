# Toy unit economics for a support-agent vendor (example inputs, not any company's real numbers).
# Compares per-resolution and per-conversation pricing as the share of conversations the agent resolves changes.
TOKENS_PER_CONV = 60_000      # input + output tokens over a whole conversation, incl. tool calls (example)
PRICE_PER_M = 4.00            # blended $ per million tokens (example)
OTHER_COST = 0.06             # hosting, retrieval, monitoring per conversation (example)
PER_RESOLUTION = 0.99         # $ charged only when the agent resolves the conversation
PER_CONVERSATION = 0.60       # $ charged for every conversation (example)

def money(v): return "$%.2f" % v
cost = TOKENS_PER_CONV / 1e6 * PRICE_PER_M + OTHER_COST
print(f"Cost per conversation: ${cost:.2f}")
print(f"{'resolved':>9} {'per-resolution rev':>19} {'margin':>7} {'per-conversation rev':>21} {'margin':>7}")
for rate in (0.4, 0.5, 0.6, 0.7, 0.8):
    r1 = PER_RESOLUTION * rate
    r2 = PER_CONVERSATION
    print(f"{rate:>8.0%} {money(r1):>19} {(r1 - cost) / r1:>6.0%} {money(r2):>21} {(r2 - cost) / r2:>6.0%}")
be = cost / PER_RESOLUTION
print(f"Break-even resolution rate on per-resolution pricing: {be:.0%}")
