# Rebuilds the three standalone eval scripts from core.py + their mains.
import os
R = '/home/user/Claude_Project_3_LLM/'; G = R + 'scripts/generators/eval-agent/'
core = open(G + 'core.py').read()
for d, f, m, doc in [('eval-agent-testset', 'make_testset.py', 'm_testset.py', 'Builds and summarises the 40-case test set for the simulated refund agent.'),
                     ('eval-agent-graders', 'graders.py', 'm_graders.py', 'Runs the three graders on agent v1 and checks the mock judge against human labels.'),
                     ('eval-agent-gates', 'run_evals.py', 'm_run.py', 'Runs v1, v2 and v3 five times per case, compares them and applies a release gate.')]:
    os.makedirs(R + f'data/code/{d}', exist_ok=True)
    open(R + f'data/code/{d}/{f}', 'w').write(f'# {doc}\n# Part of the "Eval Your Own Agent" series. Standard library only.\n' + core + '\n' + open(G + m).read())
print('ok')
