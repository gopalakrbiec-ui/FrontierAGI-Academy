HERO = 'The first agent failures that cost real money were not dramatic hacks. A chatbot said something untrue and a company, a law firm or a city had to stand behind it. This opening part goes through five public cases, from fake court citations to a support bot that invented a policy, explains why language models produce confident wrong answers, and sets out what the cases teach about grounding, labelling and who is liable for what an agent says.'
CAV = 'Every case comes from court reports, the organisation’s own statements or reputable press, found by search on 29 Nov 2026; we could not open every court record from our sandbox, so press summaries are marked ⚠️ where we relied on them. Root causes are our reading of the public accounts, not the organisations’ own post-mortems unless stated. The series covers 14 incidents; it is not a complete list.'

sec('why', 'Why this series exists',
pts(('Real cases teach better than made-up ones.', ['Our earlier articles on agent safety (<a href="adlc-security-guardrails.html">guardrails</a>, <a href="computer-use-safety.html">computer use</a>) used invented examples. These four parts use 14 incidents that happened in public, 2023 to 2026.']),
('What we include.', ['Cases where an AI chatbot or agent caused, or clearly could have caused, harm: wrong answers acted on, prompt injection, destructive actions and a supply-chain attack on an agent tool.']),
('What we leave out.', ['Deliberate misuse of AI by criminals, harms from image or voice generation, and stories we could not trace to a first-hand account.'])) + MAP +
fig('1-timeline.svg', 'Fourteen incidents from June 2023 to October 2026 in four colours by type, with the stack layer for each', 'All 14 incidents in this series.'))

sec('avianca', 'Case 1: fake citations in a New York court (2023)',
CASE('avianca') +
pts(('What happened in more detail.', ['A lawyer used ChatGPT to research a personal-injury case against the airline Avianca. The brief cited decisions that did not exist. When the other side and the judge could not find them, the lawyers at first stood by the citations.', 'Judge P. Kevin Castel fined the two lawyers and their firm $5,000 in June 2023 and found they had acted in bad faith by not correcting the record.']),
('The lesson.', ['A language model writes text that looks like what it has seen. A citation is easy to imitate, and the model has no built-in way to know whether it exists. Anything that must be true by reference (citations, policy clauses, prices, account numbers) has to be checked against a source of record.'])))

sec('aircanada', 'Case 2: Air Canada pays for its chatbot’s promise (2024)',
CASE('aircanada') +
pts(('The legal point.', ['Air Canada argued it should not be responsible for what its chatbot said. The tribunal rejected that: information on a company’s website is the company’s responsibility, whether it comes from a static page or a chatbot.', 'The amount was small; the principle is what lawyers and support teams noticed.']),
('The lesson.', ['A support agent that answers outside the written policy creates promises the company may have to keep. Grounding in the current policy text, with the source shown to the customer, reduces this; it does not remove the company’s liability.'])))

sec('mycity', 'Case 3: a city chatbot tells businesses to break the law (2024)',
CASE('mycity') +
pts(('What stands out.', ['The Markup asked the bot about rules that are easy to check, and found wrong answers repeated across many staff members’ attempts.', 'The city kept the bot online, adding disclaimers that its answers may be inaccurate and are not legal advice.']),
('The lesson.', ['A public-sector bot needs a test set of real questions with known right answers before launch, and topics where a wrong answer causes harm (law, benefits, health) need either grounding with citations or a hand-over to people.'])))

sec('cursor', 'Case 4: a support bot invents a login policy (2025)',
CASE('cursorsam') +
pts(('What stands out.', ['Customers were not told they were talking to an AI. The bot’s confident explanation turned a bug into an apparent policy change, and users cancelled before the company corrected it.', 'Cursor said it would label AI-generated support replies.']),
('The lesson.', ['When an agent does not know why something is happening, the right answer is “I don’t know, I’ve passed this to the team”. That behaviour has to be designed and tested; it is not the default.'])))

sec('why-wrong', 'Why models produce confident wrong answers',
tbl(['Cause', 'What it means', 'What helps'], [
['Plausible text, not facts', 'The model predicts likely words; a likely-looking citation or policy can be false', 'Retrieval from a source of record; checks against it'],
['No “I don’t know” by default', 'Training rewards helpful-sounding answers', 'Instructions and tests that reward abstaining; routes to people'],
['Stale or missing context', 'The current policy was not in the prompt', 'Grounding in current documents; dates on sources'],
['Users push', 'Users ask leading questions or insist', 'Scope limits; refusal to commit outside policy'],
['No evaluation before launch', 'Nobody measured accuracy on real questions', 'A domain test set; release gates (see <a href="adlc-test-evaluation.html">testing agents</a>)']]))

sec('liability', 'Who pays when an agent is wrong?',
pts(('The pattern in these cases (our reading).', ['The organisation that deploys the agent is held responsible, not the model vendor: Air Canada paid, the law firm was sanctioned, the city took the criticism, Cursor apologised.']),
('Contracts.', ['Vendors’ terms usually limit their liability; buyers should read what is covered (see our <a href="vertical-agents-support.html">support agents</a> article on outcome contracts).']),
('Rules ahead.', ['Transparency duties under the EU AI Act, applying from August 2026, require telling people they are dealing with an AI system ⚠️ (see <a href="adlc-release-rollout.html">release and rollout</a>).'])))

sec('controls', 'Controls that would have helped',
tbl(['Control', 'Avianca', 'Air Canada', 'MyCity', 'Cursor'], [
['Verify against a source of record', '✓', '✓', '', ''],
['Ground answers in current documents', '', '✓', '✓', '✓'],
['Domain test set before launch', '', '', '✓', ''],
['Label AI replies; route unknowns to people', '', '', '', '✓']]) +
'<p>The mapping is our reading of each case. Part 4 scores all 14 incidents against a full list of controls with a runnable script.</p>')

sec('sources', 'Sources',
pts(A('https://www.americanbar.org/content/aba-cms-dotorg/en/groups/litigation/resources/litigation-news/2023/use-chatgpt-research-bogus-cases-sanctions', 'ABA: ChatGPT research, bogus cases, sanctions (Mata v. Avianca)'), A('https://abajournal.com/web/article/lawyers-who-doubled-down-and-defended-chatgpts-fake-cases-must-pay-5k-judge-says', 'ABA Journal: lawyers must pay $5K'), A('https://www.americanbar.org/groups/business_law/resources/business-law-today/2024-february/bc-tribunal-confirms-companies-remain-liable-information-provided-ai-chatbot/', 'ABA Business Law Today: Moffatt v. Air Canada'), A('https://www.law360.ca/ca/articles/1804075', 'Law360 Canada: tribunal rejects Air Canada’s denial'), A('https://themarkup.org/news/2024/03/29/nycs-ai-chatbot-tells-businesses-to-break-the-law', 'The Markup: NYC’s AI chatbot tells businesses to break the law'), A('https://www.theregister.com/2025/04/18/cursor_ai_support_bot_lies/', 'The Register: Cursor’s support bot hallucinated its usage policy'), 'Incident data: <code>data/agent-incidents.json</code>'))
JS = ''
