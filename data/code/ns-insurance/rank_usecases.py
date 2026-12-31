"""rank_usecases.py - score and rank 32 agentic use cases for an insurer.

Every score below is OUR JUDGEMENT (1 = worst, 5 = best) for a mid-size property and casualty
insurer with a commercial book, made from public evidence cited in the article. Weights are a hypothetical
decision. Risk-type criteria are scored as "ease": 5 = low risk / easy.
"""
CRIT = ["value", "volume", "data", "integ", "reg", "errtol", "proof", "adopt"]
LABEL = {"value": "value at stake", "volume": "frequency/volume", "data": "data readiness",
         "integ": "integration ease", "reg": "regulatory safety", "errtol": "error tolerance",
         "proof": "time to proof", "adopt": "adoption ease"}
IDEAS = [  # (id, stage, idea, value, volume, data, integ, reg, errtol, proof, adopt)
    ("D1", "Distribution", "Broker email and submission inbox triage agent", 3, 5, 4, 4, 4, 4, 4, 4),
    ("D2", "Distribution", "Agent/broker quoting assistant (personal lines)", 3, 4, 3, 3, 3, 3, 3, 3),
    ("D3", "Distribution", "Cross-sell and renewal outreach agent", 3, 4, 3, 3, 2, 3, 3, 3),
    ("U1", "Underwriting", "Commercial submission intake and triage agent", 5, 5, 4, 3, 4, 3, 5, 4),
    ("U2", "Underwriting", "Underwriting risk summary and referral memo agent", 4, 4, 3, 3, 4, 3, 4, 4),
    ("U3", "Underwriting", "Loss-run extraction and normalisation agent", 4, 4, 3, 4, 4, 3, 4, 4),
    ("U4", "Underwriting", "Property risk enrichment agent (geo, hazard, imagery)", 3, 4, 4, 3, 4, 3, 4, 4),
    ("U5", "Underwriting", "Life and health automated underwriting decisions", 5, 4, 3, 3, 1, 1, 3, 2),
    ("U6", "Underwriting", "Renewal re-underwriting agent", 4, 4, 4, 3, 3, 3, 4, 3),
    ("C1", "Claims", "First notice of loss (FNOL) intake agent", 4, 5, 3, 3, 3, 3, 3, 3),
    ("C2", "Claims", "Claims triage and assignment agent", 4, 5, 4, 3, 3, 3, 4, 3),
    ("C3", "Claims", "Coverage verification agent (policy wording vs loss)", 4, 4, 3, 3, 2, 2, 3, 3),
    ("C4", "Claims", "Auto damage estimate review agent", 4, 4, 3, 3, 3, 3, 4, 3),
    ("C5", "Claims", "Claims correspondence and status agent", 3, 5, 3, 3, 3, 3, 4, 4),
    ("C6", "Claims", "Subrogation opportunity finder", 4, 3, 3, 3, 4, 4, 4, 4),
    ("C7", "Claims", "Medical bill and treatment review agent", 4, 4, 3, 3, 2, 2, 3, 3),
    ("C8", "Claims", "Automated claim settlement (low-value)", 4, 5, 3, 2, 2, 2, 3, 2),
    ("F1", "Fraud / SIU", "SIU referral investigation agent", 4, 3, 3, 3, 3, 3, 3, 3),
    ("F2", "Fraud / SIU", "Document and image tampering checks", 3, 4, 3, 4, 3, 3, 4, 4),
    ("P1", "Policy servicing", "Endorsement and mid-term change agent", 3, 4, 4, 3, 3, 3, 4, 4),
    ("P2", "Policy servicing", "Certificate of insurance request agent", 2, 5, 4, 4, 4, 4, 5, 5),
    ("P3", "Policy servicing", "Customer service agent with policy actions", 3, 5, 3, 2, 2, 2, 3, 3),
    ("P4", "Policy servicing", "Cancellation and premium-audit agent", 3, 3, 3, 3, 3, 3, 4, 3),
    ("A1", "Actuarial / reinsurance", "Reinsurance bordereaux reconciliation agent", 3, 3, 3, 3, 4, 4, 4, 4),
    ("A2", "Actuarial / reinsurance", "Treaty wording comparison agent", 3, 2, 3, 4, 4, 3, 3, 3),
    ("A3", "Actuarial / reinsurance", "Catastrophe event exposure report agent", 3, 2, 3, 3, 4, 4, 3, 3),
    ("R1", "Risk / compliance", "Regulatory filing and rate-filing prep agent", 3, 2, 3, 3, 3, 3, 3, 3),
    ("R2", "Risk / compliance", "Complaints triage and root-cause agent", 3, 4, 4, 4, 3, 3, 4, 4),
    ("R3", "Risk / compliance", "AI model inventory and governance documentation agent", 2, 2, 3, 4, 4, 4, 3, 3),
    ("O1", "Operations", "Staff policy and underwriting guideline Q&A", 2, 5, 4, 5, 4, 3, 5, 5),
    ("O2", "Operations", "Premium and commission reconciliation agent", 3, 4, 3, 3, 4, 4, 4, 4),
    ("O3", "Operations", "IT and legacy policy-system code agent", 3, 2, 3, 3, 4, 3, 2, 3),
]
WEIGHTS = {  # hypothetical decision: three buyer profiles
    "balanced":     {"value": .22, "volume": .10, "data": .14, "integ": .10, "reg": .14, "errtol": .10, "proof": .12, "adopt": .08},
    "risk-averse":  {"value": .15, "volume": .08, "data": .14, "integ": .08, "reg": .25, "errtol": .18, "proof": .06, "adopt": .06},
    "speed-to-value": {"value": .20, "volume": .14, "data": .16, "integ": .14, "reg": .08, "errtol": .06, "proof": .16, "adopt": .06},
}

def score(row, w):
    total = 0.0
    for i, c in enumerate(CRIT):   # plain left-to-right addition, so ties sort the same on every Python version
        total += w[c] * row[3 + i]
    return total / 5 * 100

ranks = {}
for prof, w in WEIGHTS.items():
    assert abs(sum(w.values()) - 1) < 1e-9
    order = sorted(IDEAS, key=lambda r: (-score(r, w), r[0]))
    ranks[prof] = {r[0]: k + 1 for k, r in enumerate(order)}

w = WEIGHTS["balanced"]
order = sorted(IDEAS, key=lambda r: (-score(r, w), r[0]))
print(f"{len(IDEAS)} ideas scored on {len(CRIT)} criteria (1-5); score = weighted sum, 0-100\n")
print(f"{'#':>2} {'id':3} {'idea':54} {'score':>5}  {'risk-averse':>11} {'speed':>5}")
for k, r in enumerate(order[:12], 1):
    print(f"{k:>2} {r[0]:3} {r[2][:54]:54} {score(r, w):5.1f}  {ranks['risk-averse'][r[0]]:>11} {ranks['speed-to-value'][r[0]]:>5}")
print("\nTop 5 in every profile:", ", ".join(r[0] for r in IDEAS if all(ranks[p][r[0]] <= 5 for p in WEIGHTS)) or "none")
print("Top 10 in every profile:", ", ".join(r[0] for r in IDEAS if all(ranks[p][r[0]] <= 10 for p in WEIGHTS)))
print("\nBottom 5 (balanced):", ", ".join(f"{r[0]} {score(r, w):.0f}" for r in order[-5:]))
print("\nPick (balanced #1):", order[0][0], "-", order[0][2])
