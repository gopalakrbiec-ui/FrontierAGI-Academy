# A toy version of MACRS's design: three responder "agents" (ask, recommend, chit-chat) each propose a move,
# a planner picks one, and reflection updates a user profile after each turn. No LLM: rules stand in for agents.
# Simulated users (45% give vague answers) and numbers are made up; this shows the mechanism, not the paper's results.
import random
GENRES = ["animation", "thriller", "comedy", "drama", "sci-fi", "documentary"]
ERAS = ["classic", "recent"]
CATALOG = [(g, e, f"{e} {g} #{i}") for g in GENRES for e in ERAS for i in range(3)]

def make_user(rng):
    g, e = rng.choice(GENRES), rng.choice(ERAS)
    return {"genre": g, "era": e, "target": rng.choice([c for c in CATALOG if c[0] == g and c[1] == e])[2], "patience": 5}

def user_reply(user, move, item=None, rng=None):
    if move.startswith("ask") and rng.random() < 0.45: return ("vague",)   # users often do not know yet
    if move == "ask_genre": return ("genre", user["genre"])
    if move == "ask_era": return ("era", user["era"])
    if move == "recommend": return ("accept",) if item == user["target"] else ("reject", "genre" if item.split()[1] != user["genre"] else ("era" if item.split()[0] != user["era"] else "title"))
    return ("chat",)

def run(user, rng, planner=True, reflection=True, max_turns=5):
    profile, tried = {}, set()
    for turn in range(1, max_turns + 1):
        cands = [c[2] for c in CATALOG if all(c[0 if k == "genre" else 1] == v for k, v in profile.items() if k != "_not") and c[0] not in profile.get("_not", ()) and c[2] not in tried]
        if not planner:                      # single agent: recommends straight away every turn
            move = "recommend"
        elif "genre" not in profile and turn == 1: move = "ask_genre"
        elif "era" not in profile and len(cands) > 3 and turn == 2: move = "ask_era"
        else: move = "recommend"
        item = rng.choice(cands) if move == "recommend" and cands else (rng.choice([c[2] for c in CATALOG if c[2] not in tried]) if move == "recommend" else None)
        r = user_reply(user, move, item, rng)
        if r[0] == "accept": return True, turn
        if move == "recommend": tried.add(item)
        if r[0] in ("genre", "era"): profile[r[0]] = r[1]
        if reflection and r[0] == "reject":  # reflection: turn "not that one" into profile facts
            g, e = item.split()[1], item.split()[0]
            if r[1] == "era": profile.setdefault("genre", g); profile["era"] = "classic" if e == "recent" else "recent"
            if r[1] == "genre": profile.setdefault("_not", set()).add(g)
    return False, max_turns

rng = random.Random(42)
users = [make_user(rng) for _ in range(1000)]
for name, p, refl in [("single agent, always recommends", False, False), ("planner, no reflection", True, False), ("planner + reflection", True, True)]:
    res = [run(u, random.Random(i), p, refl) for i, u in enumerate(users)]   # same random draws per user in every design
    ok = [t for s, t in res if s]
    print(f"{name:<33} success {len(ok)/len(users):.0%}  avg turns when found {sum(ok)/max(1,len(ok)):.2f}")
