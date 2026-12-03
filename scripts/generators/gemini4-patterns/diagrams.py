# Animated SVG diagrams for the ten Gemini 4 agent patterns (exec'd by gen.py).
# Each diagram = nodes + edges + a timeline on one looping cycle (SMIL), so the page can
# pause, replay (setCurrentTime(0)) and highlight nodes for the "How it works" steps.
import html as _h
_E = _h.escape
DASH = ' stroke-dasharray="5 4"'
BOLD = ' font-weight="700"'
MC = {'Neon': '#2563eb', 'Hydrogen': '#16a34a', 'Carbon': '#dc2626', 'Code': '#475569', 'Person': '#c2410c', 'In': '#334155'}

class D:
    def __init__(self, w, h, T):
        self.w, self.h, self.T = w, h, T
        self.nodes, self.edges, self.ev, self.extra, self.c = {}, [], [], [], {}
    def node(self, id, x, y, w, h, title, sub='', kind='In', model=''):
        self.nodes[id] = (x, y, w, h, title, sub, kind, model)
    def ctr(self, id, side='c'):
        x, y, w, h = self.nodes[id][:4]
        return {'c': (x + w / 2, y + h / 2), 't': (x + w / 2, y), 'b': (x + w / 2, y + h), 'l': (x, y + h / 2), 'r': (x + w, y + h / 2)}[side]
    def edge(self, pts, label='', dash=False, color='#64748b', lx=None, ly=None):
        self.edges.append((pts, label, dash, color, lx, ly))
    def hl(self, id, t0, t1):
        self.ev.append(('hl', id, t0, t1))
    def tok(self, pts, t0, t1, color='#f59e0b'):
        self.ev.append(('tok', pts, t0, t1, color))
    def txt(self, x, y, s, t0, t1, color='#0f172a', size=13, bold=True):
        self.ev.append(('txt', (x, y, s, color, size, bold), t0, t1))
    def bar(self, x, y, w, h, levels, color='#16a34a'):
        self.ev.append(('bar', (x, y, w, h, color), levels))

    def _win(self, t0, t1, on='1', off='0'):
        T = self.T; a, b = max(0.0, t0 / T), min(1.0, t1 / T); e = 0.012
        kt = sorted(set([0, a, min(a + e, 1), max(b - e, 0), b, 1]))
        vals = []
        for k in kt:
            vals.append(on if (a + e * .5) <= k <= (b - e * .5) or (k == a + e or k == b - e) else off)
        return ';'.join(f'{k:.4f}' for k in kt), ';'.join(vals)

    def svg(self, did):
        W, H, T = self.w, self.h, self.T
        s = [f'<svg class="g4d" id="{did}" viewBox="0 0 {W} {H}" role="img" aria-label="Animated diagram" xmlns="http://www.w3.org/2000/svg" font-family="Inter,Segoe UI,Helvetica,Arial,sans-serif">',
             '<defs><marker id="' + did + 'a" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0,0L10,5L0,10z" fill="#64748b"/></marker></defs>']
        for pts, label, dash, color, lx, ly in self.edges:
            d = 'M' + ' L'.join(f'{x:.0f},{y:.0f}' for x, y in pts)
            s.append(f'<path d="{d}" fill="none" stroke="{color}" stroke-width="1.6"{DASH if dash else ""} marker-end="url(#{did}a)"/>')
            if label:
                X = lx if lx is not None else (pts[0][0] + pts[-1][0]) / 2; Y = ly if ly is not None else (pts[0][1] + pts[-1][1]) / 2 - 5
                s.append(f'<text x="{X:.0f}" y="{Y:.0f}" text-anchor="middle" font-size="11" fill="#475569" font-style="italic" paint-order="stroke" stroke="#fff" stroke-width="3">{_E(label)}</text>')
        for id, (x, y, w, h, title, sub, kind, model) in self.nodes.items():
            c = MC.get(kind, '#334155')
            s.append(f'<g class="g4n" data-n="{id}"><rect x="{x}" y="{y}" width="{w}" height="{h}" rx="10" fill="{c}12" stroke="{c}" stroke-width="1.6"/>')
            ty = y + (h / 2 + 5 if not (sub or model) else 21)
            s.append(f'<text x="{x + w / 2}" y="{ty:.0f}" text-anchor="middle" font-size="13" font-weight="700" fill="#0f172a">{_E(title)}</text>')
            yy = ty
            if model:
                yy += 16; s.append(f'<text x="{x + w / 2}" y="{yy:.0f}" text-anchor="middle" font-size="11" fill="{c}" font-family="ui-monospace,monospace">{_E(model)}</text>')
            for line in ([sub] if isinstance(sub, str) and sub else (sub or [])):
                yy += 15; s.append(f'<text x="{x + w / 2}" y="{yy:.0f}" text-anchor="middle" font-size="11" fill="#475569">{_E(line)}</text>')
            s.append(f'<rect class="g4glow" x="{x - 3}" y="{y - 3}" width="{w + 6}" height="{h + 6}" rx="12" fill="none" stroke="{c}" stroke-width="3.5" opacity="0"/></g>')
        # timeline
        hls = {}
        for e in self.ev:
            if e[0] == 'hl':
                hls.setdefault(e[1], []).append((e[2], e[3]))
        for id, wins in hls.items():
            x, y, w, h = self.nodes[id][:4]; c = MC.get(self.nodes[id][6], '#334155')
            kt, vals = [0.0], ['0']
            for t0, t1 in sorted(wins):
                a, b = t0 / T, t1 / T
                for k, v in ((a, '0'), (min(a + .015, b), '1'), (max(b - .015, a), '1'), (b, '0')):
                    if k > kt[-1] + 1e-6:
                        kt.append(k); vals.append(v)
            if kt[-1] < 1:
                kt.append(1.0); vals.append('0')
            s.append(f'<rect x="{x - 3}" y="{y - 3}" width="{w + 6}" height="{h + 6}" rx="12" fill="{c}22" stroke="{c}" stroke-width="3.5" opacity="0" pointer-events="none">'
                     f'<animate attributeName="opacity" dur="{T}s" repeatCount="indefinite" keyTimes="{";".join(f"{k:.4f}" for k in kt)}" values="{";".join(vals)}"/></rect>')
        for e in self.ev:
            if e[0] == 'tok':
                _, pts, t0, t1, color = e
                d = 'M' + ' L'.join(f'{x:.0f},{y:.0f}' for x, y in pts)
                a, b = t0 / T, t1 / T
                s.append(f'<circle r="7" fill="{color}" stroke="#fff" stroke-width="2" opacity="0">'
                         f'<animateMotion dur="{T}s" repeatCount="indefinite" path="{d}" keyTimes="0;{a:.4f};{b:.4f};1" keyPoints="0;0;1;1" calcMode="linear"/>'
                         f'<animate attributeName="opacity" dur="{T}s" repeatCount="indefinite" keyTimes="0;{a:.4f};{min(a + .005, b):.4f};{b:.4f};{min(b + .005, 1):.4f};1" values="0;0;1;1;0;0"/></circle>')
            elif e[0] == 'txt':
                (x, y, txt, color, size, bold), t0, t1 = e[1], e[2], e[3]
                a, b = t0 / T, t1 / T
                s.append(f'<text x="{x}" y="{y}" text-anchor="middle" font-size="{size}" fill="{color}"{BOLD if bold else ""} opacity="0" paint-order="stroke" stroke="#fff" stroke-width="3">{_E(txt)}'
                         f'<animate attributeName="opacity" dur="{T}s" repeatCount="indefinite" keyTimes="0;{a:.4f};{min(a + .01, b):.4f};{max(b - .01, a):.4f};{b:.4f};1" values="0;0;1;1;0;0"/></text>')
            elif e[0] == 'bar':
                (x, y, w, h, color), levels = e[1], e[2]
                kt = ';'.join(f'{t / T:.4f}' for t, _ in levels); vals = ';'.join(f'{w * v:.1f}' for _, v in levels)
                s.append(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="5" fill="#e2e8f0"/><rect x="{x}" y="{y}" width="0" height="{h}" rx="5" fill="{color}">'
                         f'<animate attributeName="width" dur="{T}s" repeatCount="indefinite" keyTimes="{kt}" values="{vals}"/></rect>')
        s += self.extra
        s.append('</svg>')
        return '\n'.join(s)


def build(n):
    if n == 1:
        d = D(960, 560, 14)
        d.node('user', 380, 10, 200, 48, 'User request', 'chat · API · scheduled job', 'In')
        d.node('agent', 40, 100, 300, 64, 'Agent', '', 'Hydrogen', 'Gemini 4 Hydrogen · HIGH')
        d.node('th', 40, 200, 90, 46, 'Thought', '', 'Hydrogen'); d.node('ac', 145, 200, 90, 46, 'Action', '', 'Hydrogen'); d.node('ob', 250, 200, 90, 46, 'Observation', '', 'Hydrogen')
        d.node('state', 40, 290, 300, 52, 'Session state', 'observations kept between steps', 'Code')
        d.node('plan', 40, 370, 300, 60, 'Planner on demand', '', 'Neon', 'Gemini 4 Neon · HIGH')
        tools = [('mcp', 'MCP servers', 'remote tools'), ('bq', 'BigQuery', 'SQL as a tool'), ('rest', 'REST APIs', 'orders · CRM'), ('files', 'Files · PDF', 'FunctionResponse'), ('search', 'Search', 'grounding')]
        for i, (id, t, sb) in enumerate(tools):
            d.node(id, 640, 90 + i * 72, 280, 56, t, sb, 'Code')
        d.node('resp', 380, 490, 200, 52, 'Response', 'structured output', 'In')
        d.edge([d.ctr('user', 'b'), (480, 80), (190, 80), d.ctr('agent', 't')])
        d.edge([d.ctr('th', 'r'), d.ctr('ac', 'l')]); d.edge([d.ctr('ac', 'r'), d.ctr('ob', 'l')])
        d.edge([(295, 246), (295, 262), (85, 262), (85, 248)], 'loop until the answer is final or at max steps', True, lx=190, ly=276)
        d.edge([d.ctr('ac', 'r'), (600, 223), (600, 118), (638, 118)], 'tool call', False, '#f59e0b', lx=600, ly=180)
        d.edge([d.ctr('plan', 'b'), (190, 470), (480, 470), d.ctr('resp', 't')])
        for c in range(3):
            o = c * 3.2
            d.hl('th', 1 + o, 1.9 + o); d.hl('ac', 1.9 + o, 2.8 + o); d.hl('ob', 2.8 + o, 3.7 + o)
            d.hl(['mcp', 'bq', 'rest'][c], 2.2 + o, 3.2 + o)
            d.tok([d.ctr('ac', 'r'), (600, 223), (600, 118 + 72 * [0, 1, 2][c]), (638, 118 + 72 * [0, 1, 2][c])], 2.0 + o, 2.6 + o)
            d.txt(480, 300, f'step {c + 1} of max 6', 1 + o, 3.9 + o, '#16a34a')
        d.tok([d.ctr('user', 'b'), (480, 80), (190, 80), d.ctr('agent', 't')], 0, 0.9)
        d.hl('agent', 0.6, 10.6); d.hl('state', 3.4, 10.4); d.hl('plan', 10.4, 11.4)
        d.tok([d.ctr('plan', 'b'), (190, 470), (480, 470), d.ctr('resp', 't')], 11.2, 12.2)
        d.hl('resp', 12.2, 13.6)
        steps = [['user', 'agent'], ['th', 'ac', 'ob', 'mcp', 'bq', 'rest', 'files', 'search', 'state'], ['plan', 'resp']]
        return d, steps
    if n == 2:
        d = D(960, 560, 11)
        d.node('raw', 380, 10, 200, 48, 'Raw input', 'files · rows · events')
        st = [('s1', '1. Extract agent', 'LOW', 'pull fields from PDFs and tables'), ('s2', '2. Clean agent', 'LOW', 'normalise, dedupe, validate'),
              ('s3', '3. Enrich agent', 'MEDIUM', 'join with BigQuery lookups'), ('s4', '4. Load agent', 'LOW', 'write rows, return a report')]
        for i, (id, t, lv, note) in enumerate(st):
            d.node(id, 200, 90 + i * 105, 300, 62, t, '', 'Hydrogen', f'Gemini 4 Hydrogen · {lv}')
            d.node(id + 'n', 540, 96 + i * 105, 260, 50, note, 'output → next input', 'Code')
            d.edge([d.ctr(id, 'r'), d.ctr(id + 'n', 'l')], dash=True)
        for i in range(3):
            d.edge([(350, 152 + i * 105), (350, 193 + i * 105)], 'response_schema', lx=430, ly=176 + i * 105)
        d.node('out', 380, 500, 200, 50, 'Loaded data + run report', 'BigQuery table · summary')
        d.edge([d.ctr('raw', 'b'), d.ctr('s1', 't')]); d.edge([d.ctr('s4', 'b'), d.ctr('out', 't')])
        pts = [d.ctr('raw', 'b'), d.ctr('s1', 't'), d.ctr('s1', 'b'), d.ctr('s2', 't'), d.ctr('s2', 'b'), d.ctr('s3', 't'), d.ctr('s3', 'b'), d.ctr('s4', 't'), d.ctr('s4', 'b'), d.ctr('out', 't')]
        d.tok(pts, 0.3, 8.6, '#16a34a')
        for i, id in enumerate(['s1', 's2', 's3', 's4']):
            d.hl(id, 1 + i * 2, 2.8 + i * 2); d.hl(id + 'n', 1.4 + i * 2, 2.8 + i * 2)
            d.txt(870, 125 + i * 105, '✓ schema', 2.4 + i * 2, 10.5, '#16a34a', 12)
        d.hl('out', 8.6, 10.6)
        return d, [['raw', 's1'], ['s1n', 's2n', 's3n', 's4n'], ['s4', 'out']]
    if n == 3:
        d = D(960, 560, 10)
        d.node('in', 380, 10, 200, 48, 'One customer review', 'one document, one ticket')
        d.node('fan', 340, 90, 280, 50, 'Fan-out step', 'deterministic code', 'Code')
        subs = [('se', 'Sentiment'), ('kw', 'Keywords'), ('ca', 'Category'), ('ur', 'Urgency')]
        for i, (id, t) in enumerate(subs):
            d.node(id, 40 + i * 225, 190, 200, 62, t, '', 'Hydrogen', 'Hydrogen · MEDIUM')
            d.edge([d.ctr('fan', 'b'), (480, 165), (140 + i * 225, 165), d.ctr(id, 't')])
            d.edge([d.ctr(id, 'b'), (140 + i * 225, 290), (480, 290), (480, 318)])
        d.txt(480, 278, 'all four run at the same time', 1.6, 4.2, '#16a34a', 12)
        d.node('gat', 290, 320, 380, 62, 'Gather + synthesise', 'resolves conflicting results into one answer', 'Neon', 'Gemini 4 Neon · HIGH')
        d.node('st', 290, 400, 380, 46, 'Session state', 'one key per sub-agent output', 'Code')
        d.node('out', 380, 480, 200, 52, 'One combined analysis', 'JSON with four fields')
        d.edge([d.ctr('in', 'b'), d.ctr('fan', 't')]); d.edge([d.ctr('st', 'b'), d.ctr('out', 't')])
        d.tok([d.ctr('in', 'b'), d.ctr('fan', 't')], 0.2, 0.9); d.hl('fan', 0.9, 1.6)
        for i, (id, _) in enumerate(subs):
            d.tok([d.ctr('fan', 'b'), (480, 165), (140 + i * 225, 165), d.ctr(id, 't')], 1.3, 2.1, ['#16a34a', '#0ea5e9', '#a855f7', '#f97316'][i])
            d.hl(id, 2.1, 4.4)
            d.tok([d.ctr(id, 'b'), (140 + i * 225, 290), (480, 290), (480, 318)], 4.4, 5.3, ['#16a34a', '#0ea5e9', '#a855f7', '#f97316'][i])
        d.hl('gat', 5.3, 7.4); d.hl('st', 3.0, 7.4); d.tok([d.ctr('st', 'b'), d.ctr('out', 't')], 7.4, 8.0); d.hl('out', 8.0, 9.6)
        return d, [['in'], ['fan', 'se', 'kw', 'ca', 'ur', 'st'], ['gat', 'out']]
    if n == 4:
        d = D(960, 560, 13)
        d.node('task', 380, 10, 200, 48, 'Task with a target state', 'e.g. all tests green')
        d.node('a', 120, 110, 300, 62, 'Step A · act', '', 'Hydrogen', 'Gemini 4 Hydrogen · MEDIUM')
        d.node('b', 540, 110, 300, 62, 'Step B · run checks', '', 'Hydrogen', 'Gemini 4 Hydrogen · MEDIUM')
        d.node('ex', 340, 220, 280, 62, 'Exit condition met?', 'goal state · max iterations', 'Code')
        d.node('j', 290, 330, 380, 60, 'Exit judge (optional)', '', 'Neon', 'Gemini 4 Neon · LOW')
        d.node('st', 290, 410, 380, 44, 'Session state', 'attempt count · last result', 'Code')
        d.node('out', 380, 490, 200, 52, 'Final state', 'plus the attempt log')
        d.edge([d.ctr('task', 'b'), (480, 85), (270, 85), d.ctr('a', 't')]); d.edge([d.ctr('a', 'r'), d.ctr('b', 'l')])
        d.edge([d.ctr('b', 'b'), (690, 251), d.ctr('ex', 'r')]); d.edge([d.ctr('ex', 'l'), (270, 251), d.ctr('a', 'b')], 'no → repeat', True, '#dc2626', lx=210, ly=230)
        d.edge([d.ctr('ex', 'b'), d.ctr('j', 't')], 'yes', lx=505, ly=310); d.edge([d.ctr('st', 'b'), d.ctr('out', 't')])
        for c in range(3):
            o = 0.6 + c * 3.4
            d.hl('a', o, o + 1.2); d.hl('b', o + 1.2, o + 2.3); d.hl('ex', o + 2.3, o + 3.1)
            d.tok([d.ctr('a', 'r'), d.ctr('b', 'l')], o + 1.0, o + 1.3); d.tok([d.ctr('b', 'b'), (690, 251), d.ctr('ex', 'r')], o + 2.1, o + 2.4)
            d.txt(480, 200, f'attempt {c + 1}', o, o + 3.2, '#dc2626' if c < 2 else '#16a34a')
            if c < 2:
                d.tok([d.ctr('ex', 'l'), (270, 251), d.ctr('a', 'b')], o + 2.9, o + 3.4, '#dc2626'); d.txt(800, 300, 'no: 3 tests still failing' if c == 0 else 'no: 1 test still failing', o + 2.4, o + 3.3, '#dc2626', 12)
            else:
                d.txt(800, 300, 'yes: all tests green', o + 2.4, 12.6, '#16a34a', 12)
        d.hl('j', 10.2, 11.2); d.hl('st', 0.6, 11.6); d.tok([d.ctr('st', 'b'), d.ctr('out', 't')], 11.4, 11.9); d.hl('out', 11.9, 12.9)
        return d, [['task'], ['a', 'b', 'ex', 'st'], ['j', 'out']]
    if n == 5:
        d = D(960, 560, 13)
        d.node('req', 380, 10, 200, 48, 'Request', 'e.g. write this function')
        d.node('gen', 60, 100, 300, 64, 'Generator', '', 'Hydrogen', 'Gemini 4 Hydrogen · HIGH')
        d.node('cri', 600, 100, 300, 64, 'Critic · security audit', '', 'Carbon', 'Gemini 4 Carbon · HIGH')
        d.node('tr', 60, 200, 300, 50, 'Test runner', 'code execution tool', 'Code')
        d.node('pol', 60, 270, 300, 50, 'Policy docs', 'rules as context', 'Code')
        d.node('crit', 600, 200, 300, 110, 'Criteria the critic checks', ['unit tests pass', 'no injection or secrets', 'spec and format rules', 'facts match the sources'], 'Code')
        d.node('hum', 60, 360, 300, 50, 'Rejected after 2 rounds → human', '', 'Person')
        d.node('ok', 600, 360, 300, 50, 'Approved', '', 'Hydrogen')
        d.node('out', 380, 470, 200, 56, 'Approved output', 'with the critic\'s verdict')
        d.edge([d.ctr('req', 'b'), (480, 80), (210, 80), d.ctr('gen', 't')]); d.edge([(360, 122), (598, 122)], 'draft', lx=480, ly=115)
        d.edge([(598, 145), (362, 145)], 'revise + notes', True, '#dc2626', lx=480, ly=160)
        d.edge([d.ctr('ok', 'b'), (750, 440), (480, 440), d.ctr('out', 't')])
        for r in range(2):
            o = 0.6 + r * 4.6
            d.hl('gen', o, o + 1.4); d.tok([(360, 122), (598, 122)], o + 1.2, o + 1.8)
            d.hl('cri', o + 1.8, o + 3.6); d.hl('crit', o + 2.0, o + 3.6); d.hl('tr', o + 0.6, o + 1.4)
            if r == 0:
                d.txt(480, 190, 'round 1: REVISE (2 fixes)', o + 3.0, o + 4.6, '#dc2626'); d.tok([(598, 145), (362, 145)], o + 3.6, o + 4.4, '#dc2626')
            else:
                d.txt(480, 190, 'round 2: APPROVE', o + 3.0, 12.5, '#16a34a')
        d.hl('ok', 9.0, 10.4); d.tok([d.ctr('ok', 'b'), (750, 440), (480, 440), d.ctr('out', 't')], 10.2, 10.9); d.hl('out', 10.9, 12.4)
        d.txt(210, 430, 'if round 2 had failed: a person decides', 9.0, 12.4, '#c2410c', 11, False)
        return d, [['req'], ['gen', 'tr', 'pol'], ['cri', 'crit', 'ok', 'hum']]
    if n == 6:
        d = D(960, 560, 13)
        d.node('goal', 380, 10, 200, 48, 'Long, hard output', 'plan · report · large code change')
        d.node('state', 330, 100, 300, 56, 'Session state · draft vN', 'the one artefact every pass edits', 'Code')
        d.node('w', 60, 200, 300, 64, 'Writer · long draft', '', 'Carbon', 'Gemini 4 Carbon · MEDIUM')
        d.node('r', 600, 200, 300, 64, 'Reviewer · score + notes', '', 'Neon', 'Gemini 4 Neon · HIGH')
        d.node('ex', 200, 310, 560, 70, 'Exit when either is true', ['score ≥ quality bar   or   pass = max passes', 'each pass changes the draft, never the model or the tools'], 'Code')
        d.node('out', 380, 470, 200, 56, 'Polished draft', 'with the score history')
        d.edge([d.ctr('goal', 'b'), d.ctr('state', 't')]); d.edge([(330, 128), (210, 128), d.ctr('w', 't')], 'read', lx=270, ly=120)
        d.edge([d.ctr('r', 't'), (750, 128), (630, 128)], 'write notes', lx=690, ly=120); d.edge([d.ctr('w', 'r'), d.ctr('r', 'l')], 'draft vN', lx=480, ly=225)
        d.edge([d.ctr('ex', 'b'), d.ctr('out', 't')])
        d.txt(480, 425, 'quality bar', 0, 13, '#64748b', 11, False)
        scores = [0.45, 0.6, 0.72, 0.85]
        d.bar(330, 432, 300, 14, [(0, 0), (2.6, scores[0]), (5.1, scores[1]), (7.6, scores[2]), (10.1, scores[3]), (12.8, scores[3]), (13, 0)], '#2563eb')
        d.extra.append('<line x1="585" y1="428" x2="585" y2="450" stroke="#dc2626" stroke-width="2" stroke-dasharray="3 2"/>')
        for p in range(4):
            o = 0.4 + p * 2.5
            d.hl('w', o, o + 1.1); d.hl('r', o + 1.1, o + 2.2); d.tok([d.ctr('w', 'r'), d.ctr('r', 'l')], o + 0.9, o + 1.3, '#dc2626')
            d.txt(480, 290, f'v{p + 1}: score {[4.5, 6, 7.2, 8.5][p]}/10', o + 1.6, o + 2.5 if p < 3 else 12.8, '#2563eb')
        d.hl('ex', 10.4, 11.6); d.hl('state', 0.3, 10.6); d.hl('out', 11.6, 12.8)
        return d, [['goal'], ['w', 'state'], ['r', 'ex']]
    if n == 7:
        d = D(960, 560, 12)
        d.node('msg', 380, 10, 200, 48, 'Customer message', 'free text, any intent')
        d.node('co', 330, 90, 300, 64, 'Coordinator · router', '', 'Neon', 'Gemini 4 Neon · LOW')
        sp = [('os', 'Order status', 'BigQuery'), ('re', 'Returns', 'returns API'), ('rf', 'Refunds', 'payments API')]
        for i, (id, t, tool) in enumerate(sp):
            x = 40 + i * 310
            d.node(id, x, 230, 260, 60, t, '', 'Hydrogen', 'Hydrogen · MEDIUM'); d.node(id + 't', x + 40, 320, 180, 44, tool, 'tool', 'Code')
            d.edge([d.ctr('co', 'b'), (480, 190), (x + 130, 190), d.ctr(id, 't')]); d.edge([d.ctr(id, 'b'), d.ctr(id + 't', 't')])
        d.node('why', 40, 390, 880, 46, 'Why Neon LOW here: routing is classification; keep HIGH for the specialist that must plan its own steps', '', 'Code')
        d.node('out', 380, 480, 200, 52, 'Answer from one specialist', 'routed, not guessed')
        d.edge([d.ctr('msg', 'b'), d.ctr('co', 't')]); d.edge([(630, 122), (940, 122), (940, 506), (582, 506)], 'result', True, lx=940, ly=470)
        msgs = [('“Where is my order 4411?”', 0), ('“I want to send this back.”', 1), ('“Money not back yet.”', 2)]
        for k, (m, i) in enumerate(msgs):
            o = 0.3 + k * 3.8; x = 40 + i * 310
            d.txt(760, 40, m, o, o + 1.5, '#0f172a', 12, False)
            d.tok([d.ctr('msg', 'b'), d.ctr('co', 't')], o, o + 0.5); d.hl('co', o + 0.5, o + 1.4)
            d.tok([d.ctr('co', 'b'), (480, 190), (x + 130, 190), d.ctr(sp[i][0], 't')], o + 1.3, o + 1.9, '#16a34a')
            d.hl(sp[i][0], o + 1.9, o + 3.4); d.hl(sp[i][0] + 't', o + 2.2, o + 3.0)
        d.hl('out', 11.0, 11.9)
        return d, [['msg'], ['co', 'os', 're', 'rf'], ['ost', 'ret', 'rft', 'out']]
    if n == 8:
        d = D(960, 560, 12)
        d.node('goal', 380, 10, 200, 48, 'Open-ended goal', 'e.g. research report on a market')
        d.node('root', 330, 80, 300, 62, 'Root · decompose goal', '', 'Neon', 'Gemini 4 Neon · XHIGH')
        leads = [('l1', 'Gather lead', 'Neon', 'Neon · HIGH'), ('l2', 'Analyse lead', 'Carbon', 'Carbon · HIGH'), ('l3', 'Write lead', 'Neon', 'Neon · HIGH')]
        for i, (id, t, k, m) in enumerate(leads):
            x = 40 + i * 310
            d.node(id, x, 190, 260, 60, t, '', k, m)
            d.edge([d.ctr('root', 'b'), (480, 170), (x + 130, 170), d.ctr(id, 't')])
            if id != 'l2':
                for j in range(2):
                    wid = f'{id}w{j}'; d.node(wid, x + 10 + j * 130, 300, 115, 48, f'W{i * 2 + j + 1}', '', 'Hydrogen', 'Hydrogen')
                    d.edge([d.ctr(id, 'b'), (x + 130, 280), (x + 67 + j * 130, 280), d.ctr(wid, 't')])
            else:
                d.node('deep', x + 20, 300, 220, 48, 'Deep analysis', 'long decode', 'Code'); d.edge([d.ctr(id, 'b'), d.ctr('deep', 't')])
        d.node('ctx', 40, 380, 880, 60, 'Context per level', ['root: the goal + the plan only · leads: their branch + previous_interaction_id', 'workers: one scoped step + its files · every layer adds calls: cap the depth at 3'], 'Code')
        d.node('out', 380, 480, 200, 56, 'Synthesised report', 'every claim traced to a branch')
        d.edge([d.ctr('goal', 'b'), d.ctr('root', 't')]); d.edge([d.ctr('ctx', 'b'), d.ctr('out', 't')])
        d.hl('root', 0.4, 1.8)
        for i, (id, _, _, _) in enumerate(leads):
            x = 40 + i * 310
            d.tok([d.ctr('root', 'b'), (480, 170), (x + 130, 170), d.ctr(id, 't')], 1.6, 2.4, '#2563eb'); d.hl(id, 2.4, 3.6)
        for wid in ['l1w0', 'l1w1', 'l3w0', 'l3w1', 'deep']:
            d.hl(wid, 3.6, 6.0)
        d.txt(480, 368, 'results flow back up: workers → leads → root', 6.0, 9.2, '#16a34a', 12)
        for id in ['l1', 'l2', 'l3']:
            d.hl(id, 6.2, 7.6)
        d.hl('root', 7.6, 9.4); d.hl('out', 9.6, 11.4)
        return d, [['goal'], ['root', 'l1', 'l2', 'l3', 'l1w0', 'l1w1', 'l3w0', 'l3w1', 'deep'], ['ctx', 'out']]
    if n == 9:
        d = D(960, 560, 14)
        d.node('pb', 380, 10, 200, 48, 'Ambiguous problem', 'e.g. design a new product')
        d.node('di', 330, 80, 300, 62, 'Dispatcher', '', 'Neon', 'Gemini 4 Neon · LOW')
        d.node('mk', 60, 200, 260, 62, 'Market research', '', 'Hydrogen', 'Hydrogen · HIGH')
        d.node('en', 640, 200, 260, 62, 'Engineering', '', 'Carbon', 'Carbon · HIGH')
        d.node('fi', 350, 300, 260, 62, 'Finance model', '', 'Hydrogen', 'Hydrogen · HIGH')
        d.node('exit', 60, 390, 840, 50, 'Exit condition, set before launch: consensus · max rounds · time limit', '', 'Person')
        d.node('out', 380, 480, 200, 56, 'Agreed spec', 'trade-offs written down')
        d.edge([d.ctr('pb', 'b'), d.ctr('di', 't')]); d.edge([(330, 125), (190, 125), d.ctr('mk', 't')], 'picks who starts', lx=230, ly=118)
        d.edge([d.ctr('mk', 'r'), d.ctr('en', 'l')], 'hand off', lx=480, ly=225); d.edge([(320, 245), (400, 298)]); d.edge([(640, 245), (560, 298)])
        d.edge([d.ctr('exit', 'b'), d.ctr('out', 't')])
        d.bar(330, 452, 300, 12, [(0, 0), (3, .3), (6, .55), (9, .75), (11, .92), (13.6, .92), (14, 0)], '#16a34a')
        d.txt(480, 474, 'convergence', 0, 14, '#64748b', 11, False)
        hop = [('mk', 'en'), ('en', 'fi'), ('fi', 'mk'), ('mk', 'fi'), ('fi', 'en'), ('en', 'mk')]
        d.hl('di', 0.3, 1.4); d.tok([(330, 125), (190, 125), d.ctr('mk', 't')], 1.2, 1.8, '#2563eb')
        for k, (a, b) in enumerate(hop):
            o = 1.8 + k * 1.5
            d.hl(a, o, o + 1.0); d.tok([d.ctr(a), d.ctr(b)], o + 0.8, o + 1.4, '#f59e0b')
            d.txt(480, 180, f'round {k // 2 + 1}: {["proposals", "critiques", "revisions"][k // 2]}', o, o + 1.5, '#0f172a', 12)
        d.hl('exit', 10.8, 12.0); d.hl('out', 12.0, 13.6)
        return d, [['pb', 'di'], ['mk', 'en', 'fi'], ['exit', 'out']]
    if n == 10:
        d = D(960, 560, 14)
        d.node('job', 380, 10, 200, 48, 'Sensitive job', 'e.g. anonymise a patient dataset')
        d.node('red', 60, 90, 340, 62, 'Redaction agent', '', 'Hydrogen', 'Gemini 4 Hydrogen · MEDIUM')
        d.node('brief', 60, 180, 340, 62, 'Reviewer brief', '', 'Neon', 'Gemini 4 Neon · HIGH')
        d.node('chk', 60, 270, 600, 62, 'Checkpoint: compliance officer', 'approve · edit · reject in an external review UI', 'Person')
        d.node('rel', 60, 370, 340, 62, 'Release step', '', 'Hydrogen', 'Gemini 4 Hydrogen · LOW')
        d.node('out', 380, 480, 200, 56, 'Released dataset', 'with the approval record')
        d.node('n1', 440, 96, 260, 50, 'finds and masks PHI fields', '', 'Code'); d.node('n2', 440, 186, 260, 50, 'writes what changed + risks', '', 'Code')
        d.edge([d.ctr('job', 'b'), (480, 74), (230, 74), d.ctr('red', 't')]); d.edge([d.ctr('red', 'b'), d.ctr('brief', 't')]); d.edge([d.ctr('brief', 'b'), (230, 268)])
        d.edge([(230, 332), d.ctr('rel', 't')], 'approve', lx=270, ly=354); d.edge([(660, 300), (860, 300), (860, 76), (380, 76), (380, 88)], 'reject → redo with notes', True, '#dc2626', lx=860, ly=200)
        d.edge([d.ctr('rel', 'r'), (480, 401), d.ctr('out', 't')])
        d.extra.append('<text x="40" y="462" text-anchor="start" font-size="11" fill="#475569">resume the stored interaction with previous_interaction_id · nothing leaves before the human says yes</text>')
        d.hl('red', 0.4, 1.8); d.hl('n1', 0.6, 1.8); d.hl('brief', 1.8, 3.0); d.hl('n2', 2.0, 3.0)
        d.hl('chk', 3.0, 6.6); d.txt(360, 258, '⏸ paused: waiting for a person', 3.0, 6.6, '#c2410c', 12)
        d.txt(760, 290, 'reject (round 1)', 5.6, 6.8, '#dc2626', 12); d.tok([(660, 300), (860, 300), (860, 76), (380, 76), (380, 88)], 6.2, 7.2, '#dc2626')
        d.hl('red', 7.2, 8.2); d.hl('brief', 8.2, 9.0); d.hl('chk', 9.0, 10.8); d.txt(360, 258, '✓ approved', 10.0, 11.0, '#16a34a', 12)
        d.tok([(230, 332), d.ctr('rel', 't')], 10.6, 11.2, '#16a34a'); d.hl('rel', 11.2, 12.0); d.hl('out', 12.2, 13.6)
        return d, [['job'], ['red', 'n1', 'brief', 'n2', 'chk'], ['rel', 'out']]
