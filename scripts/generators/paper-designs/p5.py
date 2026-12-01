HERO = 'Ask an image model for “a red cube on the left, a blue ball to its right and a green cone on top of the ball” and it will often get colours, positions or counts wrong. MuLan, from HKUST, UCLA, Penn State and Maryland, does what a human painter would: plan the objects, draw one at a time, look at the result after every step and redo it if it is wrong. It needs no extra training.'
CAV = 'Numbers come from the MuLan paper (arXiv 2402.12741); the feedback ablation is a small evaluation. Our toy places boxes on a grid; it shows the mechanism, not image quality.'

sec('problem', 'The problem: many objects, one shot', P(
 'Text-to-image models are good at single subjects and struggle with several: positions, relative sizes, overlaps and which colour belongs to which object (“attribute binding”). Earlier fixes either retrained the model or had a language model draw a full layout up front, which then had to be right first time.') + MAP)

sec('arch', 'The design: progressive generation with a checker',
 FIG('5-mulan.svg', 'LLM planner, one-object diffusion step, VLM checker with regenerate loop, optional human edit', 'Redrawn from the paper.') +
 P('MuLan uses three models, each with an easy job. A language model (GPT-4 in the paper) breaks the prompt into an ordered list of objects, a high-level plan only. Then, for each object, a diffusion model (Stable Diffusion, SDXL or others) adds just that object, conditioned on the canvas so far, with its size and position decided at that step using attention guidance. After each step a vision-language model (LLaVA-1.5 in the paper) checks the new image against the prompt; if it fails, the step is regenerated.',
   'Because the work happens in visible steps, a person can also step in at any point with a text instruction (“make the ball bigger”) and MuLan continues from there.') +
 YT('why decide each object’s position at its own step, not all at the start?', 'Because the right place for the cone depends on where the ball actually ended up. Deciding late, with the real canvas in view, avoids a plan that looked fine on paper and fails in pixels.'))

sec('results', 'What the paper found', P(
 'On a set of hard multi-object prompts gathered from existing benchmarks, judged both by GPT-4V questions and by people, MuLan beat the controllable-generation and text-to-image baselines, with the largest margins on attribute binding and spatial relationships. The feedback ablation shows the checker’s value: overall correctness 77.55% with feedback against 60.00% without; objects 97.96% against 81.63%; attributes 80.61% against 59.18%; spatial relationships 30.61% against 18.37%. That last number is worth noticing: even with feedback, spatial relations stayed hard.'))

sec('toy', 'Build it: one object at a time',
 P('The “generator” places boxes on a 10 × 10 grid and follows the instruction only 65% of the time. The checker tests each placement and allows up to three retries.') +
 RUN('mulan_toy.py') +
 P('Errors compound: three placements that are each right two-thirds of the time make a fully correct image about a third of the time. A checker after every step stops errors from compounding, which is the whole argument for progressive generation.'))

sec('lessons', 'Design lessons',
 LES('Break the task so each model does an easy part', 'Planner, generator and checker each beat one model doing everything.') +
 LES('Check after every step, not only at the end', 'Step-level checks stop errors from compounding and make retries cheap.') +
 LES('Decide details late', 'Plan the order early, decide placement when you can see the actual state.') +
 LES('Make the process interruptible', 'Visible steps let people correct the agent mid-way, which matters more than one perfect shot.'))

sec('real', 'Where the pattern travels', P(
 'Generate, check, fix at each step applies well beyond images: writing a long report section by section with a fact-check after each; building a slide deck slide by slide with a layout check; generating code file by file with tests after each. It is the same idea as the evaluator loop in ' + L('multi-agent-parallel-debate', 'multi-agent patterns') + ', applied per step rather than per answer.'))

sec('sources', 'Sources', P(A('https://arxiv.org/abs/2402.12741', 'Li, Wang, Hsieh, Cheng, Zhou: MuLan: Multimodal-LLM Agent for Progressive and Interactive Multi-Object Diffusion (arXiv 2402.12741)') + '. Script: <code>data/code/design-mulan/mulan_toy.py</code>.'))
sec('fails', 'How it fails, and what to watch', P(
 'Progressive generation is slower than one shot: several diffusion passes plus a checker call per object, plus retries. That is fine for careful work and too slow for instant previews.',
 'The checker is only as good as the vision-language model behind it. The paper also tested different checkers; a weak one passes errors or rejects good images. And the ablation shows spatial relationships stay hard even with feedback (about 31% correct), so “on top of” and “to the left of” are where to expect mistakes.',
 'Finally, the object order matters: drawing the cone before the ball it sits on makes the task harder. The planner has to put supporting objects first.'))
