# Shared list of North Star Engagements parts (main "Decide" articles and "Build it" labs), in reading order.
PARTS_ALL = [  # (slug, title, emoji, short label, kind)
 ('ns-method', 'North Star Engagements, Part 0: The Method — From Every Idea to One Funded Agent', '🧭', 'The method', 'decide'),
 ('ns-method-lab', 'North Star Engagements, Part 0b: The Lab Kit — An Agent You Can Run, Cell by Cell', '🧪', 'Lab kit', 'build'),
 ('ns-banking', 'North Star Engagements, Part 1: Banking — 32 Agentic Ideas, Ranked, and an AML Alert Agent Built in Depth', '🏦', 'Banking', 'decide'),
 ('ns-banking-lab', 'North Star Engagements, Part 1b: Banking, Build It — The AML Case-File Agent in a Runnable Notebook', '🧪', 'Banking · build it', 'build'),
 ('ns-banking-build', 'North Star Engagements, Part 1c: Banking, How It Is Built — The AML Alert Agent, Component by Component', '🛠️', 'Banking · how it is built', 'howbuilt'),
 ('ns-insurance', 'North Star Engagements, Part 2: Insurance — 32 Agentic Ideas, Ranked, and a Submission Triage Agent in Depth', '🛡️', 'Insurance', 'decide'),
 ('ns-insurance-build', 'North Star Engagements, Part 2b: Insurance, How It Is Built — The Submission Triage Agent, Component by Component', '🛠️', 'Insurance · how it is built', 'howbuilt'),
 ('ns-healthcare', 'North Star Engagements, Part 3: Healthcare — 32 Agentic Ideas, Ranked, and a Prior Authorization Agent in Depth', '🏥', 'Healthcare', 'decide'),
 ('ns-healthcare-build', 'North Star Engagements, Part 3b: Healthcare, How It Is Built — The Prior Authorization Agent, Component by Component', '🛠️', 'Healthcare · how it is built', 'howbuilt'),
 ('ns-pharma', 'North Star Engagements, Part 4: Pharma — 32 Agentic Ideas, Ranked, and an Adverse-Event Intake Agent in Depth', '💊', 'Pharma', 'decide'),
 ('ns-pharma-build', 'North Star Engagements, Part 4b: Pharma, How It Is Built — The Adverse-Event Intake Agent, Component by Component', '🛠️', 'Pharma · how it is built', 'howbuilt'),
]
def part_no(slug):
    return {'ns-method': '0', 'ns-method-lab': '0b', 'ns-banking': '1', 'ns-banking-lab': '1b', 'ns-banking-build': '1c', 'ns-insurance': '2', 'ns-insurance-build': '2b', 'ns-healthcare': '3', 'ns-healthcare-build': '3b', 'ns-pharma': '4', 'ns-pharma-build': '4b'}[slug]
def series_box(here, E):
    rows = ''.join(('<li class="here">' if p[0] == here else '<li>') + f'<span>{p[2]} Part {part_no(p[0])}{" · Build" if p[4] in ("build", "howbuilt") else ""}</span> '
                   + (f'<b>{E(p[1].split(": ", 1)[1])}</b>' if p[0] == here else f'<a href="{p[0]}.html">{E(p[1].split(": ", 1)[1])}</a>') + '</li>' for p in PARTS_ALL)
    return ('<div class="wr-box sf-ser"><b class="l">🧭 North Star Engagements · each part has a Decide article and a Build-it lab</b><ol>' + rows +
            '</ol><p>Coming next, one pair each: manufacturing, retail, logistics, energy, telecom, public sector; then finance, legal, procurement, sales, customer service, IT, HR and marketing.</p>'
            '<p>Related: <a href="fde-engagement.html">inside an FDE engagement</a> · <a href="agentic-blueprint-compared.html">production agent blueprints</a> · <a href="eval-agent-testset.html">eval your own agent</a> · <a href="agent-failures-playbook.html">agent failures</a> · <a href="capstone-build-one-agent.html">capstone: one agent, end to end</a>.</p></div>')
