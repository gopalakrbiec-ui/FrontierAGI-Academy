"""rank_usecases.py - score and rank 32 agentic use cases for a health system.

Every score below is OUR JUDGEMENT (1 = worst, 5 = best) for a mid-size US health system (hospitals,
clinics, employed physicians), made from public evidence cited in the article. Weights are a hypothetical
decision. Risk-type criteria are scored as "ease": 5 = low risk / easy. Clinical-decision ideas score low on
regulatory safety because they can fall under FDA device rules and patient-safety duties.
"""
CRIT = ["value", "volume", "data", "integ", "reg", "errtol", "proof", "adopt"]
LABEL = {"value": "value at stake", "volume": "frequency/volume", "data": "data readiness",
         "integ": "integration ease", "reg": "regulatory safety", "errtol": "error tolerance",
         "proof": "time to proof", "adopt": "adoption ease"}
IDEAS = [  # (id, stage, idea, value, volume, data, integ, reg, errtol, proof, adopt)
    ("A1", "Access", "Referral and order intake agent (fax, portal, e-referral)", 4, 5, 3, 3, 4, 4, 4, 4),
    ("A2", "Access", "Scheduling and waitlist agent", 3, 5, 4, 3, 4, 4, 4, 3),
    ("A3", "Access", "Patient portal message triage and draft replies", 4, 5, 4, 4, 3, 2, 4, 3),
    ("A4", "Access", "No-show prediction and outreach agent", 3, 4, 4, 4, 4, 4, 4, 4),
    ("D1", "Documentation", "Ambient clinical documentation (scribe)", 4, 5, 3, 4, 3, 3, 4, 3),
    ("D2", "Documentation", "Discharge summary drafting agent", 4, 4, 4, 3, 3, 2, 4, 3),
    ("D3", "Documentation", "Clinical documentation integrity (CDI) query agent", 4, 4, 4, 3, 4, 3, 4, 3),
    ("K1", "Clinical decisions", "Sepsis and deterioration alerting agent", 5, 4, 3, 3, 1, 1, 2, 2),
    ("K2", "Clinical decisions", "Differential diagnosis suggestion agent", 4, 4, 3, 3, 1, 1, 2, 2),
    ("K3", "Clinical decisions", "Medication dosing recommendation agent", 4, 4, 3, 3, 1, 1, 2, 2),
    ("K4", "Clinical decisions", "Radiology worklist prioritisation", 4, 4, 3, 3, 2, 2, 3, 3),
    ("R1", "Revenue cycle", "Prior authorization agent (assemble, check, track)", 5, 5, 4, 3, 4, 4, 5, 4),
    ("R2", "Revenue cycle", "Denial management and appeal drafting agent", 5, 4, 4, 3, 4, 4, 4, 4),
    ("R3", "Revenue cycle", "Coding suggestion agent (computer-assisted coding)", 4, 5, 4, 3, 3, 3, 4, 3),
    ("R4", "Revenue cycle", "Eligibility and benefits verification agent", 3, 5, 4, 4, 4, 4, 5, 4),
    ("R5", "Revenue cycle", "Charge capture reconciliation agent", 3, 4, 3, 3, 4, 4, 4, 4),
    ("R6", "Revenue cycle", "Patient billing questions agent", 3, 4, 3, 3, 3, 3, 4, 4),
    ("R7", "Revenue cycle", "Price estimate (good faith estimate) agent", 2, 3, 3, 3, 3, 3, 3, 3),
    ("C1", "Care management", "Care-gap outreach agent", 3, 4, 4, 3, 3, 3, 4, 3),
    ("C2", "Care management", "Post-discharge follow-up call agent", 3, 4, 3, 3, 2, 2, 3, 3),
    ("C3", "Care management", "Post-acute placement and transfer coordination agent", 4, 3, 3, 2, 3, 3, 3, 3),
    ("P1", "Pharmacy", "Medication prior authorization and benefits agent", 4, 4, 4, 3, 4, 3, 4, 4),
    ("P2", "Pharmacy", "Drug shortage substitution analysis agent", 3, 2, 3, 3, 2, 2, 3, 3),
    ("O1", "Operations", "Supply chain par-level and backorder agent", 3, 3, 3, 3, 4, 4, 3, 3),
    ("O2", "Operations", "Nurse staffing and shift-fill agent", 4, 4, 3, 3, 3, 3, 3, 2),
    ("O3", "Operations", "IT service desk agent", 2, 5, 4, 4, 4, 4, 5, 4),
    ("O4", "Operations", "Staff policy and procedure Q&A", 2, 5, 4, 5, 4, 3, 5, 5),
    ("Q1", "Quality / compliance", "Quality measure and registry abstraction agent", 4, 4, 4, 3, 4, 3, 4, 4),
    ("Q2", "Quality / compliance", "Incident report triage agent", 2, 3, 3, 3, 3, 3, 3, 3),
    ("Q3", "Quality / compliance", "Credentialing and privileging packet agent", 3, 3, 3, 3, 4, 3, 3, 3),
    ("Q4", "Quality / compliance", "Clinical trial pre-screening agent", 3, 3, 3, 3, 2, 3, 3, 3),
    ("T1", "Research", "Research data request fulfilment agent", 2, 2, 3, 3, 2, 3, 3, 3),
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
