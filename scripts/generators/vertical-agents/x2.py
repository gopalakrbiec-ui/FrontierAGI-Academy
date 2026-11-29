sec('example', 'Worked example: one month at a retailer (made up)',
tbl(['Item', 'Value'], [
['Conversations a month', '100,000'],
['Resolved by the agent', '62% (62,000)'],
['Per-resolution bill at $0.99', '$61,380'],
['Same volume at $0.60 per conversation', '$60,000'],
['Human agents needed for the other 38,000 at 1,000 each', '38'],
['Vendor’s model and hosting cost at $0.30 per conversation', '$30,000']]) +
pts(('What the buyer learns.', ['At this resolution rate the two price models cost almost the same; the choice is about who carries the risk if the rate drops.', 'If resolution falls to 45%, the per-resolution bill drops to $44,550, while per-conversation stays at $60,000: the buyer is protected, the vendor is not.'])))
sec('ops', 'What running a support agent looks like',
tbl(['Task', 'How often', 'Who'], [
['Review a sample of conversations', 'Weekly', 'Support lead + vendor'],
['Update policies and help articles the agent quotes', 'When they change', 'Support operations'],
['Replay the test set after changes', 'Every change', 'Vendor or your team'],
['Check resolution rate, repeat contacts and satisfaction together', 'Weekly dashboard', 'Support lead'],
['Audit a sample of counted “resolutions”', 'Monthly', 'Finance or procurement']]) +
'<p>Many of these practices come from the agent lifecycle; see <a href="adlc-operations-observability.html">operations and observability</a>.</p>')
sec('voice', 'Support by phone',
pts('Support agents increasingly take phone calls as well as chat; latency and turn-taking add new problems.', 'Sierra and others sell voice agents ⚠️; the technical side is in our <a href="voice-agents-map.html">voice agents series</a> and the <a href="../pages/voice-call-latency.html">voice call map</a>.', 'Outcome definitions get harder on the phone: a caller who hangs up may be satisfied or furious.'))
sec('faq', 'FAQ',
tbl(['Question', 'Short answer'], [
['Is $0.99 per resolution cheap?', 'Against a human-handled ticket costing a few dollars it usually is; against your own build at high volume it may not be (our reading).'],
['Can the vendor game resolutions?', 'Yes, unless the definition counts repeat contacts and you audit samples.'],
['Do customers like support agents?', 'Vendor surveys say yes; independent data is thin. Measure satisfaction yourself.'],
['What about refunds and money?', 'Put limits and human approval above a threshold, as in our refund example.']]))
