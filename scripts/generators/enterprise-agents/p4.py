HERO = 'Are agents replacing employees? Some companies say yes, loudly; some said yes and then rehired; most are quietly not backfilling roles. This part goes through what companies have actually said, what the better evidence shows, which roles shrink and which grow, and runs a simple model of a support team as agents take more of the work.'
CAV = 'Company statements are reported claims, not audited figures; several were later qualified. The headcount model uses example inputs. Broader labour-market evidence is covered in <a href="ai-economy-jobs-evidence.html">AI and jobs: the evidence</a>; we link to it rather than repeat it.'

sec('said', 'What companies have said',
fig('7-claims.svg', 'Timeline of company statements from Klarna 2024 to Indian IT 2026', 'Company statements as reported.') +
tbl(['Company', 'What was said', 'What happened next'], [
['Klarna', 'Feb 2024: AI assistant doing the work of 700 full-time agents, two-thirds of chats in the first month', 'May 2025: CEO said cost had been “too predominant”, and Klarna started hiring people again so customers can reach a human'],
['IBM', 'May 2025: AI agents took over work of a few hundred HR staff; AskHR handles most routine HR tasks', 'CEO says total employment went up as people moved to other roles'],
['IBM (2023)', 'Paused hiring for back-office roles; about 7,800 roles could be replaced over five years', 'A projection, not a count of cuts'],
['Salesforce', 'Aug 2025: support cut from about 9,000 to about 5,000; AI handles about half of conversations', 'Company says support cases fell and roles are not being backfilled'],
['Indian IT (TCS, HCLTech, Infosys, Wipro)', '2026: AI deals most of new wins', 'Headcount flat or down; “AI deflation” in pricing']]) + MAP)

sec('patterns', 'Three patterns behind the headlines',
tbl(['Pattern', 'What it looks like', 'Example'], [
['Replace', 'Roles cut as agents take the work', 'Salesforce support (claimed)'],
['Not backfill', 'Hiring frozen; attrition shrinks the team', 'IBM back office, many firms quietly (our reading)'],
['Reshape', 'Same people, different work; new roles', 'IBM’s redeployment claim'],
['Reverse', 'Cut too far, quality fell, rehire', 'Klarna']]) +
'<p>Our reading: “not backfilling” is the most common and least visible pattern, which is why surveys of layoffs under-count the effect and headlines over-count it.</p>')

sec('model', 'A support team over four years',
RUN('ent-agents-jobs', 'headcount_model.py') +
fig('6-headcount.svg', 'Bars falling from 200 to 103 people over four years, with a small purple layer of new roles', 'From the script output (example inputs).') +
pts(('Reading the output.', ['Ticket volume grows 75% over four years, but as agents handle 75% of tickets the team falls from 200 to about 103 people.', 'New roles (agent operations, evaluation, escalation leads) grow to about 16, not enough to replace the lost ticket-handling jobs.', 'Without demand growth the fall would be steeper; with faster growth, slower. The choice between layoffs and redeployment is the company’s, not the technology’s.'])))

sec('roles', 'Which roles shrink and which grow',
tbl(['Shrinking (our reading)', 'Growing (our reading)'], [
['Tier-1 support agents', 'Agent operations and escalation specialists'],
['Data entry, invoice clerks', 'Exception handlers with domain knowledge'],
['Junior research and drafting', 'Reviewers and quality leads'],
['Scripted outbound sales', 'Forward deployed engineers (see <a href="fde-role-2026.html">the FDE role</a>)'],
['Routine HR administration', 'Evaluation and AI governance roles'],
['Offshore per-person delivery', 'People who design and own workflows']]) +
'<p>The role-history view is in <a href="tech-jobs-ai-consolidation.html">AI and job consolidation</a> and the <a href="../pages/tech-jobs-history.html">job map</a>.</p>')

sec('evidence', 'What the better evidence says',
pts('Studies of real deployments mostly find productivity gains concentrated in less experienced workers, rather than whole jobs disappearing at once (see <a href="ai-economy-productivity.html">productivity evidence</a>).', 'Labour-market studies in 2025–26 find weaker hiring for young workers in AI-exposed jobs, not mass layoffs (see <a href="ai-economy-jobs-evidence.html">jobs evidence</a>).', 'The MIT NANDA “95% of pilots” claim and Gartner’s cancellation forecast suggest many projects never reach the scale that would change headcount (Part 1).'))

sec('klarna', 'The Klarna lesson',
pts('Klarna moved fast and publicly: an AI-first support claim, a hiring freeze, then a partial reversal.', 'The CEO’s own explanation: cost was given too much weight and service quality suffered; customers should always be able to reach a person.', 'Our reading: design for a human route from day one, measure satisfaction and repeat contacts, not only cost per ticket.'))

sec('employer', 'If you run a team',
pts('Map the work by step, not by job title (Part 2).', 'Decide in advance: redeploy, not backfill, or cut, and say so honestly to the team.', 'Train people for the growing roles before you need them.', 'Keep a human route for customers and a person accountable for decisions.', 'Track quality and complaints, not just cost.'))

sec('worker', 'If you do one of these jobs',
pts('Learn the workflow end to end and the exceptions agents cannot handle.', 'Learn to check and correct agent output; reviewers are in demand.', 'Move towards roles that own outcomes: escalation lead, workflow owner, agent operations.', 'See <a href="fde-becoming-one.html">becoming an FDE</a> for one well-paid path.'))

sec('sources', 'Sources',
pts(A('https://www.entrepreneur.com/business-news/klarna-ceo-reverses-course-by-hiring-more-humans-not-ai/491396', 'Entrepreneur: Klarna hiring humans again'), A('https://techradar.com/pro/europes-largest-fintech-firm-froze-recruitment-because-its-ai-assistant-is-so-good-klarnas-ai-bot-does-the-work-of-700-people-and-no-its-not-connected-to-the-layoff-of-700-employees-in-2022', 'TechRadar: Klarna’s 700-agent claim'), A('https://www.shrm.org/topics-tools/flagships/ai-hi/ibm-embraces-ai--reduces-hr-roles', 'SHRM: IBM reduces HR roles'), A('https://fortune.com/2023/06/26/ibm-ai-automation-hr-workforce-talent-strategy-articifial-intelligence/', 'Fortune: IBM back-office hiring pause (2023)'), A('https://fortune.com/2025/09/02/salesforce-ceo-billionaire-marc-benioff-ai-agents-jobs-layoffs-customer-service-sales/', 'Fortune: Salesforce support cuts'), A('https://www.theregister.com/2026/04/28/tcs_infosys_wipro_hcl_fy26/', 'The Register: Indian IT FY26'), 'Script: <code>data/code/ent-agents-jobs/headcount_model.py</code>'))
JS = ''
