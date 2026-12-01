HERO = 'WebVoyager, from Zhejiang University, Tencent AI Lab and Westlake University, was one of the first agents to complete real tasks on live websites end to end by looking at screenshots, the way a person does. Its design choices (numbered marks on the page, a think-then-act loop, keeping only recent screenshots, and a model judge for evaluation) became standard in the computer-use agents that followed.'
CAV = 'Numbers come from the WebVoyager paper (arXiv 2401.13919), measured on live websites in early 2024 with GPT-4V; websites and models have changed since. Our toy script uses a made-up site.'

sec('problem', 'The problem: the web is visual', P(
 'Earlier web agents mostly read the page as text: HTML or an accessibility tree. That works on simple pages and breaks on real ones, where meaning lives in layout, images, pop-ups and icons. Many were also tested on simplified offline copies of sites. WebVoyager set out to work on 15 real websites people use every day, live.') + MAP)

sec('arch', 'The design: screenshot, marks, thought, action',
 FIG('4-webvoyager.svg', 'Task, observation with marked screenshot, multimodal model, browser actions, answer; context clipping keeps 3 screenshots', 'Redrawn from the paper.') +
 P('At each step the agent receives a screenshot of the browser in which interactive elements are outlined and numbered (inspired by Set-of-Mark prompting), plus a short text list of those elements. The multimodal model writes a thought, then one action from a small set: click an element, type into it, scroll, wait, go back, jump to a search engine, or answer. A Selenium-driven browser executes the action and the loop repeats until the agent answers or hits the step limit.',
   'One detail is easy to miss and very practical: <b>context clipping</b>. Old screenshots confuse the model and cost tokens, so WebVoyager keeps only the three most recent screenshots while keeping the full history of thoughts and actions.') +
 YT('why number the elements instead of asking for coordinates?', 'Models are much better at saying “click [7]” than at producing exact pixel positions. The marks turn a hard visual grounding problem into choosing from a short list.'))

sec('results', 'What the paper found', P(
 'The authors built a benchmark of 643 tasks across 15 popular websites (shopping, travel, maps, search, documentation and more). WebVoyager succeeded on 59.1% of tasks, against 40.1% for the same agent reading text only and 30.8% for GPT-4 with its built-in tools. The text-only version did as well or slightly better on text-heavy sites (dictionary, sports scores, some recipe pages), where dense text is hard to read from a screenshot.',
 'Evaluation was itself a design contribution: a GPT-4V judge that looks at the screenshots and answer agreed with human judgement 85.3% of the time. Failures were dominated by getting stuck navigating (44.4%), then visual grounding errors (24.8%), hallucinated answers (21.8%) and misreading the prompt (9.0%).'))

sec('toy', 'Build it: the loop and context clipping',
 P('No browser here: a made-up shop with three pages. The script prints what the agent “sees” (numbered marks) and does at each step, then compares input tokens with and without clipping.') +
 RUN('webvoyager_toy.py') +
 P('On a five-step task the saving is modest; on a thirty-step task, where most of the context would be stale screenshots, clipping is what keeps the agent affordable and focused.'))

sec('lessons', 'Design lessons',
 LES('Give the model choices, not coordinates', 'Numbered marks (or an accessibility tree) beat raw pixel targeting.') +
 LES('Mix modalities when one fails', 'Screenshots win on visual sites, text on dense ones; the paper itself suggests adding extracted text to images.') +
 LES('Clip the context, keep the reasoning', 'Drop old observations, keep the thought and action history.') +
 LES('Plan for getting stuck', 'Nearly half the failures were navigation dead ends: add step budgets, back-off and “search again” moves.') +
 LES('Respect the site', 'The paper prompts the agent not to solve CAPTCHAs and to work around them; production agents need the same rule. See ' + L('computer-use-safety', 'computer-use safety') + '.'))

sec('real', 'From research to today’s computer-use agents', P(
 'The same loop now ships in products: the labs’ computer-use tools and open-source libraries such as browser-use and Stagehand (compared in ' + L('computer-use-open-source', 'open-source computer use') + '). What changed is mostly the models and the plumbing (structured browser tools, sandboxed browsers, better grounding), not the shape of the loop. The evaluation lesson also carried over: model judges are useful, but check them against people, as WebVoyager did.'))

sec('sources', 'Sources', P(A('https://arxiv.org/abs/2401.13919', 'He et al.: WebVoyager: Building an End-to-End Web Agent with Large Multimodal Models (arXiv 2401.13919)') + '. Script: <code>data/code/design-webvoyager/webvoyager_toy.py</code>.'))
sec('fails', 'How it fails, and what to watch', P(
 'The paper’s failure table is a good checklist. Getting stuck (44.4%) usually came from a vague search query, a tiny scrollable area or an unexpected page; budgets, back-off and “start again from a search engine” help. Visual grounding errors (24.8%) mean clicking the wrong element or misreading small text. Hallucinations (21.8%) are answers that look plausible but are not on the page; ask the agent to quote what it saw. Prompt misalignment (9.0%) is misunderstanding the task or stopping early.',
 'Live websites also change, so a benchmark score decays: the same tasks a year later may have different answers or layouts. Re-run evaluations regularly.'))
