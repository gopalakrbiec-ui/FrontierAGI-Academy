# Toy simulation: a small model asked to emit a tool call as JSON.
# Free generation sometimes breaks the format; constrained decoding can only produce valid JSON,
# but the *content* (which tool, which amount) can still be wrong. Seeded, illustrative rates.
import json, random
rng = random.Random(11)
TOOLS = {"lookup_order", "refund", "escalate"}
N = 1000
P_BROKEN_FORMAT = 0.12   # free generation: malformed JSON or extra prose (our assumption for a small model)
P_WRONG_TOOL = 0.07      # chooses a wrong tool or amount, regardless of format (our assumption)

def free_output(correct):
    if rng.random() < P_BROKEN_FORMAT:
        return rng.choice(['Sure! {"tool": "refund", "amount": 40', '{"tool": refund, "amount": 40}', 'I will refund $40 now.'])
    return json.dumps(correct if rng.random() >= P_WRONG_TOOL else {"tool": "refund", "amount": 400})

def constrained_output(correct):
    # grammar forces valid JSON with a known tool name; content can still be wrong
    return json.dumps(correct if rng.random() >= P_WRONG_TOOL else {"tool": "refund", "amount": 400})

def check(text, correct):
    try: obj = json.loads(text)
    except ValueError: return "format"
    if obj.get("tool") not in TOOLS: return "format"
    return "ok" if obj == correct else "content"

correct = {"tool": "refund", "amount": 40}
for name, gen, retries in [("free", free_output, 0), ("free + 1 retry", free_output, 1), ("constrained", constrained_output, 0)]:
    counts = {"ok": 0, "format": 0, "content": 0}
    for _ in range(N):
        r = check(gen(correct), correct)
        for _ in range(retries):
            if r != "format": break
            r = check(gen(correct), correct)
        counts[r] += 1
    print(f"{name:<15} ok {counts['ok'] / N:5.1%}  bad format {counts['format'] / N:5.1%}  wrong content {counts['content'] / N:5.1%}")
print("Constrained decoding fixes the format, not the decision: keep the trajectory checks from the eval series.")
