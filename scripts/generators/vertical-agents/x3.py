sec('legaltask', 'Worked example: a due-diligence review (made up)',
tbl(['Step', 'Agent', 'Lawyer'], [
['Load 4,000 contracts from the data room', 'Indexes and classifies them', '—'],
['Find change-of-control clauses', 'Extracts and links each clause', 'Spot-checks 50'],
['Flag unusual terms', 'Lists 120 contracts with non-standard clauses', 'Reviews all 120'],
['Draft the memo', 'Writes a first draft with citations to each document', 'Edits and signs off']]) +
pts(('Where the time goes.', ['Reading drops from weeks to days; review stays with lawyers, so firms that bill by the hour must decide how to price faster work (our reading).'])))
sec('hourly', 'The billable-hour problem',
pts('Law firms earn by the hour; an agent that does work faster cuts billable hours.', 'Firms respond with fixed fees for some work, charging for AI-assisted work, or using the time saved for more clients (our reading).', 'This is the same pattern as in consulting; see <a href="tech-jobs-consulting-ai.html">consulting and AI</a>.'))
sec('codetask', 'Worked example: a bug fix with a code agent',
pts('A developer asks the agent to fix a failing test.', 'The agent reads the files, edits code, runs the tests, repeats until they pass, and opens a pull request.', 'A reviewer reads the change and merges it.', 'The same loop is traced step by step in our <a href="agentic-agent-loop.html">agent loop article</a>.'))
sec('risks', 'Risks in both professions',
tbl(['Risk', 'Legal', 'Code'], [
['Made-up facts', 'Fake citations in filings', 'Calls to functions that do not exist'],
['Data leaks', 'Client confidential documents', 'Secrets and private code'],
['Over-trust', 'Juniors stop checking', 'Reviewers approve large AI changes without reading'],
['Mitigation', 'Citation checks, review rules', 'Tests, CI gates, review limits (see <a href="sf-gates-and-measures.html">gates and measures</a>)']]))
sec('faq', 'FAQ',
tbl(['Question', 'Short answer'], [
['Will code agents replace developers?', 'They change the work: more reviewing and specifying; see <a href="tech-jobs-ai-consolidation.html">AI and job consolidation</a>.'],
['Why is Cursor so much bigger?', 'Developers buy for themselves, adoption is bottom-up, and heavy use drives usage revenue (our reading).'],
['Which models do code agents use?', 'Mostly frontier lab models, chosen per task, plus their own models for some steps ⚠️.']]))
