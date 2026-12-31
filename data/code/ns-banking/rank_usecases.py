"""rank_usecases.py - score and rank 32 agentic use cases for a bank.

Every score below is OUR JUDGEMENT (1 = worst, 5 = best) for a mid-size universal
bank, made from public evidence cited in the article. Weights are a hypothetical
decision. Risk-type criteria are scored as "ease": 5 = low risk / easy.
"""
CRIT = ["value", "volume", "data", "integ", "reg", "errtol", "proof", "adopt"]
LABEL = {"value": "value at stake", "volume": "frequency/volume", "data": "data readiness",
         "integ": "integration ease", "reg": "regulatory safety", "errtol": "error tolerance",
         "proof": "time to proof", "adopt": "adoption ease"}
IDEAS = [  # (id, stage, idea, value, volume, data, integ, reg, errtol, proof, adopt)
    ("K1", "Onboarding/KYC", "Retail & SME onboarding document agent", 4, 5, 3, 3, 3, 3, 3, 4),
    ("K2", "Onboarding/KYC", "Corporate KYC & beneficial-ownership research agent", 4, 3, 3, 3, 3, 3, 3, 4),
    ("K3", "Onboarding/KYC", "Periodic KYC refresh agent", 4, 4, 4, 3, 3, 3, 4, 4),
    ("K4", "Onboarding/KYC", "Source-of-wealth narrative agent (private bank)", 3, 2, 3, 3, 3, 3, 3, 3),
    ("F1", "Financial crime", "AML alert investigation agent (L1 triage + case file)", 5, 5, 4, 3, 3, 3, 5, 3),
    ("F2", "Financial crime", "SAR narrative drafting assistant", 4, 3, 4, 4, 2, 2, 4, 3),
    ("F3", "Financial crime", "Sanctions screening hit disposition agent", 4, 5, 4, 3, 2, 1, 4, 3),
    ("F4", "Financial crime", "Adverse media screening agent", 3, 4, 3, 4, 3, 3, 4, 4),
    ("F5", "Financial crime", "Scam / APP fraud claim handling agent", 4, 4, 3, 3, 3, 3, 3, 3),
    ("F6", "Financial crime", "Mule-network follow-up investigator", 4, 3, 3, 2, 3, 3, 3, 3),
    ("L1", "Lending", "Commercial credit memo drafting agent", 4, 3, 3, 3, 3, 3, 4, 3),
    ("L2", "Lending", "Covenant monitoring from borrower financials", 3, 3, 3, 3, 4, 4, 4, 4),
    ("L3", "Lending", "SME loan pre-underwriting agent", 4, 4, 3, 3, 1, 2, 3, 3),
    ("L4", "Lending", "Mortgage document verification agent", 3, 4, 4, 3, 2, 3, 4, 4),
    ("L5", "Lending", "Collections & hardship conversation agent", 3, 4, 3, 3, 1, 2, 3, 2),
    ("P1", "Payments & ops", "Payment repair / exception agent (ISO 20022)", 3, 5, 4, 3, 4, 3, 4, 4),
    ("P2", "Payments & ops", "Trade-finance document checking agent", 3, 3, 3, 3, 3, 3, 3, 3),
    ("P3", "Payments & ops", "Reconciliation break investigation agent", 3, 4, 4, 3, 4, 4, 4, 4),
    ("P4", "Payments & ops", "Corporate actions processing agent", 2, 3, 3, 2, 4, 3, 3, 3),
    ("P5", "Payments & ops", "Card dispute / chargeback agent", 3, 5, 4, 3, 3, 3, 4, 4),
    ("S1", "Servicing", "Retail service agent that takes account actions", 4, 5, 3, 2, 2, 2, 3, 3),
    ("S2", "Servicing", "Relationship-manager meeting prep agent", 3, 4, 3, 3, 4, 4, 4, 4),
    ("S3", "Servicing", "Complaint triage & root-cause agent", 3, 4, 4, 4, 3, 3, 4, 4),
    ("S4", "Servicing", "Wealth adviser research assistant", 3, 3, 3, 3, 2, 3, 3, 3),
    ("R1", "Risk/finance/reg", "Regulatory change mapping agent", 3, 3, 3, 4, 4, 4, 3, 3),
    ("R2", "Risk/finance/reg", "Regulatory reporting QA & lineage agent", 4, 3, 2, 2, 3, 3, 2, 3),
    ("R3", "Risk/finance/reg", "Model validation documentation agent", 3, 2, 3, 4, 4, 4, 3, 3),
    ("R4", "Risk/finance/reg", "Internal audit testing agent", 3, 3, 3, 3, 4, 4, 3, 3),
    ("R5", "Risk/finance/reg", "Staff policy & procedure Q&A agent", 2, 5, 4, 5, 4, 3, 5, 5),
    ("R6", "Risk/finance/reg", "Stress-test / ICAAP narrative drafting", 2, 1, 3, 4, 3, 4, 3, 3),
    ("T1", "Technology", "Legacy COBOL modernisation agent", 4, 2, 3, 3, 4, 3, 2, 3),
    ("T2", "Technology", "IT incident triage agent", 3, 4, 4, 3, 4, 4, 4, 4),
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
