HERO = ('Clients rarely lack AI ideas. They lack a way to choose between forty of them, prove the chosen one works and know what it will really cost. '
        'This is the method every article in this series follows: map every agentic idea in an industry or function, rank them in the open, then take the winner '
        'all the way from a baseline to a funded, reversible roadmap.')
CAV = ('This is a method article. The six example ideas and every number in its script are made up to show the arithmetic. '
       'The industry articles that follow apply the method to real regulations, real products and real published results, with every made-up choice marked 🔶.')

sec('why', 'Why clients need a North Star, not a pilot',
P('Most enterprise AI programmes do not fail because the model is weak. They fail in the space around the model: nobody measured the work before the pilot, '
  'so nobody can say whether it improved; the use case was chosen because a senior person liked the demo; the business case quoted one number with no range; '
  'and the pilot had no exit, so it never stopped and never scaled.',
  'A forward deployed engineer (FDE), AI solution architect or consultant earns their fee by closing that space. '
  'The job is less "build an agent" than "help this client spend money on the agent that will pay back, prove it, and stop quickly if it will not". '
  '<i>Our reading:</i> the clients who get value from agents are the ones who treat the choice of use case as an investment decision, with the same discipline they would apply to a new branch or a factory line.',
  'A <b>North Star</b>, in this series, is one number the client funds against: "alerts cleared per analyst-day", "invoices matched without a touch", "days from submission to quote". '
  'It is paired with two or three guardrail numbers that must not get worse. Everything else in an engagement (the architecture, the model, the pilot) exists to move that number safely.')
+ LES('What this series adds to the site', 'The ' + L('fde-engagement', 'FDE engagement article') + ' explains the phases of an engagement and the ' + L('capstone-build-one-agent', 'capstone') +
      ' builds one agent end to end. This series does the step before both, again and again: given a whole industry or function, which agent should a client build first, and why?'))

sec('steps', 'The method in ten steps',
LES('Build it: the companion lab', 'Every part of this series has a runnable companion notebook. ' + L('ns-method-lab', 'Part 0b, the lab kit') + ' walks through the sixteen build phases once on a small invoice exception agent you can run in your browser.') + 
FIG('1-method.svg', 'Ten steps from mapping the field to a roadmap', 'Steps 1–4 are breadth: every idea, scored and re-ranked. Steps 5–10 are depth: one use case, taken all the way.')
+ P('Every industry and function article in the series has the same skeleton, so you can compare them and reuse the parts you need:')
+ TBL(['Step', 'Question it answers', 'What the client gets'], [
    ['1. Map the field', 'What could agents do here, across the whole value chain?', 'A long list (often 25–40 ideas), each with the workflow it changes'],
    ['2. Score', 'How good is each idea on eight criteria?', 'A 1–5 score per criterion, with the reasoning written down'],
    ['3. Re-rank', 'Does the winner depend on one set of weights?', 'Rankings under three buyer profiles; the robust ideas stand out'],
    ['4. Pick one', 'Which one first, and why not #2?', 'A shortlist, a pick and a "tempting but no" list'],
    ['5. Baseline', 'How is the work done today, in numbers?', 'Volumes, cycle times, error rates, cost per case'],
    ['6. North Star', 'Which single number do we fund against?', 'One metric plus 2–3 guardrails'],
    ['7. Value and cost', 'What is it worth, with honest ranges?', 'P10/P50/P90, payback, break-even'],
    ['8. Architecture', 'How would it be built, on which stack?', 'A design mapped to the site\'s production blueprints'],
    ['9. Proof plan', 'How do we know it works before scaling?', 'An eval set, release gates and a pilot with a control group'],
    ['10. Roadmap', 'What happens in the next 90 days, and when do we stop?', 'A 30/60/90 plan, decision log and kill criteria']]))

sec('map', 'Step 1: map the field',
P('Start from the value chain, not from the technology. For a bank that means onboarding, financial crime, lending, payments and operations, servicing, risk and finance, and technology. '
  'For a function such as procurement it means sourcing, contracting, purchasing, supplier management and spend analysis. Walk every stage and ask where people spend hours moving information between systems, '
  'reading documents to make a decision, or chasing other people for missing pieces.',
  'Then apply a filter, because many "AI ideas" are not agent ideas. In this series an idea counts as <b>agentic</b> only if it passes at least three of these four tests:')
+ UL('<b>Several steps.</b> The work is a sequence (gather, check, decide, write, hand off), not one answer.',
     '<b>Tools.</b> It has to read from or act on systems: a core platform, a case manager, a document store, a public registry.',
     '<b>Judgement under rules.</b> There is a decision to make against a policy, a regulation or a playbook, with a record of why.',
     '<b>Hand-offs.</b> It ends with something a person or another system acts on: a case file, a draft, a routed ticket, a released payment.')
+ P('A staff policy question-and-answer bot usually fails this filter: one step, no tools beyond search, no decision. It can still be worth building, but it belongs in a different conversation. '
    'You will see it rank highly in the banking article, and we explain there why it is not the pick.',
    'For each idea, write down four things: the workflow it changes and who uses it; why it needs an agent rather than a rule or a chatbot; why it needs an FDE or architect '
    '(messy data, many integrations, regulation, change management); and any public evidence that someone has done it, with a source. '
    'That last column keeps the list honest: an idea with no evidence anywhere is not wrong, but it carries more risk.'))

sec('score', 'Step 2: score every idea on eight criteria',
P('Each idea gets a 1–5 score on eight criteria. Risk-type criteria are scored as <i>ease</i>, so 5 is always good, which keeps the arithmetic simple. Write one sentence of reasoning per score; '
  'a score with no reason cannot be challenged, and an unchallenged score is how bad picks survive.')
+ TBL(['Criterion', '1 looks like', '5 looks like'], [
    ['Value at stake', 'Saves minutes a week for a few people', 'Moves a cost, revenue or risk line the board tracks'],
    ['Frequency and volume', 'A few cases a month', 'Thousands of cases a day'],
    ['Data readiness', 'Data is on paper or in people\'s heads', 'Structured, accessible, with years of labelled history'],
    ['Integration ease', 'Many legacy systems, no APIs, write access needed', 'Read-only APIs to one or two systems'],
    ['Regulatory safety', 'Automated decision in a regulated, high-risk area', 'Internal, advisory, clearly outside regulated decisions'],
    ['Error tolerance', 'One mistake is a fine, a harm or a lawsuit', 'Mistakes are cheap and caught downstream'],
    ['Time to a credible proof', 'Needs a year before anyone can judge it', 'A fair test is possible in 6–8 weeks on historical data'],
    ['Adoption ease', 'Changes jobs, unions, incentives; users resist', 'Removes work users hate; fits their current tool']])
+ P('Two criteria deserve special attention. <b>Time to a credible proof</b> is often the deciding one: a use case with years of labelled outcomes (past dispositions, past approvals, past matches) '
    'can be tested offline before anyone changes a process, which is cheap and convincing. <b>Error tolerance</b> is the one clients most often overrate; '
    'ask "what is the worst single mistake, and who pays for it?" before you score it.'))

sec('rerank', 'Step 3: show the weights, then change them',
P('Weights turn eight scores into one number. They are a choice, not a fact, so in every article they are marked 🔶 and shown in full. '
  'More importantly, every article re-ranks the list under two other buyer profiles: a <b>risk-averse</b> buyer (heavy weight on regulatory safety and error tolerance) '
  'and a <b>speed-to-value</b> buyer (heavy weight on volume, data readiness and time to proof). An idea that stays near the top under all three is robust; '
  'an idea that wins only under one set of weights is a bet on that buyer\'s priorities, and the client should know that.',
  'The script below does both calculations on six made-up ideas from different clients. It is the same code the industry articles use, with their own ideas and scores.')
+ RUN('north_star_canvas.py')
+ P('Read the output in two parts. In the ranking, the invoice exception agent is first or second everywhere and the contract review agent is third everywhere, so both are robust. '
    'The staff policy bot also stays in the top two, because it is cheap, safe and quick, which is exactly why the "agentic" filter in step 1 matters: '
    'a scoring model alone will happily rank an easy chatbot above harder, more valuable work. The autonomous pricing agent has the highest value score of all six but sinks under every profile because its error tolerance and regulatory safety are low.')
+ HYP('the three buyer profiles', 'Balanced, risk-averse and speed-to-value weights, as listed in the script.',
      'They bracket the two most common buyer moods we see described in public case studies: compliance-led and transformation-led programmes.',
      'Use the client\'s own priorities, or run a quick pairwise-comparison exercise with the steering committee to derive weights.',
      'If the client tells you one criterion is a hard constraint (for example, "nothing that touches credit decisions"), turn it into a filter, not a weight.'))

sec('pick', 'Step 4: pick one, and say why #2 lost',
P('The top of the balanced ranking is the default pick, but not automatically. Check three things before committing:')
+ UL('<b>Is it agentic?</b> If the winner fails the step 1 filter, take the highest-ranked idea that passes and explain the choice.',
     '<b>Is it robust?</b> If the winner drops out of the top five under another profile, say so in the recommendation.',
     '<b>Is there a dependency?</b> Some ideas only work after another is built (a periodic KYC refresh agent is easier once onboarding data is clean). Sequence matters more than score.')
+ P('Then write the "tempting but no" list: ideas a client will raise that you are deliberately not recommending first, with one honest reason each. '
    'This list is often the most valuable page in the deck, because it stops the steering committee re-opening the decision every month.'))

sec('baseline', 'Steps 5 and 6: baseline, then one North Star',
P('No baseline, no business case. Before any AI, measure how the work is done today: volume per week, time per case (median and spread, not just the average), error or rework rate, '
  'cost per case and the queue or backlog. Where the client cannot measure, sample: time 50 cases with a stopwatch and two analysts. It is unglamorous and it decides whether the engagement succeeds.',
  'Then choose the North Star. A good one is a <b>rate of useful output</b> (cases cleared per person-day, quotes issued per day, invoices matched without a touch), not an activity count (prompts sent, agent runs). '
  'It must be measurable today with the client\'s existing systems, so the baseline and the pilot use the same ruler.',
  'Pair it with two or three <b>guardrails</b>: quality must not fall (misses, errors, complaints), risk must not rise (policy breaches, audit findings) and cost per case must stay inside a band. '
  'A pilot that moves the North Star while breaking a guardrail has failed, and the plan says so before it starts.')
+ TBL(['Weak North Star', 'Why it fails', 'Stronger version'], [
    ['"Agent adoption rate"', 'Measures use, not value; easy to inflate', 'Cases cleared per analyst-day, at equal quality'],
    ['"Hours saved" (self-reported)', 'Not measured; nobody can audit it', 'Median handling time from the case system, before vs after'],
    ['"Accuracy of the model"', 'A model metric, not a business one', 'Share of cases closed without rework, with misses ≤ today'],
    ['"ROI"', 'An output of the business case, not something to steer by', 'The operational rate that drives the ROI']]))

sec('value', 'Step 7: value and cost as ranges',
P('Build a value tree from the North Star down to money: which drivers move the metric (less data gathering, a faster lane for simple cases, less rework), '
  'and how each driver turns into cash (hours freed times loaded cost, backlog cleared, growth absorbed without hiring, losses avoided). '
  'Give every input a low, likely and high value, then run a simple Monte Carlo so the client sees P10, P50 and P90 instead of one confident number.',
  'Costs are where business cases usually lie by omission. Count all of them:')
+ TBL(['Cost line', 'What it covers', 'Often forgotten?'], [
    ['Build', 'FDE and engineering time, integrations, the eval set, the pilot', 'Rarely'],
    ['Inference', 'Tokens or GPU hours per case, times volume', 'Rarely, but often underestimated for long documents'],
    ['Platform', 'Gateway, observability, vector store, secrets, environments', 'Sometimes'],
    ['Evaluation and validation', 'Golden-set upkeep, independent model validation in regulated firms', 'Often'],
    ['Running team', 'Product owner, ML/LLM ops, QA reviewers, on-call', 'Often'],
    ['Change management', 'Training, process redesign, communications, HR consultations', 'Very often'],
    ['Exit', 'The cost of switching vendor or model later', 'Almost always']])
+ P('Finally compute the <b>break-even</b> for the most uncertain input, usually "share of time saved". If the likely case needs 30% and the client\'s own sampling suggests 40%, '
    'the case is credible. If it needs 70%, it is a hope, not a plan.'))

sec('arch', 'Step 8: architecture, mapped to a blueprint',
P('Do not design from a blank page. The site\'s ' + L('agentic-blueprint-compared', 'Production Agent Blueprints') + ' series describes the same eleven blocks on Google Cloud, AWS, Azure and an open-source stack. '
  'Every deep dive in this series draws its design with those blocks, then names the components the client would use on the stack they already run:')
+ TBL(['Block', 'What to decide for the use case', 'Where it is explained'], [
    ['Entry and identity', 'Who triggers the agent (an event, a person, a schedule) and under whose identity it acts', L('agentic-blueprint-gcp', 'Google Cloud') + ', ' + L('agentic-blueprint-aws', 'AWS') + ', ' + L('agentic-blueprint-azure', 'Azure') + ', ' + L('agentic-blueprint-oss', 'open source')],
    ['Orchestration', 'A fixed workflow, a planner with bounded steps, or several agents', PG('agent-architectures', 'Six agent architectures')],
    ['Models', 'Frontier LLM, small model, or a decision model that returns calibrated probabilities', L('decision-models-explained', 'Decision models explained') + ', ' + PG('model-releases', 'Model Release Map')],
    ['Memory and knowledge', 'Case history, documents, policies; RAG, graph or plain lookups', PG('rag-compare', 'RAG vs agentic RAG vs graph RAG') + ', ' + PG('agent-memory', 'agent memory')],
    ['Tools', 'Which systems, read or write, through which gateway (MCP)', L('agent-protocols-mcp', 'MCP in depth')],
    ['Guardrails', 'What the agent may never do; injection defences; human approval points', L('agent-failures-playbook', 'Agent failures playbook')],
    ['Observability and evals', 'Traces, cost per case, the golden set, release gates', L('eval-agent-gates', 'Eval your own agent')],
    ['Gateway and cost control', 'Routing between models, budgets, caching', PG('llm-gateway', 'LLM gateway')]])
+ P('<i>Our reading:</i> in regulated industries the winning design is usually <b>workflow-first</b>: a fixed investigation or processing plan with bounded room for the model to choose follow-up steps, '
    'rather than an open-ended autonomous agent. It is easier to validate, easier to explain to an auditor and cheaper to run.'))

sec('proof', 'Step 9: a proof plan that convinces a sceptic',
P('A credible proof has three stages, and the client should see all three before the build starts:')
+ UL('<b>Offline evaluation on history.</b> Take past cases with known outcomes (dispositions, approvals, matches), hide the outcomes, run the agent and compare. Fix pass thresholds before you look at results. See ' + L('eval-agent-testset', 'building a test set') + '.',
     '<b>Shadow mode.</b> The agent runs on live cases but nobody acts on its output; people work as today and you compare.',
     '<b>Controlled pilot.</b> One team or queue uses the agent, a comparable one does not, for long enough to cover the usual variation (often 6–8 weeks). Measure the North Star and guardrails on both.')
+ P('Write the release gates as numbers: "the pilot team clears at least 25% more cases per analyst-day than the control team, with misses no higher and QA disagreement under 5%". '
    'If a gate is vague, people will argue about it after the fact, and the loudest voice wins.'))

sec('roadmap', 'Step 10: roadmap, decision log and kill criteria',
P('The roadmap has three horizons. <b>Days 1–30</b>: baseline, data access, eval set, architecture sign-off. <b>Days 31–60</b>: build, offline evaluation, shadow mode. '
  '<b>Days 61–90</b>: controlled pilot, results, go or no-go. Longer programmes repeat the cycle for the next ranked use case.',
  'Keep a <b>decision log</b> from day one: every choice, who made it, the alternatives and what evidence would reverse it. In this series every made-up decision for the fictional client appears in the log with 🔶, '
  'so you can see which parts of the plan rest on judgement.',
  'Agree the <b>kill criteria</b> before the build: the conditions under which the programme stops or shrinks (for example, offline recall below the agreed floor after two improvement rounds, '
  'or inference cost per case above twice the plan). Clients trust a team that has said, in advance, when it will stop.'))

sec('legend', 'How each article marks facts, judgement and made-up choices',
TBL(['Marker', 'Meaning', 'Example'], [
    ['A link to a source', 'A fact from a primary source: a regulation, a company\'s own announcement, a court record', 'A filing deadline in a regulation'],
    ['⚠️', 'Secondary or unverified: a press report, an industry estimate repeated without its original study', '"90–95% of alerts are false positives"'],
    ['"company claim"', 'A figure the company reports about its own product, not independently checked', 'A vendor\'s "2–4× more detected"'],
    ['<i>our reading</i>', 'Our judgement from the evidence', '"Workflow-first designs are easier to validate"'],
    ['🔶', 'A hypothetical decision for the made-up client, with the alternative a real team might choose', 'Weights, budgets, thresholds, vendor choices'],
    ['Scenario (made up)', 'The fictional client, its people and its numbers', 'Every client volume and cost']])
+ P('The fictional clients are mid-sized, global and deliberately ordinary. Each article has a different consultant, so you see different working styles rather than one hero.'))

sec('canvas', 'The North Star canvas (copy it)',
CODE('north-star-canvas.md', '''# North Star canvas: <client> / <use case>
Field mapped:      <industry or function>, <N> ideas, ranked (weights: ...)
Pick and why:      <idea>; beat #2 <idea> because ...
Tempting but no:   <idea>: <reason>; <idea>: <reason>
Baseline:          <volume>/week, <median> min/case (p90 <..>), error/rework <..>%, cost/case $<..>
North Star:        <rate of useful output>
Guardrails:        <quality> no worse; <risk> no higher; cost/case within <band>
Value (3 yrs):     P10 $<..>  P50 $<..>  P90 $<..>; break-even needs <..>% of <driver>
Options weighed:   no AI (<..>) / buy (<..>) / configure (<..>) / build (<..>) -> chosen: <..>
Architecture:      blueprint <stack>; orchestration <..>; models <..>; tools <..> (read/write)
Proof:             offline eval on <N> historical cases; shadow <weeks>; pilot vs control <weeks>
Gates:             <numbers>
Kill criteria:     <numbers>
Decision log:      <link>'''))

sec('next', 'What comes next',
P('Part 1 applies the method to <b>banking</b>: 32 agentic ideas across the value chain, ranked under three buyer profiles, and a deep dive on the winner, an anti-money-laundering alert investigation agent, '
  'with the regulations, the published results of banks that have tried similar systems, a full business case and an architecture mapped to the production blueprints.',
  'After that, one article per industry (insurance, healthcare, pharma, manufacturing, retail, logistics, energy, telecom, public sector) and per enterprise function (finance, legal, procurement, sales, '
  'customer service, IT, HR, marketing). Each ranking chooses its own deep dive.'))

sec('sources', 'Sources',
UL('This method is our synthesis. Related articles on this site: ' + L('fde-engagement', 'Inside an FDE engagement') + ', ' + L('ent-agents-consulting', 'Is there room for AI consulting?') + ', ' + L('agentic-blueprint-compared', 'Production agent blueprints compared') + ', ' + L('eval-agent-gates', 'Eval your own agent: gates') + '.',
   'Script: <code>data/code/ns-method/north_star_canvas.py</code> (made-up example inputs).',
   'Diagram: <code>assets/diagrams/north-star/1-method.svg</code>, generated by <code>scripts/diagrams/diagrams_north_star.py</code>.'))
