# A toy version of MuLan's design: plan the objects once, then place ONE object per step, each conditioned on
# what is already on the canvas; after each step a checker (standing in for the vision-language model) tests
# the step against the prompt and asks for a re-generation if it fails. The "generator" places boxes on a
# 10 x 10 grid with random errors. Made-up numbers; mechanism only, not the paper's results.
import random
PROMPT = [("red cube", "left"), ("blue ball", "right of red cube"), ("green cone", "on top of blue ball")]

def generate(obj, rule, canvas, rng):
    """Stand-in diffusion step: usually follows the rule, sometimes drifts, sometimes overlaps."""
    x, y = rng.randint(0, 8), rng.randint(0, 8)
    if rng.random() < 0.65:                              # follows the instruction this time
        if rule == "left": x = rng.randint(0, 3); y = 7
        elif rule.startswith("right of"): x = canvas["red cube"][0] + rng.randint(3, 4); y = 7
        elif rule.startswith("on top of"): x = canvas["blue ball"][0]; y = canvas["blue ball"][1] - 2
    return (x, y)

def check(obj, rule, pos, canvas):
    """Stand-in VLM checker: is the new object where the prompt says, without hiding another object?"""
    if any(abs(pos[0] - p[0]) < 2 and abs(pos[1] - p[1]) < 2 for p in canvas.values()): return False
    if rule == "left": return pos[0] <= 3
    if rule.startswith("right of"): return pos[0] > canvas["red cube"][0] + 1 and abs(pos[1] - canvas["red cube"][1]) <= 1
    if rule.startswith("on top of"): return abs(pos[0] - canvas["blue ball"][0]) <= 1 and pos[1] < canvas["blue ball"][1]
    return True

def run(feedback, rng, retries=3):
    canvas = {}
    for obj, rule in PROMPT:
        pos = generate(obj, rule, canvas, rng)
        tries = 0
        while feedback and not check(obj, rule, pos, canvas) and tries < retries:
            pos = generate(obj, rule, canvas, rng); tries += 1
        canvas[obj] = pos
    return all(check(o, r, canvas[o], {k: v for k, v in canvas.items() if k != o}) for o, r in PROMPT)

for fb in (False, True):
    ok = sum(run(fb, random.Random(i)) for i in range(1000))
    print(f"{'with checker feedback' if fb else 'one pass, no feedback':<24} whole image correct in {ok / 10:.1f}% of 1,000 runs")
