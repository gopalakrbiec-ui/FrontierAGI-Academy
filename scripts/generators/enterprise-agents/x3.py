sec('reg', 'Regulation by industry',
tbl(['Industry', 'Rules that shape agent use', 'Effect'], [
['Banking', 'Model-risk management, consumer protection, KYC/AML laws', 'Slower rollout; strong audit trails'],
['Insurance', 'Fair claims handling, anti-discrimination', 'People own denials'],
['Healthcare', 'Patient privacy (e.g. HIPAA in the US), medical device rules for diagnosis', 'Clinician sign-off'],
['Public sector', 'Administrative law, freedom of information, procurement', 'Transparency and explanations'],
['Employment (all industries)', 'EU AI Act high-risk category; local automated-hiring rules ⚠️', 'Bias audits, human review'],
['All (EU)', 'EU AI Act transparency duties from August 2026 ⚠️', 'Tell people they are dealing with an AI']]) +
'<p>General summary, not legal advice; see <a href="adlc-release-rollout.html">release and rollout</a> for the EU AI Act notes.</p>')
sec('india3', 'India by industry',
tbl(['Industry', 'Agent opportunity in India (our reading)'], [
['Banking and fintech', 'KYC refresh at very large scale, UPI dispute handling, Indic-language servicing'],
['Insurance', 'Claims intake for health and motor; agent-assisted distribution'],
['Telecoms', 'Voice agents in many languages for support and collections'],
['Public services', 'Citizen services on national digital platforms; language coverage'],
['IT services and GCCs', 'Their own delivery plus building agents for global clients'],
['SMEs', 'Accounting, GST filing support, invoicing for firms that never had software']]) +
'<p>Language support and very low price points are the requirements; see <a href="local-agents-cost.html">local agents and India</a> and <a href="voice-agents-production.html">voice agents in production</a>.</p>')
sec('order', 'A rough order of adoption (our prediction)',
pts('2025–26: software, IT services, retail and telecom support, internal IT desks.', '2026–27: banking and insurance back offices, HR, finance operations.', '2027–28: healthcare administration, legal work at scale, logistics paperwork.', 'Later: public-sector casework and anything with irreversible high-stakes decisions.'))
sec('faq', 'FAQ',
tbl(['Question', 'Short answer'], [
['Which industry gains most?', 'Where labour is a large share of costs and work is digital: IT services, BPO, insurance, banking operations.'],
['Which is safest to start in?', 'Internal IT and employee services: mistakes stay inside the company.'],
['Why are banks blocking outside agents?', 'Security and liability: JPMorgan said it blocks external AI agents from customer accounts (press report ⚠️).']]))
