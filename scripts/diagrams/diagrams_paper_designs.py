# Generates assets/diagrams/paper-designs/*.svg for "Agent Design, Paper by Paper".
#   python3 scripts/diagrams/diagrams_paper_designs.py
# Architecture drawings are our redraws from each paper's text; numbers in chart 7 are the papers' own results.
import os
_src = open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'diagrams_adlc.py')).read().split('# 1 ' + 'timeline')[0]
exec(_src)
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', 'assets', 'diagrams', 'paper-designs') + '/'
os.makedirs(OUT, exist_ok=True)
def save(n, s): open(OUT + n, 'w').write(s + '</svg>')
def flow(name, title, sub, boxes, arrows, src, W=1200, H=420):
    s = head(W, H, title, sub) + ANIM
    for i, (x, y, w, h, t, lines, c) in enumerate(boxes):
        s += f'<g class="fd" style="animation-delay:{i*.08}s">' + box(x, y, w, h, t, lines, c, fs=13) + '</g>'
    for a in arrows:
        s += arr(*a[:4], a[4] if len(a) > 4 else None)
    s += note(24, H - 14, src, '#64748b', 11.5); save(name, s)

flow('1-macrs.svg', 'MACRS: plan the next move, then reflect', 'Three responder agents propose, a planner chooses; reflection updates the profile and the strategy',
 [(20, 170, 150, 70, 'User', ['says what they want'], '#0f172a'),
  (230, 80, 190, 60, 'Asking agent', ['candidate: a question'], '#2563eb'), (230, 170, 190, 60, 'Recommending agent', ['candidate: an item'], '#15803d'),
  (230, 260, 190, 60, 'Chit-chat agent', ['candidate: a topic'], '#d97706'),
  (480, 160, 190, 80, 'Planner agent', ['picks the best', 'response'], '#7c3aed'),
  (740, 170, 150, 70, 'Response', ['shown to user'], '#0f172a'),
  (920, 80, 260, 80, 'Information-level reflection', ['feedback → user profile'], '#be123c'),
  (920, 250, 260, 80, 'Strategy-level reflection', ['why did it fail? → advice', 'to every agent'], '#be123c')],
 [(170, 205, 228, 110), (170, 205, 228, 200), (170, 205, 228, 290), (420, 110, 478, 185), (420, 200, 478, 200), (420, 290, 478, 215),
  (670, 200, 738, 205), (890, 195, 918, 125), (890, 215, 918, 285), (920, 155, 422, 105), (920, 300, 672, 230)],
 'Redrawn from Fang et al., "A Multi-Agent Conversational Recommender System" (arXiv 2402.01135).')

flow('2-eureka.svg', 'Eureka: an LLM writes the reward, training scores it', 'Environment source code in, reward code out; sample K, train, reflect, repeat N times',
 [(20, 170, 170, 80, 'Environment code', ['+ task description'], '#0f172a'),
  (240, 170, 190, 80, 'Coding LLM', ['writes K = 16', 'reward functions'], '#7c3aed'),
  (490, 170, 200, 80, 'GPU simulation', ['train a policy', 'per reward'], '#0d9488'),
  (750, 170, 170, 80, 'Fitness score', ['task success'], '#15803d'),
  (960, 170, 220, 80, 'Reward reflection', ['how each component', 'behaved, in text'], '#be123c'),
  (490, 310, 200, 60, 'Optional: human feedback', ['in words, no retraining'], '#d97706')],
 [(190, 210, 238, 210), (430, 210, 488, 210), (690, 210, 748, 210), (920, 210, 958, 210), (1070, 170, 335, 168, 'best reward + reflection → next batch'), (590, 310, 335, 252)],
 'Redrawn from Ma et al., "Eureka: Human-Level Reward Design via Coding Large Language Models" (arXiv 2310.12931).')

flow('3-chainbuddy.svg', 'ChainBuddy: from a chat to a starter pipeline', 'Requirements chat, then a planner and task agents build an editable workflow in ChainForge',
 [(20, 170, 160, 80, 'User goal', ['often vague'], '#0f172a'),
  (220, 170, 190, 80, 'Requirements chat', ['asks 3 clarifying', 'questions'], '#2563eb'),
  (450, 170, 170, 80, 'Planner agent', ['tasks = nodes'], '#7c3aed'),
  (660, 80, 190, 60, 'Task agents', ['one per node'], '#0d9488'), (660, 260, 190, 60, 'Connection agents', ['wire the nodes'], '#0d9488'),
  (890, 170, 170, 80, 'Starter pipeline', ['user edits it'], '#15803d')],
 [(180, 210, 218, 210), (410, 210, 448, 210), (620, 200, 658, 110), (620, 220, 658, 290), (850, 110, 888, 195), (850, 290, 888, 225)],
 'Redrawn from Zhang and Arawjo, "ChainBuddy: An AI Agent System for Generating LLM Pipelines" (arXiv 2409.13588, CHI 2025).')

flow('4-webvoyager.svg', 'WebVoyager: see the page, think, act', 'Screenshot with numbered marks + element text, ReAct-style thought, one action, repeat; keep the last 3 screenshots',
 [(20, 170, 150, 80, 'Task', ['in plain words'], '#0f172a'),
  (220, 170, 210, 80, 'Observation', ['screenshot + marks', '+ element text'], '#2563eb'),
  (480, 170, 190, 80, 'Multimodal model', ['thought → action'], '#7c3aed'),
  (720, 170, 200, 80, 'Browser (Selenium)', ['click · type · scroll', 'back · search · answer'], '#0d9488'),
  (970, 170, 200, 80, 'Answer', ['or step limit'], '#15803d'),
  (480, 310, 190, 60, 'Context clipping', ['last 3 screenshots'], '#be123c')],
 [(170, 210, 218, 210), (430, 210, 478, 210), (670, 210, 718, 210), (920, 210, 968, 210), (820, 170, 325, 168, 'new page'), (575, 310, 575, 252)],
 'Redrawn from He et al., "WebVoyager: Building an End-to-End Web Agent with Large Multimodal Models" (arXiv 2401.13919).')

flow('5-mulan.svg', 'MuLan: one object at a time, checked each step', 'An LLM plans the order once; each step generates one object, a vision-language model checks it',
 [(20, 170, 150, 80, 'Prompt', ['several objects'], '#0f172a'),
  (220, 170, 180, 80, 'LLM planner', ['object order'], '#7c3aed'),
  (450, 170, 190, 80, 'Diffusion step', ['add ONE object', 'given the canvas'], '#2563eb'),
  (690, 170, 190, 80, 'VLM checker', ['matches the prompt?'], '#be123c'),
  (930, 170, 220, 80, 'Next object', ['or final image'], '#15803d'),
  (690, 310, 190, 60, 'Human edit', ['optional, any step'], '#d97706')],
 [(170, 210, 218, 210), (400, 210, 448, 210), (640, 210, 688, 210), (880, 210, 928, 210, 'pass'), (785, 170, 545, 168, 'fail: regenerate'), (785, 310, 785, 252)],
 'Redrawn from Li et al., "MuLan: Multimodal-LLM Agent for Progressive and Interactive Multi-Object Diffusion" (arXiv 2402.12741).')

flow('6-openclaw.svg', 'OpenClaw: a personal assistant on your own machine', 'Chat channels into a local gateway; sessions, tools, skills and memory stay on your hardware',
 [(20, 120, 170, 200, 'Channels', ['WhatsApp · Telegram', 'Slack · iMessage', 'Discord · 20+ more'], '#0f172a'),
  (240, 160, 190, 100, 'Gateway', ['local control plane', 'pairing · sessions'], '#2563eb'),
  (480, 160, 190, 100, 'Agent', ['swappable model', 'and harness'], '#7c3aed'),
  (720, 80, 200, 60, 'Tools & skills', ['email · browser · files'], '#0d9488'), (720, 180, 200, 60, 'Memory & state', ['on your device'], '#0d9488'),
  (720, 280, 200, 60, 'Device nodes', ['voice · camera · screen'], '#0d9488'),
  (970, 160, 200, 100, 'Security', ['inbound = untrusted', 'sandbox optional'], '#be123c')],
 [(190, 210, 238, 210), (430, 210, 478, 210), (670, 195, 718, 110), (670, 210, 718, 210), (670, 225, 718, 310), (920, 210, 968, 210)],
 'Drawn from the OpenClaw README (github.com/openclaw/openclaw) and Gruber & Hilgert (arXiv 2604.05589); our simplification.')

hbars('7-results.svg', 'What each paper reports, against its own baseline', 'Headline results as published (different tasks and metrics; not comparable across papers)',
 [('MACRS success rate', 61, '#2563eb', 'vs 39% for single-agent ChatGPT'), ('Eureka: tasks beating human rewards', 83, '#7c3aed', 'of 29 tasks'),
  ('WebVoyager task success', 59.1, '#0d9488', 'vs 40.1% text-only, 30.8% GPT-4 All Tools'), ('MuLan overall, with feedback', 77.55, '#be123c', 'vs 60.00% without (ablation)')],
 100, W=1100, src='Sources: arXiv 2402.01135 Table 1; 2310.12931 abstract; 2401.13919 abstract; 2402.12741 ablation table. ChainBuddy reports a user study, not a single score.')
print('ok')
