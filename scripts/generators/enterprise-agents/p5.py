HERO = 'The biggest software companies are betting that agents will be sold inside the platforms enterprises already use, while start-ups bet on deep vertical products and the labs bet on selling agents directly. This part maps the bets, reads the numbers they have published, and scores where the next agent products could be: the workflows with high labour costs, checkable results and weak incumbents.'
CAV = 'Platform figures are company statements from earnings calls and press releases, as reported ⚠️ where we did not read the primary filing. The opportunity scores are our judgement with the criteria and weights shown in a runnable script; change them to test your own idea.'

sec('platforms', 'The platform bets',
tbl(['Company', 'Agent bet', 'What it has said ⚠️'], [
['Salesforce', 'Agentforce on top of CRM data', 'About half of its own support conversations handled by AI; support staff from ~9,000 to ~5,000 (Aug 2025)'],
['ServiceNow', 'AI agents in IT, HR and customer workflows', 'AI products passed $1B annual contract value; customers with agents in production up ninefold in nine months (Q2 2026)'],
['Microsoft', 'Copilot Studio and agents in Microsoft 365 and Dynamics', 'See our <a href="agentic-copilot-studio.html">Copilot Studio teardown</a>'],
['Google', 'Agent platforms on Google Cloud; Gemini in Workspace', 'See <a href="agentic-vertex-foundry.html">Vertex and Foundry</a>'],
['Amazon', 'Bedrock AgentCore for building agents', 'See <a href="agentic-bedrock-agentcore.html">AgentCore</a>'],
['SAP, Oracle, Workday', 'Agents inside ERP, finance and HR suites', 'Not checked in detail ⚠️'],
['UiPath and RPA vendors', 'From scripted bots to agentic automation', 'Not checked in detail ⚠️']]) +
pts(('The logic (our reading).', ['Platforms own the data and the workflow, so their agents can act inside them with permissions already in place. Their risk: per-seat pricing shrinks as agents do the work (see <a href="vertical-agents-business.html">the business of agent companies</a>).'])) + MAP)

sec('three', 'Three kinds of bet',
tbl(['Bet', 'Who', 'Strength', 'Weakness'], [
['Agents inside platforms', 'Salesforce, ServiceNow, Microsoft, SAP', 'Data, distribution, trust', 'Seat pricing; generic agents'],
['Vertical agent products', 'Sierra, Harvey, Abridge and others', 'Depth in one workflow', 'Integrations, sales cycles'],
['Labs selling direct', 'Anthropic, OpenAI, Google', 'Best models, lowest cost', 'Less domain depth'],
['Services firms', 'Accenture, Indian IT, boutiques', 'Relationships, delivery capacity', 'Per-person revenue shrinks']]))

sec('money', 'Where the money is going',
pts('Funding for vertical agent companies in 2025–26 is covered in <a href="vertical-agents-map.html">Agents as Products</a> and the <a href="../pages/ai-market-map.html">AI Market Map</a>.', 'Accenture reported $2.2 billion of “advanced AI” bookings in one quarter (Q1 FY2026) and about $11.5 billion cumulatively, then stopped reporting the category separately because it had become part of most work (company figures ⚠️).', 'Indian IT firms report AI as most of their new deal wins while warning of price deflation (Part 3).'))

sec('score', 'Scoring the next opportunities',
RUN('ent-agents-bets', 'opportunity_score.py') +
fig('8-opportunity.svg', 'Bars: prior authorisation 3.85, claims triage 3.80, KYC 3.70, invoice matching 3.60, freight paperwork 3.45, support chat 3.00, public casework 2.90, construction bids 2.90', 'From the script output (our scores).') +
pts(('Reading the output.', ['Healthcare prior authorisation, insurance claims triage and KYC score highest: expensive labour, checkable steps, incumbents that are not yet strong, and rules that reward audit trails.', 'General support chat scores lower despite being easy to automate, because the market is crowded (Part 2 of Agents as Products).', 'These are our weights; the point is the method.'])))

sec('gaps', 'Gaps worth a closer look (our reading)',
tbl(['Gap', 'Why it is open'], [
['Prior authorisation and billing appeals', 'Payers and providers both automating; rules change often'],
['Insurance subrogation and recovery', 'Document-heavy, money recovered is measurable'],
['Trade, customs and freight documents', 'Fragmented data, many small firms'],
['Regulatory reporting drafts', 'Repetitive, checkable, audit trail valued'],
['SME back office in emerging markets', 'Cheap agents for firms that never had software (see India below)'],
['Agent operations tools', 'Every deployment needs monitoring, evals, cost control (see <a href="adlc-operations-observability.html">operations</a>)']]))

sec('india', 'India: buyer and builder',
pts('Indian IT services and global capability centres (GCCs) both buy agents for their own delivery and build them for clients (see <a href="tech-jobs-offshoring-ai.html">offshoring and AI</a>).', 'Large domestic opportunities: banking KYC at UPI scale, insurance claims, government services, SME accounting; Indic-language voice agents are a requirement (see <a href="voice-agents-production.html">voice in production</a>).', 'The open question is pricing: per-person contracts become per-outcome contracts (Part 6).'))

sec('signals', 'Signals to watch in 2027',
pts('Whether platform vendors report agent revenue separately, or bury it (Accenture stopped breaking it out).', 'Outcome-based pricing spreading beyond support.', 'Gartner’s cancellation forecast: are projects being cut or scaled?', 'Headcount at BPO and IT services firms.', 'Labs’ direct enterprise agent products versus vertical start-ups (see <a href="market-lab-playbooks-2026.html">lab playbooks</a>).'))

sec('sources', 'Sources',
pts(A('https://fortune.com/2025/09/02/salesforce-ceo-billionaire-marc-benioff-ai-agents-jobs-layoffs-customer-service-sales/', 'Fortune: Salesforce'), A('https://www.subscriptioninsider.com/blog/servicenow-subscription-revenue-rises-25-as-ai-contract-value-tops-1-billion-news', 'Subscription Insider: ServiceNow Q2 2026 ⚠️'), A('https://www.constellationr.com/insights/news/accenture-says-advanced-ai-so-pervasive-it-wont-break-it-out-anymore', 'Constellation Research: Accenture stops breaking out AI ⚠️'), A('https://www.theregister.com/2026/04/28/tcs_infosys_wipro_hcl_fy26/', 'The Register: Indian IT FY26'), 'Script: <code>data/code/ent-agents-bets/opportunity_score.py</code>'))
JS = ''
