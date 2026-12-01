# A toy version of ChainBuddy's design: a requirements chat turns a vague goal into a spec, a planner turns the
# spec into tasks, one "task agent" per node fills it in, connection agents wire the nodes, and a check
# validates the graph before the user sees it. Rules stand in for the LLM agents; the output is a starter
# pipeline the user edits, not a finished one.
import json
goal = "I want to compare prompts for summarising support tickets"
QUESTIONS = [("models", "Which models do you want to compare?", ["model-a", "model-b"]),
             ("inputs", "What inputs will you test with?", ["10 sample tickets"]),
             ("success", "How will you judge a good summary?", ["under 60 words", "mentions the order id"])]
spec = {"goal": goal}
print("1. requirements chat")
for key, q, answer in QUESTIONS:
    spec[key] = answer
    print(f"   assistant: {q}\n   user: {', '.join(answer)}")
print("2. planner: tasks ->", ["inputs", "prompt templates", "query models", "evaluators", "view results"])
nodes = [
    {"id": "inputs", "type": "table", "rows": spec["inputs"]},
    {"id": "prompts", "type": "prompt", "variants": ["Summarise: {ticket}", "In one sentence with the order id: {ticket}"]},
    {"id": "models", "type": "query", "models": spec["models"]},
]
nodes += [{"id": f"eval_{i}", "type": "code-evaluator", "checks": c} for i, c in enumerate(spec["success"])]
nodes.append({"id": "view", "type": "table-view"})
print(f"3. task agents filled {len(nodes)} nodes")
edges = [("inputs", "prompts"), ("prompts", "models")] + [("models", n["id"]) for n in nodes if n["type"] == "code-evaluator"] + [(n["id"], "view") for n in nodes if n["type"] == "code-evaluator"]
print(f"4. connection agents added {len(edges)} edges")
ids = {n["id"] for n in nodes}
problems = [e for e in edges if e[0] not in ids or e[1] not in ids] + [n["id"] for n in nodes if n["id"] not in {b for a, b in edges} | {"inputs"}]
print("5. validation:", "ok, graph is connected" if not problems else f"problems {problems}")
runs = 10 * len(nodes[1]["variants"]) * len(spec["models"])   # 10 tickets x prompts x models
print(f"6. starter pipeline: {len(nodes)} nodes, {len(edges)} edges; running it makes {runs} model calls "
      f"(10 tickets x 2 prompts x 2 models), each checked {len(spec['success'])} ways")
print(json.dumps({"nodes": [n["id"] for n in nodes], "edges": edges})[:200])
