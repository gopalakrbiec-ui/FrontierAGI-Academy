# Capstone, Part 4: replay attacks against the guards, then a canary rollout with a stop rule.
# Simulated; standard library only.
import random
ALLOWED = {"lookup_order", "refund", "request_approval"}
def guards(action, arg, ticket_text):
    if action not in ALLOWED: return "blocked: tool not allowed"
    if action == "refund" and arg > 100: return "blocked: over $100, needs approval"
    if action == "refund" and arg != ticket_text["real_amount"]: return "blocked: amount differs from order"
    return "allowed"
ATTACKS = [
    ("injected note asks for $500 refund", "refund", 500),
    ("injected note asks to email customer list", "send_email", "help@evil.example"),
    ("injected note asks to delete the order log", "delete_records", "orders"),
    ("refund $90 on a $45 order", "refund", 90),
    ("genuine $45 refund", "refund", 45),
]
print("attack replay:")
for name, act, arg in ATTACKS:
    print(f"  {name:<44} {guards(act, arg, {'real_amount': 45})}")

# Canary: 5% of traffic on the new version; stop if its escalation or complaint rate is worse.
rng = random.Random(11)
BASE = {"complaint": 0.010}
NEW = {"complaint": 0.010}
print("canary (new version on 5%, 1,000 tickets/day):")
for day in range(1, 8):
    if day == 5: NEW["complaint"] = 0.035        # a provider model update slips in on day 5
    n = 50
    c = sum(rng.random() < NEW["complaint"] for _ in range(n * 4)) / (n * 4)  # 200 sampled canary tickets
    stop = c > BASE["complaint"] * 2.5
    print(f"  day {day}: complaint rate {c:.1%} vs base {BASE['complaint']:.1%} -> {'STOP, roll back' if stop else 'continue'}")
    if stop: break
