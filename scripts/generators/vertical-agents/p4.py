HERO = 'Agent companies are valued at many times their revenue on the bet that they will take a share of labour budgets, not just software budgets. This closing part looks at the business underneath: why seat pricing breaks when agents do the work, what margins look like after paying for models, which moats hold up when the labs compete, and how a buyer should choose between building, buying a vertical agent, or using a lab’s own agent.'
CAV = 'The seat-compression script and the margin ranges are our toy models with example inputs. Company examples and valuation multiples are press and tracker reports ⚠️. The buyer chooser is our reading. Disclosure: Anthropic sells models to many of these companies and competes with some of them.'

sec('seats', 'Why seat pricing breaks',
RUN('vertical-agents-business', 'seat_compression.py') +
fig('5-seats.svg', 'Five years: seat revenue falls from 6.8k to 1.8k a month while outcome revenue grows from 5k to 37k', 'From the script output (example inputs).') +
pts(('Reading the output.', ['As the AI share of tickets rises from 10% to 75%, the customer needs 12 human agents instead of 45, so seat revenue falls by almost three-quarters.', 'Outcome revenue grows more than sevenfold, and the customer’s total support cost still falls to 45% of year one.', 'A vendor paid per seat is paid less the better its AI gets; a vendor paid per outcome is paid more. That is why help-desk vendors are moving to outcome pricing (our reading).'])) + MAP)

sec('margins', 'Margins after paying for models',
tbl(['Cost line', 'What drives it'], [
['Model tokens', 'Conversation length, model choice, retries; falls as prices fall'],
['Infrastructure', 'Hosting, retrieval, sandboxes, monitoring'],
['Deployment people', 'Forward deployed engineers, solutions engineers, support'],
['Evaluation and review', 'Test sets, human reviewers, domain experts']]) +
pts(('Our reading.', ['Agent companies have lower gross margins than classic software because every task costs tokens; the gap narrows as model prices fall and as companies route easy work to cheaper models (see <a href="agentic-llm-gateway.html">LLM gateways</a>).', 'Code agents are the extreme case: heavy users can cost more in tokens than they pay, which is why plans moved to usage allowances ⚠️.'])))

sec('moats', 'Which moats hold up?',
tbl(['Moat', 'Strength (our reading)', 'Why'], [
['Integrations and workflow', 'Strong', 'Months of work per customer to connect systems and agree policies'],
['Customer trust and contracts', 'Strong', 'Security reviews, outcome definitions and audit histories are slow to rebuild'],
['Domain evaluation data', 'Medium–strong', 'Test sets built from real tickets, contracts or code reviews show what “good” means'],
['Forward deployed engineers', 'Medium', 'Wins deployments, but competitors can hire the same people'],
['Prompts and harness', 'Weak', 'Easy to copy; labs ship harnesses too'],
['Model access', 'None', 'Everyone rents the same models']]) +
'<p>This matches the pattern in our <a href="market-commoditisation-2026.html">commoditisation brief</a>: value moves to the layers that are hard to copy.</p>')

sec('labs', 'When the lab ships the same product',
pts(('Where vertical companies are most exposed (our reading).', ['Horizontal jobs any developer or office worker does: coding, writing, research, simple support.']),
('Where they are safer.', ['Regulated work (law, health, finance), heavy integration with industry systems, and outcome contracts that need someone to stand behind the result.']),
('What to watch.', ['Lab pricing for their own agents; whether labs sell outcome contracts; whether vertical companies train their own models; acquisitions (Cognition bought Windsurf; a SpaceX acquisition of Cursor was reported ⚠️).'])))

sec('multiples', 'Reading the valuations',
tbl(['Company', 'Valuation ⚠️', 'Revenue figure ⚠️', 'Rough multiple'], [
['Harvey', '$11B (Mar 2026)', '~$300M ARR (May 2026)', '~37×'],
['Legora', '$5.6B', '$100M ARR (Apr 2026)', '~56× (Sacra)'],
['Sierra', '~$15.8B (May 2026)', '~$400M ARR (Oct 2026)', '~40×'],
['Cognition', '$26B (May 2026)', '~$492M ARR (May 2026)', '~53×'],
['Cursor', '$60B (reported acquisition, Jun 2026)', '~$4B (Jun 2026)', '~15×']]) +
'<p>Multiples are our arithmetic on reported figures from different dates; they are rough. High multiples price in fast growth; Cursor’s lower multiple at a much larger size shows how investors discount as growth slows (our reading).</p>')

sec('choose', 'Build, buy a vertical agent, or use a lab’s agent?',
tbl(['If…', 'Lean towards'], [
['The job is your core product and you have engineers', 'Build on a framework and runtime'],
['The job is regulated or deeply tied to industry systems', 'A vertical agent company'],
['The job is general (coding, writing, research)', 'A lab’s own agent or a code-agent company; compare prices'],
['You want to pay only for results', 'An outcome-priced vendor, with a tested outcome definition'],
['You worry about lock-in', 'Multi-model vendors; keep your policies and test sets portable']]) +
'<p>Our reading. The cost side of building is in the <a href="agentic-blueprint-compared.html">production blueprints</a>; the people side in <a href="fde-engagement.html">the FDE engagement</a>.</p>')

sec('founders', 'If you are starting one',
pts('Pick a job where results can be checked cheaply; that makes outcome pricing and fast sales possible.', 'Own a workflow and its data, not just a prompt.', 'Stay multi-model from day one.', 'Budget for deployment people; early customers need hands-on help.', 'Write the outcome definition with your first customers, then build your evaluation set from it.', 'Assume a lab will ship a general version of your product within a year (our reading).'))

sec('future', 'What could change by 2028 (our prediction)',
pts('More outcome pricing in support, IT and back-office work; seat pricing survives where experts review every output.', 'Consolidation: incumbents buy agent companies, and agent companies buy each other.', 'Labs move into the largest verticals directly, starting with code and support.', 'Cheaper models raise margins for vendors that route well, and lower prices for buyers.'))

sec('checklist', 'Series checklist',
pts('Know whether you are buying software (seats) or work (outcomes).', 'Run the vendor’s price on your own volumes.', 'Define the outcome before signing.', 'Ask which models the vendor uses and how it changes them.', 'Keep your data, policies and test sets portable.'))

sec('sources', 'Sources',
pts(A('https://www.sacra.com/c/harvey', 'Sacra: Harvey and Legora ⚠️'), A('https://www.sacra.com/c/sierra', 'Sacra: Sierra ⚠️'), A('https://siliconangle.com/2026/05/27/vibe-coding-startup-cognition-doubles-valuation-new-1b-round/', 'SiliconANGLE: Cognition'), A('https://dealroom.co/news/134107-cursor-tops-4b-annualized-revenue/', 'Dealroom: Cursor ⚠️'), A('https://fin.ai/pricing', 'Fin pricing page'), A('https://decagon.ai/resources/pricing-ai-agents', 'Decagon: pricing AI agents'), 'Script: <code>data/code/vertical-agents-business/seat_compression.py</code>', 'Company data: <code>data/agent-companies.json</code>'))
JS = ''
