HERO = 'Evaluating language models properly means building a pipeline: inputs, prompt variants, several models, and checks on every answer. Most people do not know where to start. ChainBuddy, a research assistant built into the open-source ChainForge tool, chats with you about what you want, then builds a starter pipeline you can edit. Its user study found something every agent designer should know: people did better work with it but did not feel they had.'
CAV = 'Facts come from the ChainBuddy paper (arXiv 2409.13588, CHI 2025), a 12-person usability study. Our toy script mimics the flow with rules instead of agents.'

sec('problem', 'The problem: the blank page', P(
 'ChainForge is a visual tool for comparing prompts and models: you drag nodes for inputs, prompts, model queries and evaluators, and wire them together. Powerful, but a new user faces a blank canvas and a long list of node types. The authors call this the “blank page problem”, and it shows up everywhere agents are meant to help: the hardest part is often turning a vague goal into a first concrete structure.') + MAP)

sec('arch', 'The design: ask first, then build',
 FIG('3-chainbuddy.svg', 'Requirements chat, planner, task agents and connection agents produce a starter pipeline', 'Redrawn from the paper.') +
 P('ChainBuddy is two systems glued together. The front is a <b>requirements-gathering chat</b>: given a goal like “compare prompts for summarising tickets”, it asks a few structured questions (the paper shows three) about models, inputs and what “good” means, before building anything. The back is a <b>multi-agent generator</b> built on LangGraph: a planner turns the clarified goal into tasks that map to ChainForge nodes; task-specific agents fill in each node; connection agents wire the nodes together. The paper notes this split lets smaller models do execution work while a stronger model plans.',
   'The output is deliberately a <i>starter</i>: an editable, runnable pipeline in the same interface the user would have built by hand, not a black box that returns an answer.') +
 YT('why ask questions before building, when the model could just guess?', 'Because a wrong guess wastes the user’s time twice: once waiting, once untangling. Three quick questions are cheaper than a wrong pipeline. Participants named this “intent elicitation” as one of the most useful parts.'))

sec('results', 'What the study found', P(
 'Twelve participants each did two evaluation tasks, one with ChainBuddy and one with plain ChainForge, in balanced orders. With the assistant they reported a less demanding workload and felt more confident, and most were surprised by the quality of what it built.',
 'Then the twist. Participants rated their own success about the same with and without the assistant, while independent experts rated the pipelines built with the assistant significantly higher. The authors connect this to the Dunning–Kruger effect and warn about over-reliance: if users cannot judge how good the generated workflow is, they may trust a bad one as easily as a good one. They also note the limits: a small sample and a single baseline.'))

sec('toy', 'Build it: the flow in miniature',
 P('The script walks through the five steps with rules instead of agents: requirements chat, planner, task agents, connection agents and a validation pass that checks the graph before the user sees it.') +
 RUN('chainbuddy_toy.py') +
 P('Note the last line: the generator also tells the user what running the pipeline will cost (40 model calls). Showing consequences before execution is one way to keep a person in charge of something they did not build themselves.'))

sec('lessons', 'Design lessons',
 LES('Elicit intent before acting', 'A short, structured clarifying step is the cheapest quality improvement in most agent products.') +
 LES('Generate editable artefacts, not answers', 'A starter pipeline in a familiar interface keeps the user in control and makes errors visible.') +
 LES('Plan with a strong model, execute with cheaper ones', 'Specialised task agents can use smaller models; save the expensive one for planning.') +
 LES('Design against over-reliance', 'If users cannot tell good from bad output, add checks, explanations or a review step. Feeling confident is not the same as being right.'))

sec('real', 'Building something like it today', P(
 'The same shape fits any “assistant that builds a thing”: a data-pipeline builder, a dashboard generator, a workflow builder in a no-code tool (compare ' + L('agentic-builders-compared', 'agent builders') + '). A sensible stack: a chat front end that asks a fixed set of questions; one planning call that returns a typed plan (JSON matching the target tool’s schema); per-node generation calls; a validator that checks the graph against the schema; and a preview that shows cost and what will run. Evaluate it the way ChainBuddy was evaluated: with expert ratings of the output, not only user satisfaction.'))

sec('sources', 'Sources', P(A('https://arxiv.org/abs/2409.13588', 'Zhang and Arawjo: ChainBuddy: An AI Agent System for Generating LLM Pipelines (arXiv 2409.13588, CHI 2025)') + '. Script: <code>data/code/design-chainbuddy/chainbuddy_toy.py</code>.'))
sec('fails', 'How it fails, and what to watch', P(
 'The study’s main warning is over-reliance: people liked the pipelines and rated their own success the same either way, while experts found the assisted pipelines clearly better. The reverse can happen too: a plausible but flawed pipeline that the user cannot spot.',
 'Generated workflows can also be valid but wasteful, for example comparing more models than needed and multiplying costs. Showing the number of calls before running, as our toy does, is a simple guard.',
 'And a clarifying chat can feel like friction to expert users. Offer a “skip, I know what I want” path.'))
