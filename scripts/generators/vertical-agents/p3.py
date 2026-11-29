HERO = 'Law and software are the two professions where agents earned the most money in 2025–26, for different reasons. Legal agents sell to firms that bill by the hour and worry about accuracy; code agents sell to developers who already buy tools and can check results with tests. This part looks at Harvey and Legora, Cursor and Cognition, how each is built and priced, and what happens when the model labs ship their own versions.'
CAV = 'Revenue and valuation figures are press or tracker reports ⚠️ (Sacra, Dealroom, Bloomberg, TechCrunch, SiliconANGLE); the reported SpaceX acquisition of Cursor and Cognition’s later revenue figures appear in few sources and conflict ⚠️. Harvey’s model choices come from its own blog and help pages as summarised in search results. Disclosure: Anthropic’s Claude Code competes with Cursor and Cognition.'

sec('legal', 'Legal agents: what they do',
pts(('Typical tasks.', ['Drafting and reviewing contracts, due diligence over thousands of documents, legal research with citations, summarising case files, answering questions about a firm’s own past work.']),
('Why law fits.', ['Work is text, high-value and billed by the hour; firms already have review steps (associates, partners) to catch errors.']),
('Why it is hard.', ['A made-up citation can end up in a court filing; confidentiality rules limit where data can go; each firm has its own templates and preferences.'])) + MAP)

sec('harvey', 'Harvey and Legora',
tbl(['', 'Harvey', 'Legora'], [
['Reported scale ⚠️', 'About $300M ARR May 2026 (Sacra estimate), up from $195M end of 2025; 1,500+ customers, about half of the Am Law 100 (Sacra)', '$100M ARR Apr 2026 (company-reported)'],
['Latest reported valuation ⚠️', '$11B (Mar 2026, $200M round)', '$5.6B (Series D)'],
['Pricing', 'Per seat (Bloomberg)', 'Not confirmed in our sources'],
['Models', 'Multi-model: Anthropic, Google DeepMind, OpenAI; an “Auto” mode picks per task (Harvey blog and help centre)', 'Not confirmed']]) +
pts(('Bloomberg’s caution.', ['Many firms signed one-year deals, so early leads are not locked in; Harvey was valued at about 50× ARR in August 2025, against about 10× for typical software (Bloomberg, Aug 2025).'])))

sec('legalbuild', 'How a legal agent is built (our reading)',
tbl(['Layer', 'Legal version'], [
['Context', 'The firm’s document system, precedents and clause libraries, matter files, with access limited by matter and client'],
['Tools', 'Search over case law and the firm’s own documents; document comparison; drafting in Word'],
['Model routing', 'Different models per sub-task (Harvey describes splitting a request into sub-tasks and choosing a model for each)'],
['Checks', 'Citation verification, a lawyer review step, logs for each answer'],
['Security', 'Client data isolation, no training on client data, regional hosting']]) +
'<p>The layers are the same ones as in our <a href="agentic-systems-map.html">eight-layer reference stack</a>; what changes is the data and the checks.</p>')

sec('code', 'Code agents: Cursor and Cognition',
tbl(['', 'Cursor (Anysphere)', 'Cognition'], [
['Products', 'An AI code editor (a fork of VS Code) with chat, autocomplete, and agents that edit many files', 'Devin, a cloud agent that works on tasks in its own environment; Windsurf, an editor bought in 2025'],
['Reported revenue ⚠️', 'Over $2B annualised Feb 2026; about $4B by Jun 2026', 'About $492M ARR May 2026; later reports of $900M–$1B conflict'],
['Reported valuation ⚠️', '$29.3B (Nov 2025 round); $60B in a reported all-stock acquisition by SpaceX (Jun 2026)', '$26B (May 2026, $1B+ round); a $48B report is unconfirmed'],
['Pricing', 'Seat plans with usage-based allowances for model calls', 'Seats plus agent compute units ⚠️']]) +
pts(('Why code is ahead.', ['Developers buy their own tools, try them in minutes and can verify output with tests and review, so adoption spreads from individuals to companies (our reading). Our <a href="sf-what-is-a-software-factory.html">software factory series</a> follows what happens when companies run many coding agents at once.'])))

sec('labs', 'The labs build the same thing',
tbl(['Lab product', 'Competes with'], [
['Anthropic’s Claude Code (<a href="agentic-claude-code.html">teardown</a>)', 'Cursor’s agents, Devin'],
['OpenAI’s Codex (<a href="agentic-codex.html">teardown</a>)', 'Cursor, Devin'],
['Google’s Gemini CLI, Jules and Antigravity (<a href="agentic-gemini-jules.html">teardown</a>)', 'Cursor, Windsurf, Devin']]) +
pts(('The squeeze.', ['A code agent company buys tokens from labs that sell competing agents. Labs can price their own agents near cost; the vertical company must add margin on top (our reading).']),
('How the companies respond.', ['Use several labs’ models; train or fine-tune their own models for parts of the work ⚠️ (reported for Cursor and Cognition); own the editor and workflow where developers spend their day.'])))

sec('compare', 'Legal vs code, side by side',
tbl(['', 'Legal', 'Code'], [
['Buyer', 'Firm or legal department, slow procurement', 'Individual developers first, then the company'],
['How results are checked', 'Lawyer review; citations', 'Tests, CI, code review'],
['Main pricing', 'Per seat', 'Seats + usage'],
['Biggest risk', 'Accuracy and confidentiality', 'Labs shipping competing agents'],
['Moat (our reading)', 'Trust, integrations, firm data', 'Product speed, developer habit, own models']]))

sec('health', 'A note on healthcare',
pts(('Abridge.', ['Listens to a doctor–patient visit and drafts the clinical note; sold to health systems; $5.3B valuation in June 2025, extended in April 2026 at the same price ⚠️.']),
('OpenEvidence.', ['Answers clinicians’ questions from medical literature; free for verified clinicians and reported to be funded by advertising ⚠️; $12B valuation in January 2026.']),
('Our reading.', ['Healthcare products stay at autonomy levels 1–2: a clinician signs every note, and regulation limits fully automatic decisions.'])))

sec('lessons', 'What the two professions teach',
pts('Agents sell fastest where results are easy to check (tests) and slowest where checking needs an expensive expert.', 'Where an expert must check every output, the product is sold per seat to that expert.', 'Being multi-model protects a vertical company from any one lab’s prices and products.', 'Very high revenue multiples assume these companies keep their customers when labs compete directly; that is the open question.'))

sec('sources', 'Sources',
pts(A('https://www.sacra.com/c/harvey', 'Sacra: Harvey ⚠️'), A('https://sacra.com/research/harvey-at-195m-arr/', 'Sacra: Harvey at $195M ARR ⚠️'), A('https://news.bgov.com/legal-ops-and-tech/harveys-8-billion-question-can-ai-startup-match-its-hype', 'Bloomberg Law: Harvey’s $8 billion question'), A('https://www.harvey.ai/blog/why-harvey-is-multi-model-by-design', 'Harvey: multi-model by design'), A('https://help.harvey.ai/articles/harvey-ai-overview', 'Harvey help centre: which models'), A('https://techcrunch.com/2026/03/02/cursor-has-reportedly-surpassed-2b-in-annualized-revenue', 'TechCrunch: Cursor passes $2B'), A('https://dealroom.co/news/134107-cursor-tops-4b-annualized-revenue/', 'Dealroom: Cursor tops $4B ⚠️'), A('https://tech-insider.org/cursor-60-billion-valuation-anysphere-ai-coding-2026/', 'Tech Insider: SpaceX and Cursor ⚠️'), A('https://siliconangle.com/2026/05/27/vibe-coding-startup-cognition-doubles-valuation-new-1b-round/', 'SiliconANGLE: Cognition at $26B'), A('https://venturebeat.com/programming-development/cognition-follows-windsurf-acquisition-with-usd400m-fundraise-showing-strong', 'VentureBeat: Cognition after Windsurf'), A('https://sacra.com/c/abridge/', 'Sacra: Abridge ⚠️'), A('https://news.crunchbase.com/venture/openevidence-ai-doctors-doubles-valuation-seriesd/', 'Crunchbase News: OpenEvidence')))
JS = ''
