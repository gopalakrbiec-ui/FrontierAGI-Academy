HERO = 'Customer support is where agents were first sold on results: the vendor is paid when the agent resolves a conversation, not for each seat. This part looks at Sierra, Decagon and Intercom’s Fin, what a support agent actually does on a refund ticket, the three ways they charge, and a runnable model of when per-resolution pricing makes money for the vendor and when it does not.'
CAV = 'Pricing: Fin’s $0.99 per outcome is on its own pricing page; Decagon describes its per-conversation and per-resolution options on its own site but does not publish rates; Sierra’s outcome pricing is widely reported, and the ~$1.50 per resolution figure comes from one secondary source ⚠️. Funding and revenue figures are press or tracker reports ⚠️. The margin script uses example inputs, not any vendor’s numbers.'

sec('job', 'What a support agent does',
pts(('The same refund ticket as our other series.', ['“My order arrived broken, I want a refund.” The agent verifies the customer, looks up the order, checks the refund policy, refunds under $100 itself, and hands over to a human above that with a summary.']),
('What has to be connected.', ['Help desk (tickets and chat), order and billing systems, the help-centre articles, identity checks, and the channel: web chat, email, SMS, voice (see <a href="voice-agents-map.html">voice agents</a>).']),
('How it is checked.', ['Policies are written as instructions; test conversations are replayed before each change; a share of real conversations is reviewed by people.'])) + MAP)

sec('players', 'Sierra, Decagon and Fin',
tbl(['', 'Sierra', 'Decagon', 'Intercom Fin'], [
['Founded / origin', 'Start-up founded by Bret Taylor and Clay Bavor ⚠️', 'Start-up', 'Product of Intercom, a help-desk company'],
['Latest reported round ⚠️', '$950M, May 2026, about $15B–15.8B', '$250M Series D, Jan 2026, $4.5B', 'n/a (part of Intercom; a Salesforce deal was reported once and is unconfirmed ⚠️)'],
['Reported revenue ⚠️', 'About $100M ARR Nov 2025 → about $400M Oct 2026 (estimates)', 'Not published', 'Estimates differ widely'],
['How it charges', 'Per resolved conversation (reported)', 'Per conversation (most customers, per Decagon) or per resolution', '$0.99 per outcome (pricing page)'],
['Sold to', 'Large consumer brands', 'Consumer and tech companies', 'Intercom customers and others (Fin works with other help desks ⚠️)']]) +
'<p>Our table keeps to what we could source; product claims (resolution rates, customer counts) are vendor statements and are not repeated here.</p>')

sec('pricing', 'Three ways to charge',
fig('2-pricing.svg', 'Per seat, per use and per outcome, with risk moving from customer to vendor', 'Examples from company pages and press.') +
pts(('Per seat.', ['The old help-desk model: $ per human agent per month. It stops making sense when the AI does most of the work, because the number of seats falls (see <a href="vertical-agents-business.html">Part 4</a>).']),
('Per conversation.', ['Decagon says most of its customers choose a fixed rate per conversation: predictable for both sides, and the vendor is paid even when the agent hands over to a human.']),
('Per resolution (outcome).', ['Fin and Sierra charge only when the agent resolves the conversation. The customer pays for results; the vendor carries the cost of failures.'])))

sec('margin', 'When does per-resolution pricing pay?',
RUN('vertical-agents-support', 'resolution_margin.py') +
fig('4-margin.svg', 'Margins at 40 to 80 percent resolution: per-resolution from 24 to 62 percent, per-conversation flat at 50 percent', 'From the script output (example inputs).') +
pts(('Reading the output.', ['With these example inputs, each conversation costs the vendor about $0.30 in model and hosting costs, whether it is resolved or not.', 'At $0.99 per resolution the vendor breaks even at a 30% resolution rate; above about 60% it earns more than it would charging $0.60 per conversation.', 'So outcome pricing rewards a vendor that is confident its agent resolves most conversations, and punishes one that is not.']),
('What the toy leaves out.', ['Deployment work, forward deployed engineers, discounts and minimum commitments, and the fact that cheaper models keep lowering the cost line (see <a href="ai-economy-cheap-intelligence.html">cheap intelligence</a>).'])))

sec('define', 'The hard part: what counts as “resolved”?',
pts('Did the customer stop replying, or did they get what they wanted?', 'Does a conversation count if the customer comes back two days later with the same problem?', 'Does a polite hand-over to a human count as a resolution or a failure?', 'Who decides: the vendor’s classifier, a survey, or the customer’s own data?') +
pts(('Our reading.', ['Outcome contracts need a written definition of an outcome, a dispute process and an audit sample, in the same way that an outsourcing contract defines service levels. Buyers should test the definition on their own past tickets before signing.'])))

sec('incentives', 'Whose incentives line up?',
tbl(['Pricing', 'Vendor wants', 'Risk for the buyer'], [
['Per seat', 'More human seats', 'Paying for seats nobody needs as AI grows'],
['Per conversation', 'More conversations', 'Pays for failed conversations; little pressure on quality'],
['Per resolution', 'More resolutions', 'Vendor may count easy “resolutions”, or steer customers away from humans']]) +
'<p>None is perfect. Per resolution aligns best with the buyer’s goal, provided “resolved” is defined well (our reading).</p>')

sec('build', 'Build it yourself or buy?',
tbl(['Factor', 'Build on a framework', 'Buy a support agent'], [
['Time to launch', 'Months (see the <a href="agentic-blueprint-compared.html">production blueprints</a>)', 'Weeks, with the vendor’s engineers'],
['Cost structure', 'Engineers + model tokens; cheap per conversation at scale', 'Per conversation or resolution; no team needed'],
['Control', 'Full: models, data, prompts', 'Limited to what the vendor exposes'],
['Best when', 'Support is core and volume is very high', 'Support is important but not your product']]) +
'<p>The frameworks and runtimes for building it yourself are covered in <a href="agentic-frameworks-compared.html">frameworks compared</a> and <a href="agentic-runtimes-compared.html">runtimes compared</a>.</p>')

sec('buyer', 'Questions a buyer should ask',
pts('How exactly is a resolution defined, and can we audit it?', 'What happens to price and quality if your model supplier changes?', 'Which of our systems does the agent write to, and with what permissions?', 'How do customers reach a human, and how fast?', 'Who owns the conversation data and the evaluation sets built from it?', 'Can we leave, and take our policies and test sets with us?'))

sec('checklist', 'Support agent checklist',
pts('A written outcome definition tested on past tickets.', 'Refund and account actions behind limits and approvals.', 'A fast route to a human with a summary.', 'Weekly review of a sample of conversations.', 'A price model you have run on your own volumes.'))

sec('sources', 'Sources',
pts(A('https://fin.ai/pricing', 'Fin pricing page ($0.99 per outcome)'), A('https://decagon.ai/resources/pricing-ai-agents', 'Decagon: pricing AI agents'), A('https://www.bloomberg.com/news/articles/2026-01-28/ai-customer-support-startup-decagon-valued-at-4-5-billion', 'Bloomberg: Decagon at $4.5B'), A('https://siliconangle.com/2026/05/04/ai-agent-startup-sierra-valued-15b-new-950m-funding-round', 'SiliconANGLE: Sierra raises $950M'), A('https://www.sacra.com/c/sierra', 'Sacra: Sierra ⚠️'), A('https://fourweekmba.com/ai-sierra-eyes-30b-valuation-75x-its-400m-revenue-run-rate/', 'FourWeekMBA: Sierra pricing and valuation talks ⚠️'), 'Script: <code>data/code/vertical-agents-support/resolution_margin.py</code>'))
JS = ''
