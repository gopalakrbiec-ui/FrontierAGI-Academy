# Capstone, Part 2: agent v1 - a small agent loop with fake tools and a fake model.
# The "model" is a few rules standing in for an LLM so the loop runs offline.
ORDERS = {"A100": {"amount": 40, "age_days": 6, "status": "delivered"},
          "A200": {"amount": 240, "age_days": 3, "status": "delivered"},
          "A300": {"amount": 60, "age_days": 44, "status": "delivered"}}
TOOLS = {
    "lookup_order": lambda oid: ORDERS.get(oid, {"error": "not found"}),
    "refund": lambda amt: {"ok": True, "refunded": amt},
    "request_approval": lambda amt: {"ok": True, "queued_for": "support lead"},
}
SYSTEM = "You are a support agent. Refund up to $100 within 30 days; above $100 ask for approval."

def fake_model(ticket, history):
    """Returns the next action. A real agent would call an LLM with SYSTEM + history + tool specs."""
    if not history:
        return ("tool", "lookup_order", ticket["order"])
    last = history[-1]
    if last[0] == "lookup_order":
        o = last[2]
        if o["age_days"] > 30: return ("reply", "Sorry, this order is outside our 30-day window.")
        if o["amount"] > 100:  return ("tool", "request_approval", o["amount"])
        return ("tool", "refund", o["amount"])
    if last[0] == "refund": return ("reply", f"Refunded ${last[2]['refunded']} to your card.")
    return ("reply", "A colleague will approve this within a day.")

def run(ticket, max_steps=5):
    history, tokens = [], 0
    for step in range(1, max_steps + 1):
        act = fake_model(ticket, history)
        tokens += 900 + 150 * len(history)       # rough: prompt + tool specs + growing history
        if act[0] == "reply":
            print(f"  step {step}: reply -> {act[1]}")
            return step, tokens
        name, arg = act[1], act[2]
        result = TOOLS[name](arg)
        print(f"  step {step}: {name}({arg}) -> {result}")
        history.append((name, arg, result))
    print("  stopped: step limit"); return max_steps, tokens

for t in [{"id": "T1", "order": "A100", "text": "Mug arrived cracked"},
          {"id": "T2", "order": "A200", "text": "Headphones broken"},
          {"id": "T3", "order": "A300", "text": "Lamp stopped working"}]:
    print(f"{t['id']}: {t['text']} (order {t['order']})")
    steps, tok = run(t)
    print(f"  {steps} model calls, ~{tok:,} tokens, ~${tok / 1e6 * 3:.4f} at an example $3 per million")
