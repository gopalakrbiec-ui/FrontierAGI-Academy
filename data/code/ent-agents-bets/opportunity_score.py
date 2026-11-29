# Score candidate agent products on five criteria (1-5 each), weighted. Our criteria and example scores.
WEIGHTS = {"labour_cost": 0.25, "checkable": 0.25, "digital_records": 0.15, "weak_incumbents": 0.20, "regulation_helps": 0.15}
CANDIDATES = {  # labour cost, results checkable, digital records, incumbents weak, regulation rewards audit trails
    "Insurance claims triage":            (4, 4, 4, 3, 4),
    "Healthcare prior authorisation":     (5, 3, 3, 4, 4),
    "Accounts payable / invoice matching":(3, 5, 5, 2, 3),
    "KYC and onboarding files":           (4, 3, 4, 3, 5),
    "Freight and customs paperwork":      (3, 4, 3, 4, 3),
    "Public benefits casework":           (4, 2, 2, 4, 2),
    "General customer support chat":      (3, 4, 5, 1, 2),
    "Construction bid and permit packs":  (3, 3, 2, 4, 2),
}
scores = {k: sum(w * v for w, v in zip(WEIGHTS.values(), s)) for k, s in CANDIDATES.items()}
for k, v in sorted(scores.items(), key=lambda x: -x[1]):
    print(f"{k:<38}{v:5.2f}  {'#' * round(v * 4)}")
print("Crowded markets (weak_incumbents = 1) score low even when the work is easy to automate.")
