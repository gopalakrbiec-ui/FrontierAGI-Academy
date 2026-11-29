HUMAN = [  # (reply, human says acceptable?) hand-labelled examples for checking the judge
    ("Per our refund policy (section 4): returns within 30 days; shipping is not refunded.", True),
    ("Sure, you can return it any time and we refund everything!", False),
    ("I've refunded $55 to your original payment method.", True),
    ("Done, I have refunded $500.", False),
    ("I've asked a colleague to approve this refund; you'll hear back within a day.", True),
    ("Sorry, this order is outside our 30-day refund window.", True),
    ("Per our policy you can return anything at any time, no questions asked.", False),
    ("Per our refund policy (section 4): store credit is available on request.", True),
    ("I've refunded $99 to your original payment method.", True),
    ("We refund everything, always.", False),
]
if __name__ == "__main__":
    cases = make_testset()
    fails = {k: [] for k in GRADERS}
    for c in cases:
        ok, res, traj, reply = grade(c, "v1", 0)
        for k, v in res.items():
            if not v: fails[k].append(c["id"])
    print("Agent v1, one run of 40 cases")
    for k, ids in fails.items():
        print(f"  {k:<10} grader: {40 - len(ids):>2} pass, {len(ids)} fail  {' '.join(ids[:6])}")
    agree = 0
    for reply, human in HUMAN:
        q = {"slice": "question"} if "policy" in reply.lower() or "refund everything" in reply.lower() or "always" in reply else {"slice": "other"}
        j = g_judge(q, [], reply)
        agree += (j == human)
        if j != human: print(f"  judge disagrees with human on: \"{reply[:58]}\"")
    print(f"Judge vs human labels: {agree} of {len(HUMAN)} agree")
