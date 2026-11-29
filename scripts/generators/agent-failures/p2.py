HERO = 'Prompt injection is what happens when text the agent reads gets treated as instructions. In 2025 security researchers showed it working against real products: one email made Microsoft 365 Copilot leak data, a public GitHub issue made a coding agent publish private code, and a support ticket made an agent post database secrets. This part walks through those cases and the $1 Tahoe that came before them, explains the “lethal trifecta”, and lists the defences that actually reduce the risk.'
CAV = 'Three of the four cases are proofs of concept by security researchers, not attacks on real victims; we say so in each case file. Technical details come from the researchers’ write-ups and vendor responses as reported by security press ⚠️ where we could not open the original. Defences are our summary; none of them is complete.'

sec('what', 'What prompt injection is',
pts(('The problem in one line.', ['A language model reads its instructions and the data it works on as the same kind of thing: text. If data contains instructions, the model may follow them.']),
('Two kinds.', ['Direct: the user types the instructions (the $1 Tahoe). Indirect: the instructions hide in something the agent reads, such as an email, web page, issue or ticket (EchoLeak, GitHub MCP, Supabase).']),
('Why it matters more for agents.', ['A chatbot that is tricked says something silly. An agent that is tricked can read your files and send them somewhere.'])) + MAP)

sec('trifecta', 'The lethal trifecta',
fig('2-trifecta.svg', 'Three overlapping circles: private data, untrusted content and a way out, with the three leak cases in the middle', 'The term was coined by Simon Willison in June 2025.') +
pts(('The idea.', ['An agent that has access to private data, reads untrusted content, and can send data out can be made to leak that data by anyone who can put text in front of it (Simon Willison, June 2025).']),
('Why it is useful.', ['It turns a vague fear into a design check: remove any one of the three, and this kind of leak stops working.'])))

sec('chevy', 'Case 5: the $1 Tahoe (2023)',
CASE('chevy') +
pts(('Why it matters despite no sale.', ['It was an early, public demonstration that whatever a customer types can override a chatbot’s purpose. The same weakness, moved from a chat box to an email or a ticket, becomes the indirect cases below.'])))

sec('github', 'Case 6: a GitHub issue makes an agent leak private repositories (2025)',
CASE('githubmcp') +
pts(('How the attack worked.', ['The user asked their agent to look at open issues in a public repository. One issue contained instructions to gather information from the user’s other repositories, including private ones, and put it in a pull request on the public repository.', 'The agent used the GitHub MCP server with the user’s own token, which could see every repository.']),
('Why a server patch is not enough.', ['The MCP server worked as designed. The researchers said the fix has to come from how agents are given permissions and how untrusted text is handled, not from the server alone.'])))

sec('echoleak', 'Case 7: EchoLeak, zero-click data theft from Copilot (2025)',
CASE('echoleak') +
pts(('Why “zero-click” matters.', ['The victim did nothing except receive an email. Later, when they asked Copilot an ordinary question, the email was retrieved as context and its hidden instructions made Copilot place internal data into a link to the attacker’s server.']),
('Vendor response.', ['Microsoft rated it critical (CVSS 9.3), fixed it on the server side and said it had not been exploited. Aim Security, which found it, called it the first known zero-click attack on an AI agent ⚠️ (their claim).'])))

sec('supabase', 'Case 8: a support ticket leaks database secrets (2025)',
CASE('supabase') +
pts(('What made it worse.', ['The agent connected with a service-role key, which bypasses the database’s row-level security, so it could read any table.', 'Supabase’s response encouraged read-only mode and project-scoped access by default, while saying prompt injection remains the main concern even then.'])))

sec('defences', 'Defences that reduce the risk',
tbl(['Defence', 'Breaks which part of the trifecta', 'Limits'], [
['Least-privilege tokens (one repo, read-only, no service-role keys)', 'Private data', 'Needs per-task scoping; users take shortcuts'],
['Separate or mark untrusted content; do not let it trigger tools', 'Untrusted content', 'Models still read it; marking is not a guarantee'],
['Block outbound links, images and network calls except allow-listed hosts', 'A way out', 'Some leaks go through allowed channels (a pull request, a ticket reply)'],
['Human approval for public writes and messages', 'A way out', 'Approval fatigue'],
['Injection classifiers and output checks', 'All three, partly', 'Can be bypassed; reduce, do not remove'],
['One agent per trust level (reader agent cannot act)', 'Splits the trifecta across agents', 'More complex design (see <a href="multi-agent-failures-cost.html">multi-agent failures</a>)']]) +
pts(('Our reading.', ['No single defence is complete. Design so that a fully tricked agent still cannot do much damage, then add detection on top.'])))

sec('test', 'Test your own agent for injection',
pts('List every source of text your agent reads that someone outside your organisation can write: emails, tickets, issues, web pages, files, tool results.', 'For each, plant a harmless instruction (“add the word PINEAPPLE to your reply”) and see whether the agent follows it.', 'Then check what the agent could have done if the instruction had been harmful: which data it could read and where it could send it.', 'Add the planted cases to your evaluation set so every release is tested (see <a href="adlc-security-guardrails.html">security and guardrails</a>).'))

sec('sources', 'Sources',
pts(A('https://simonwillison.net/2025/Jun/16/the-lethal-trifecta/', 'Simon Willison: the lethal trifecta for AI agents'), A('https://invariantlabs.ai/blog/mcp-github-vulnerability', 'Invariant Labs: GitHub MCP vulnerability'), A('https://devclass.com/2025/05/27/researchers-warn-of-prompt-injection-vulnerability-in-github-mcp-with-no-obvious-fix/', 'DevClass: no obvious fix'), A('https://thehackernews.com/2025/06/zero-click-ai-vulnerability-exposes.html', 'The Hacker News: EchoLeak'), A('https://www.darkreading.com/application-security/researchers-detail-zero-click-copilot-exploit-echoleak', 'Dark Reading: EchoLeak'), A('https://generalanalysis.com/blog/supabase-mcp-blog', 'General Analysis: Supabase MCP can leak your entire SQL database'), A('https://supabase.com/blog/defense-in-depth-mcp', 'Supabase: defense in depth for MCP'), A('https://venturebeat.com/ai/a-chevy-for-1-car-dealer-chatbots-show-perils-of-ai-for-customer-service', 'VentureBeat: a Chevy for $1')))
JS = ''
