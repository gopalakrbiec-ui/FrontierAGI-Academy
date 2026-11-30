sec('fit', 'Is your problem a good fit? Five questions',
tbl(['Question', 'Good sign', 'Warning sign'], [
['How often does the work happen?', 'Hundreds of times a week', 'A few times a month'],
['Can a right answer be checked?', 'Numbers, rules, records', 'Taste or judgement only'],
['How bad is a mistake?', 'Reversible, small', 'Money, health, legal rights'],
['Are the systems reachable?', 'APIs exist', 'Paper, screenshots, partner portals'],
['Who owns the outcome?', 'A named team', 'Nobody, or everyone']]) +
'<p>The same four tests appear in <a href="ent-agents-map.html">Agents in the Enterprise, Part 1</a>; this is the short version for one workflow.</p>')
sec('faq', 'FAQ',
tbl(['Question', 'Short answer'], [
['Why not start with a demo?', 'A demo shows the easy cases; the spec and tests decide the hard ones first.'],
['Is 40 cases enough?', 'To start, yes: it shows slices and regressions. Grow it from real failures (stage group 5).'],
['Who writes the test cases?', 'The support lead with an engineer; people who handle tickets know the edge cases.'],
['What if the business case is weak?', 'Stop or pick another workflow. Not every process needs an agent.']]))
sec('glossary', 'Glossary',
tbl(['Term', 'Meaning'], [
['Task spec', 'Written job description for the agent: goal, scope, tools, must and must-nots, hand-offs, measures'],
['Slice', 'A group of test cases of one kind, scored separately'],
['Hand-off', 'Passing a ticket to a person, with the reason'],
['Payback', 'Months until savings cover the build cost']]))
