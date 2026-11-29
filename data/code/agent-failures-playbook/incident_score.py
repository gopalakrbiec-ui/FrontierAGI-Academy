# Which of the 14 public incidents in this series would a given set of controls have stopped?
# The incident -> controls mapping is our reading of each case's root cause.
STOPS = {
    "Mata v. Avianca (fake citations)": {"verify_sources"},
    "Chevy $1 Tahoe": {"scope_limits", "output_checks"},
    "Air Canada refund policy": {"grounding", "verify_sources"},
    "NYC MyCity": {"grounding", "domain_tests"},
    "Cursor support bot": {"grounding", "label_ai", "human_route"},
    "GitHub MCP leak": {"least_privilege", "untrusted_isolation"},
    "EchoLeak": {"untrusted_isolation", "egress_limits"},
    "Supabase MCP leak": {"least_privilege", "untrusted_isolation"},
    "Amazon Q wiper prompt": {"supply_chain_review"},
    "Replit production delete": {"prod_separation", "approve_irreversible"},
    "Gemini CLI lost files": {"verify_results", "version_control"},
    "Claude Code photos (user report)": {"sandbox_paths", "approve_irreversible"},
    "DataTalks.Club Terraform": {"approve_irreversible", "independent_backups"},
    "48,000 files (user report)": {"sandbox_paths", "version_control"},
}
DESIGNS = {
    "Chatbot with grounding only": {"grounding"},
    "Typical coding agent setup": {"version_control", "approve_irreversible"},
    "Hardened agent (our checklist)": {"grounding", "verify_sources", "domain_tests", "label_ai", "human_route",
        "scope_limits", "output_checks", "least_privilege", "untrusted_isolation", "egress_limits",
        "supply_chain_review", "prod_separation", "approve_irreversible", "verify_results",
        "version_control", "sandbox_paths", "independent_backups"},
}
for name, have in DESIGNS.items():
    # an incident counts as stopped if the design has at least one of its controls
    stopped = [i for i, need in STOPS.items() if need & have]
    print(f"{name:<32} stops {len(stopped):>2} of {len(STOPS)}")
best = {}
for need in STOPS.values():
    for c in need: best[c] = best.get(c, 0) + 1
print("Controls that appear in the most incidents:")
for c, n in sorted(best.items(), key=lambda x: (-x[1], x[0]))[:5]:
    print(f"  {c:<22} {n}")
