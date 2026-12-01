HERO = 'Reinforcement learning can teach a robot hand to spin a pen, but only if someone writes a good reward function, and writing one is slow, expert work. Eureka, from NVIDIA, Penn, Caltech and UT Austin, hands that job to a coding model: it reads the simulator’s source code, writes many candidate rewards, trains a policy on each, and improves the best one using a written summary of what happened. Its rewards beat expert-written ones on most tasks it was tried on.'
CAV = 'Numbers come from the Eureka paper (arXiv 2310.12931, ICLR 2024). Our toy script is a tiny simulation of the loop, not a reproduction.'

sec('problem', 'The problem: rewards are the bottleneck', P(
 'In reinforcement learning, the reward function tells the learner what “good” looks like, step by step. For a hand re-orienting a cube, that might mean distance to the target pose, a bonus for being close, a penalty for dropping the cube and for wasted motion. Getting the weights and shapes right takes experts many rounds of trial and error, and a slightly wrong reward teaches strange behaviour.',
 'Language models were already good at high-level planning for robots. The open question was whether they could help with low-level skills, where the reward is the hard part.') + MAP)

sec('arch', 'The design: write, train, reflect, repeat',
 FIG('2-eureka.svg', 'Environment code into a coding model that writes 16 rewards, GPU simulation trains each, fitness and reflection feed the next batch', 'Redrawn from the paper.') +
 P('Eureka rests on three choices. <b>Environment as context:</b> the coding model is given the environment’s source code (observations and variables), not a hand-written description, so it can write reward code that actually runs. <b>Evolutionary search:</b> it writes a batch of candidate rewards (16 per round in the paper), trains a policy on each in a GPU-accelerated simulator (Isaac Gym), keeps the best and asks for improved versions; five rounds per run, five runs per task. <b>Reward reflection:</b> because each reward exposes its components, Eureka can report in text how each one behaved during training, and the model uses that to decide what to change.',
   'There is a fourth, quieter idea: a <b>fitness function</b> separate from the reward. The reward is what the policy is trained on; fitness is the task’s true success measure, used only to choose between rewards. Keeping them separate is what stops the loop from simply rewarding itself.') +
 YT('why not let the model judge its own rewards by reading them?', 'Because reading a reward tells you little about how a policy trained on it will behave. Eureka judges each reward by training on it and measuring the real task outcome. That is expensive, which is why fast GPU simulation matters to the design.'))

sec('results', 'What the paper found', P(
 'Across 29 tasks on 10 robot types (9 Isaac Gym environments and all 20 tasks of a two-handed dexterity benchmark), Eureka’s rewards beat the expert-written rewards on 83% of tasks, with an average normalised improvement of 52%, using GPT-4. Eureka’s rewards were often only weakly correlated with the human ones, meaning it was finding different solutions rather than rediscovering the expert’s.',
 'Two extensions matter for designers. Eureka can start from a human-written reward and improve it. And people can steer it with feedback in words (“the robot is too jerky”) instead of numbers, with no model retraining; the paper calls this a gradient-free, in-context form of learning from human feedback. Using a curriculum, a simulated Shadow Hand learned to spin a pen, which the authors describe as a first.'))

sec('toy', 'Build it: a toy Eureka loop',
 P('The script swaps the coding model for random proposals and the robot for a one-dimensional “reach the target fast and cheaply” task. It keeps the parts that matter: batches of 16, five iterations, a fitness score separate from the reward, and a reflection that reports how each component behaved.') +
 RUN('eureka_toy.py') +
 P('The hand-written reward is cautious (it penalises energy heavily), so the policy takes ten ticks. The search finds weightings that reach the target faster while still keeping energy down, and the reflection shows why: the speed component moves while the energy component stays modest.'))

sec('lessons', 'Design lessons',
 LES('Judge by outcome, not by inspection', 'When a model generates something whose quality only shows in use (rewards, prompts, configs), run it and score the result.') +
 LES('Keep the measure separate from the thing being optimised', 'A fitness function the generator cannot edit is what keeps a self-improving loop honest. The same idea underpins release gates in ' + L('eval-agent-gates', 'Eval Your Own Agent') + '.') +
 LES('Give the generator the real context', 'Source code beat descriptions. For agents that write configuration or code, show them the actual schema or file.') +
 LES('Feedback in words is a feature', 'Letting people steer with plain language, without retraining, is a cheap and safe way to add human judgement.'))

sec('fit', 'Where this pattern fits', P(
 'Any “generate, evaluate, select, reflect” problem with an automatic measure: tuning prompts against an eval set, writing test cases that must catch known bugs, searching configurations for a data pipeline, or generating heuristics (the same family as DeepMind’s FunSearch). It is a bounded form of self-improvement: the loop improves an artefact, while the measure and the stopping rule stay fixed by people; see ' + L('maestro-l4-moat', 'the Maestro’s L4 gate') + ' for the same idea at company scale.'))

sec('sources', 'Sources', P(A('https://arxiv.org/abs/2310.12931', 'Ma et al.: Eureka: Human-Level Reward Design via Coding Large Language Models (arXiv 2310.12931, ICLR 2024)') + '. Script: <code>data/code/design-eureka/eureka_toy.py</code>.'))
sec('fails', 'How it fails, and what to watch', P(
 'Eureka spends compute to save expert time: every candidate reward means training a policy. In the paper that is 16 candidates × 5 iterations × 5 runs per task, made affordable by GPU-parallel simulation. Without a fast simulator the loop becomes slow and expensive.',
 'The fitness function is the safety rail and the weak point. If the measure of success is wrong, Eureka will optimise towards it very efficiently. The paper’s human-feedback mode exists partly because some goals (“move naturally”, “be safe”) are hard to write as a number.',
 'Finally, rewards that work in simulation still need testing on real hardware. The paper is simulation-only for its main results.'))
sec('real', 'Building something like it today', P(
 'The loop is easy to build: a coding model that returns a reward function as code, a sandbox that runs it, a trainer, a scorer and a text summary of each run fed back into the next prompt. Run generated code in an isolated sandbox (see ' + L('agent-sandboxes', 'sandboxes') + '), cap the number of iterations, and keep the fitness function and stopping rule out of the generator’s reach. The same structure works for prompt optimisation against an eval set, which needs no robot at all.'))
