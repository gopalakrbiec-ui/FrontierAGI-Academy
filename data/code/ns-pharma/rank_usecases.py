"""rank_usecases.py - score and rank 32 agentic use cases for an innovator drug company.

Every score below is OUR JUDGEMENT (1 = worst, 5 = best) for a mid-size innovator pharmaceutical company
with marketed products in the US and EU, made from public evidence cited in the article. Weights are a
hypothetical decision. Risk-type criteria are scored as "ease": 5 = low risk / easy. Ideas that replace a
legally responsible person's judgement (causality, signal decisions, batch release) score low on regulatory safety.
"""
CRIT = ["value", "volume", "data", "integ", "reg", "errtol", "proof", "adopt"]
LABEL = {"value": "value at stake", "volume": "frequency/volume", "data": "data readiness",
         "integ": "integration ease", "reg": "regulatory safety", "errtol": "error tolerance",
         "proof": "time to proof", "adopt": "adoption ease"}
IDEAS = [  # (id, stage, idea, value, volume, data, integ, reg, errtol, proof, adopt)
    ("D1", "Discovery", "Literature and patent monitoring agent", 3, 4, 4, 4, 4, 4, 4, 4),
    ("D2", "Discovery", "Experiment planning assistant", 4, 3, 3, 3, 4, 3, 2, 3),
    ("D3", "Discovery", "Assay data curation agent", 3, 4, 3, 3, 4, 3, 3, 3),
    ("C1", "Clinical development", "Protocol drafting agent", 4, 2, 3, 3, 3, 3, 3, 3),
    ("C2", "Clinical development", "Site feasibility and selection agent", 3, 3, 3, 3, 4, 4, 3, 3),
    ("C3", "Clinical development", "Patient pre-screening for trials", 4, 3, 3, 2, 2, 3, 3, 3),
    ("C4", "Clinical development", "Clinical data query management agent", 4, 4, 4, 3, 3, 3, 4, 4),
    ("C5", "Clinical development", "Clinical study report drafting agent", 4, 3, 4, 3, 4, 3, 4, 3),
    ("C6", "Clinical development", "Trial master file quality check agent", 3, 4, 4, 3, 4, 4, 4, 4),
    ("R1", "Regulatory affairs", "Submission document assembly agent (eCTD)", 4, 3, 4, 3, 3, 3, 3, 3),
    ("R2", "Regulatory affairs", "Health-authority question response drafting", 4, 3, 4, 3, 3, 3, 3, 3),
    ("R3", "Regulatory affairs", "Label change tracking agent", 3, 3, 4, 3, 3, 3, 4, 4),
    ("R4", "Regulatory affairs", "Regulatory intelligence monitoring agent", 2, 4, 4, 4, 4, 4, 4, 4),
    ("S1", "Pharmacovigilance", "Adverse-event case intake agent", 5, 5, 4, 3, 4, 3, 5, 4),
    ("S2", "Pharmacovigilance", "Literature screening for adverse events", 4, 5, 4, 4, 4, 3, 5, 4),
    ("S3", "Pharmacovigilance", "Signal detection decisions", 5, 3, 3, 3, 1, 1, 2, 2),
    ("S4", "Pharmacovigilance", "Aggregate safety report drafting (PSUR/PBRER)", 4, 2, 4, 3, 3, 3, 3, 3),
    ("S5", "Pharmacovigilance", "Causality assessment of individual cases", 4, 5, 3, 3, 1, 1, 2, 2),
    ("M1", "Manufacturing and quality", "Deviation investigation agent", 5, 4, 3, 3, 3, 3, 4, 3),
    ("M2", "Manufacturing and quality", "Batch record review agent", 4, 4, 3, 3, 3, 3, 4, 3),
    ("M3", "Manufacturing and quality", "Change control impact assessment agent", 4, 3, 3, 3, 3, 3, 3, 3),
    ("M4", "Manufacturing and quality", "Supplier quality and audit preparation agent", 3, 3, 3, 3, 4, 4, 3, 3),
    ("M5", "Manufacturing and quality", "Automated batch release", 5, 4, 3, 2, 1, 1, 2, 1),
    ("Y1", "Supply chain", "Shortage risk monitoring agent", 4, 3, 3, 3, 4, 4, 3, 3),
    ("Y2", "Supply chain", "Serialization exception handling agent", 3, 4, 4, 3, 4, 4, 4, 4),
    ("A1", "Medical affairs and commercial", "Medical information enquiry agent (HCPs)", 4, 4, 4, 3, 2, 2, 4, 3),
    ("A2", "Medical affairs and commercial", "Promotional material review agent (MLR)", 4, 4, 4, 3, 3, 3, 4, 3),
    ("A3", "Medical affairs and commercial", "Market access dossier agent", 3, 2, 3, 3, 4, 3, 3, 3),
    ("A4", "Medical affairs and commercial", "Field call planning agent", 3, 4, 3, 3, 3, 4, 3, 3),
    ("O1", "Operations", "Staff SOP Q&A", 2, 5, 4, 5, 4, 3, 5, 5),
    ("O2", "Operations", "IT service desk agent", 2, 5, 4, 4, 4, 4, 5, 4),
    ("O3", "Operations", "Confidentiality agreement and contract review agent", 3, 4, 4, 4, 4, 3, 4, 4),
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
