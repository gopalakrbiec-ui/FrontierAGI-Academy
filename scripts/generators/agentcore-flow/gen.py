# Builds blog/agentcore-harness-flow.html: the AgentCore harness execution flow, interactive.
#   python3 scripts/generators/agentcore-flow/gen.py
# Facts checked against the AgentCore developer guide (harness pages) on 8 Dec 2026; see SRC below.
import html, re, os, json
S = os.path.dirname(os.path.abspath(__file__)) + '/'
R = os.path.normpath(S + '../../..') + '/'
E = html.escape
SLUG = 'agentcore-harness-flow'
TITLE = 'The AgentCore Harness, Step by Step: One Request Through the Managed Agent Loop'
DOC = 'https://docs.aws.amazon.com/bedrock-agentcore/latest/devguide/'
def D(p, t): return f'<a href="{DOC}{p}.html" target="_blank" rel="noopener">{t}</a>'

# ---------- the flowchart: nodes (id, title, subtitle, colour, y, height) ----------
C = {'b': ('#eff6ff', '#2563eb'), 'o': ('#fff7ed', '#d97706'), 'r': ('#fef2f2', '#dc2626'), 'p': ('#f5f3ff', '#7c3aed'),
     't': ('#f0fdfa', '#0d9488'), 'g': ('#f0fdf4', '#16a34a'), 's': ('#f8fafc', '#64748b')}
N = [('user', 'User / application / workflow', 'Prompt · actorId · sessionId', 's', 20, 52),
     ('auth', '1. Authentication and authorization', 'IAM (SigV4) or inbound OAuth (JWT)', 'b', 92, 52),
     ('inv', '2. InvokeHarness', 'Endpoint resolves the selected version', 'b', 164, 52),
     ('sess', '3. Initialize or reuse session', 'microVM · filesystem · shell · identity', 'o', 268, 52),
     ('bih', '4. before_invocation hook', 'Lambda allow/deny · SNS · EventBridge', 'r', 340, 52),
     ('mem', '5. Restore state and memory', 'Short-term events · long-term retrieval', 'o', 412, 52),
     ('ctx', '6. Assemble model context', 'Instructions · skills · tools · history', 'o', 484, 52),
     ('llm', '7. Invoke the selected model', 'Bedrock · OpenAI · Gemini · LiteLLM', 'p', 556, 52),
     ('btc', '8. before_tool_call hook', 'Lambda deny skips the tool; loop continues', 'r', 712, 52),
     ('tool', '9. Execute the selected tool', '', 't', 784, 176),
     ('atc', '10. after_tool_call hook', 'Inspect the result, or stop the invocation', 'r', 980, 52),
     ('upd', '11. Update reasoning context', 'Tool results · limits · context management', 'o', 1052, 52),
     ('fin', '12. Final response / streaming', 'State persisted to memory if enabled', 'g', 1156, 52),
     ('aih', '13. after_invocation hook', 'Stop reason · token counts · events', 's', 1228, 52),
     ('cli', 'Client receives the outcome', 'Completed response, or a stop reason', 'g', 1300, 52)]
CHIPS = ['Gateway (APIs, MCP)', 'Remote MCP server', 'Browser', 'Code Interpreter', 'Shell · read/write/edit', 'Subagent · todo_write', 'Connections (Preview)', 'Inline function → client']
X0, W = 120, 480
def node(i, t, s, c, y, h):
    f, st = C[c]
    g = f'<g class="fn" id="n-{i}" data-id="{i}" tabindex="0" role="button" aria-label="{E(t)}"><rect x="{X0}" y="{y}" width="{W}" height="{h}" rx="9" fill="{f}" stroke="{st}" stroke-width="1.6"/>'
    if i == 'tool':
        g += f'<text x="360" y="{y+24}" text-anchor="middle" class="ft">{E(t)}</text>'
        for k, ch in enumerate(CHIPS):
            cx, cy = X0 + 14 + (k % 2) * 232, y + 40 + (k // 2) * 33
            g += f'<rect x="{cx}" y="{cy}" width="220" height="26" rx="5" fill="#fff" stroke="#99f6e4"/><text x="{cx+110}" y="{cy+17}" text-anchor="middle" class="fc">{E(ch)}</text>'
    else:
        g += f'<text x="360" y="{y+22}" text-anchor="middle" class="ft">{E(t)}</text><text x="360" y="{y+40}" text-anchor="middle" class="fs">{E(s)}</text>'
    return g + '</g>'
Y = {i: (y, h) for i, _, _, _, y, h in N}
def bot(i): return Y[i][0] + Y[i][1]
def top(i): return Y[i][0]
EDGES = {  # id: (svg path, dashed?)
 'user-auth': (f'M360 {bot("user")} V{top("auth")}', 0), 'auth-inv': (f'M360 {bot("auth")} V{top("inv")}', 0),
 'inv-sess': (f'M360 {bot("inv")} V{top("sess")}', 0), 'sess-bih': (f'M360 {bot("sess")} V{top("bih")}', 0),
 'bih-mem': (f'M360 {bot("bih")} V{top("mem")}', 0), 'mem-ctx': (f'M360 {bot("mem")} V{top("ctx")}', 0),
 'ctx-llm': (f'M360 {bot("ctx")} V{top("llm")}', 0), 'llm-dec': (f'M360 {bot("llm")} V630', 0),
 'dec-btc': (f'M360 678 V{top("btc")}', 0), 'btc-tool': (f'M360 {bot("btc")} V{top("tool")}', 0),
 'tool-atc': (f'M360 {bot("tool")} V{top("atc")}', 0), 'atc-upd': (f'M360 {bot("atc")} V{top("upd")}', 0),
 'upd-llm': (f'M{X0} {top("upd")+26} H72 V{top("llm")+26} H{X0}', 0),
 'dec-fin': (f'M450 654 H648 V{top("fin")+26} H600', 0),
 'fin-aih': (f'M360 {bot("fin")} V{top("aih")}', 0), 'aih-cli': (f'M360 {bot("aih")} V{top("cli")}', 0),
 'bih-stop': (f'M600 {top("bih")+26} H690 V{top("cli")+26} H600', 1),
 'atc-stop': (f'M600 {top("atc")+26} H690', 1),
 'btc-skip': (f'M{X0} {top("btc")+26} H90 V{top("upd")+14} H{X0}', 1),
 'tool-client': (f'M600 {top("tool")+150} H624 V{top("cli")+40} H600', 1)}
def edge(i, d, dash):
    return f'<path id="e-{i}" class="fe{" dash" if dash else ""}" d="{d}" fill="none" marker-end="url(#ah)"/>'
svg = ['<svg viewBox="0 0 720 1500" class="flow" role="img" aria-label="AgentCore harness execution flow">',
       '<defs><marker id="ah" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0 0L10 5L0 10z" fill="context-stroke"/></marker></defs>',
       f'<rect x="40" y="236" width="664" height="1132" rx="14" fill="#fffbeb" fill-opacity=".45" stroke="#d97706" stroke-dasharray="7 5"/>',
       '<text x="360" y="258" text-anchor="middle" class="fk">AGENTCORE RUNTIME · ONE ISOLATED microVM PER SESSION</text>',
       '<text x="56" y="900" class="fk" transform="rotate(-90 56 900)" text-anchor="middle">REASON → ACT → OBSERVE → REPEAT</text>',
       '<g id="n-dec" class="fn" data-id="dec" tabindex="0" role="button" aria-label="Tool required?"><polygon points="360,630 450,654 360,678 270,654" fill="#f5f3ff" stroke="#7c3aed" stroke-width="1.6"/><text x="360" y="659" text-anchor="middle" class="ft" style="font-size:13px">Tool required?</text></g>',
       '<text x="372" y="697" class="fy">yes</text><text x="600" y="646" class="fs">no</text><text x="696" y="334" class="fd" text-anchor="end">deny / stop</text>']
svg += [edge(i, d, dash) for i, (d, dash) in EDGES.items()]
svg += [node(*x) for x in N]
svg.append(f'<rect x="40" y="1388" width="664" height="96" rx="12" fill="#f1f5f9" stroke="#94a3b8"/><text x="372" y="1412" text-anchor="middle" class="ft">Cross-cutting production controls</text>'
           '<text x="372" y="1434" text-anchor="middle" class="fs">IAM · JWT identity · VPC · Gateway policies · execution limits</text>'
           '<text x="372" y="1452" text-anchor="middle" class="fs">Observability (CloudWatch) · CloudTrail · memory · filesystem mounts</text>'
           '<text x="372" y="1470" text-anchor="middle" class="fs">Evaluations → optimization → immutable versions → endpoints</text>')
svg.append('</svg>')
SVG = ''.join(svg)

# ---------- detail for each step (shown when a box is clicked) ----------
INFO = {
 'user': ('The caller', 'An application, a person through an app, or a workflow (for example the InvokeHarness state in AWS Step Functions) sends messages with a <code>runtimeSessionId</code> and, optionally, an end-user ID. Memory is scoped by actor ID plus session ID.', 'harness-memory'),
 'auth': ('Who may call', 'Either AWS IAM (SigV4) or inbound OAuth with a JWT authorizer. Only the JWT path carries per-user identity into downstream tool calls; with SigV4 there is no per-user credential scoping. Calling InvokeHarness needs both <code>InvokeHarness</code> and <code>InvokeAgentRuntime</code> permissions.', 'harness-security'),
 'inv': ('Which version runs', 'Every update creates a new immutable version. Endpoints point at versions; DEFAULT follows the latest, and a named endpoint such as production moves only when you update it, which is also how you roll back. Model, prompt, tools, skills and limits can be overridden for one call.', 'harness-versioning'),
 'sess': ('The sandbox', 'Each session runs in its own Firecracker microVM with its own filesystem and shell. An idle microVM stays warm for 15 minutes by default (60 s to 8 h) and lives at most 8 hours; memory and mounted files survive a replaced microVM.', 'harness-environment'),
 'bih': ('Gate before anything runs', 'Receives the messages in the request <i>before</i> session state is restored. A Lambda target must answer allow or deny; deny stops the invocation and the stream ends with stop reason <code>hook_stopped</code>. SNS and EventBridge targets only notify and never block. Up to 20 hooks per harness.', 'harness-lifecycle-hooks'),
 'mem': ('Remembering', 'With memory enabled (the default is managed memory), the harness loads stored history for the same session. Short-term memory keeps raw events; long-term memory extracts knowledge with strategies such as semantic, summarization, user preference or episodic, retrieved by search in later sessions.', 'harness-memory'),
 'ctx': ('What the model sees', 'System prompt, skills, tool definitions and history. The recommended built-in tool set alone adds about 3,000 input tokens per model call; Bedrock models get automatic prompt caching. Truncation can be a sliding window, summarization or none.', 'harness-tools'),
 'llm': ('Any of four provider families', 'Models from Amazon Bedrock, OpenAI, Google Gemini or any LiteLLM-compatible provider, switchable mid-session without losing context. The loop itself is Strands Agents, the AWS open-source agent framework.', 'harness-models'),
 'dec': ('The model decides', 'If the model asks for a tool, the loop continues to step 8; if it answers, the loop ends at step 12. Each pass through the loop counts against <code>maxIterations</code> (default 75).', 'harness-operations'),
 'btc': ('Gate before a tool runs', 'Receives the tool name, type, tool-use ID and the model-generated input. A Lambda deny <b>skips that tool and the loop continues</b>; it does not stop the invocation. It also runs for inline functions before they are handed to the client.', 'harness-lifecycle-hooks'),
 'tool': ('Six tool types plus built-ins', 'MCP servers, AgentCore Gateway, Connections (Preview), Browser, Code Interpreter and inline functions; built-ins include shell, read, write, edit, todo_write, retrieve_context, subagent and web_fetch. An inline function pauses the loop and returns the call to your code: this is how human approval is done, client-side.', 'harness-tools'),
 'atc': ('Gate after a tool runs', 'Receives the tool result, and an error string if the tool raised one. A Lambda deny <b>keeps the result, then stops the invocation</b> with <code>hook_stopped</code>. For inline functions it confirms the harness processed a client result, not that the client actually did the action.', 'harness-lifecycle-hooks'),
 'upd': ('Back round the loop', 'Results join the context. Large results (over about 1,500 tokens) can be moved out with retrieve_context, leaving a preview. Hard caps stop runaway agents: maxIterations (75), timeoutSeconds (3,600) and an optional maxTokens budget.', 'harness-operations'),
 'fin': ('The answer', 'The response streams back to the caller; with memory enabled, the conversation is stored so the next call with the same session ID continues it.', 'harness-memory'),
 'aih': ('Gate after the answer', 'Receives the stop reason and input and output token counts. A deny is reported in the stream but cannot retract output already sent. Typical use: record usage, start follow-up workflows.', 'harness-lifecycle-hooks'),
 'cli': ('What the client gets', 'Either a completed response or a stop reason: the end of the turn, a tool use handed to the client (inline function), a limit, or <code>hook_stopped</code>.', 'harness-lifecycle-hooks')}

# ---------- scenarios: list of (highlight ids, caption) ----------
MAIN = [('user user-auth', 'A request arrives with a prompt and a session ID.'), ('auth auth-inv', 'The caller is authenticated (IAM or JWT) and authorized.'),
        ('inv inv-sess', 'The endpoint resolves which immutable version of the harness to run.'), ('sess sess-bih', 'The session\'s microVM is started, or reused if still warm.'),
        ('bih bih-mem', 'before_invocation: a Lambda checks the request and answers allow.'), ('mem mem-ctx', 'Stored history and long-term memories for this actor are loaded.'),
        ('ctx ctx-llm', 'Instructions, skills, tool definitions and history are assembled.'), ('llm llm-dec', 'The model reasons over the context.')]
TOOL = [('dec dec-btc', 'It asks for a tool.'), ('btc btc-tool', 'before_tool_call: the tool and its input are checked; allowed.'),
        ('tool tool-atc', 'The harness runs the tool inside the session.'), ('atc atc-upd', 'after_tool_call: the result is inspected; allowed.'),
        ('upd upd-llm', 'The result joins the context; the iteration counter goes up.'), ('llm llm-dec', 'The model reasons again with the new information.')]
END = [('dec dec-fin', 'No more tools needed: it answers.'), ('fin fin-aih', 'The answer streams back; state is saved to memory.'),
       ('aih aih-cli', 'after_invocation: stop reason and token counts go to the hook targets.'), ('cli', 'The client has the completed response.')]
SCEN = {
 'one': ('🔁 One tool call', MAIN + TOOL + END),
 'none': ('💬 No tool needed', MAIN + END),
 'deny': ('⛔ Request denied', MAIN[:4] + [('bih bih-stop', 'before_invocation: the Lambda answers <b>deny</b>.'), ('cli', 'The invocation stops before the agent starts: stop reason <code>hook_stopped</code>. No model call, no tokens.')]),
 'skip': ('⏭️ Tool skipped', MAIN + [TOOL[0], ('btc btc-skip', 'before_tool_call: the Lambda answers <b>deny</b> (say, a write to a production table).'), ('upd upd-llm', 'The tool is skipped, <b>not</b> the invocation; the model learns the call did not run.'), ('llm llm-dec', 'It reasons again and finds another way.')] + END),
 'stop': ('🛑 Stopped after a tool', MAIN + TOOL[:3] + [('atc atc-stop bih-stop', 'after_tool_call: the result looks wrong; the Lambda answers <b>deny</b>.'), ('cli', 'The result is kept, then the invocation stops with <code>hook_stopped</code>.')]),
 'human': ('🙋 Human approval', MAIN + [TOOL[0], ('btc btc-tool', 'before_tool_call allows an inline function named, say, approve_payment.'), ('tool tool-client', 'The harness <b>pauses</b> and hands the call to the client (stop reason tool_use).'),
           ('cli', 'Your application asks a person. When they approve, it sends the result in a new InvokeHarness call with the same session ID.'), ('atc atc-upd', 'after_tool_call runs once on the returned result; allowed.'), ('upd upd-llm', 'The loop resumes where it paused.')] + END)}
SCEN_JS = json.dumps({k: {'name': v[0], 'steps': [[a.split(), b] for a, b in v[1]]} for k, v in SCEN.items()})
INFO_JS = json.dumps({k: [t, b, DOC + p + '.html'] for k, (t, b, p) in INFO.items()})

PLAYER = f'''<div class="fl" id="fl"><div class="fl-sc">{''.join(f'<button type="button" data-s="{k}"{" class=on" if k == "one" else ""}>{v[0]}</button>' for k, v in SCEN.items())}</div>
<div class="fl-ctl"><button type="button" id="flp">▶ Play</button><button type="button" id="flb" aria-label="Previous step">‹</button><button type="button" id="fln" aria-label="Next step">›</button><span id="flc"></span></div>
<div class="fl-cap" id="flcap" aria-live="polite"></div><div class="fl-wrap">{SVG}</div>
<div class="fl-info" id="fli"><b>Tap any box</b> for what it does, from AWS's documentation.</div></div>'''
JS = '''<script>(function(){var SC=''' + SCEN_JS + ''',INFO=''' + INFO_JS + ''';var cur='one',i=0,tm=null;
var $=function(s){return document.getElementById(s);};
function paint(){var st=SC[cur].steps;document.querySelectorAll('.flow .on,.flow .done').forEach(function(x){x.classList.remove('on','done');});
for(var k=0;k<=i;k++){st[k][0].forEach(function(id){var el=$('n-'+id)||$('e-'+id);if(el)el.classList.add(k===i?'on':'done');});}
$('flcap').innerHTML='<b>'+(i+1)+'.</b> '+st[i][1];$('flc').textContent='step '+(i+1)+' / '+st.length;
var n=st[i][0].map(function(id){return $('n-'+id);}).filter(Boolean)[0];if(n&&tm){var w=document.querySelector('.fl-wrap'),r=n.getBoundingClientRect(),wr=w.getBoundingClientRect();if(r.top<wr.top||r.bottom>wr.bottom)w.scrollTop+=r.top-wr.top-wr.height/3;}}
function stop(){clearInterval(tm);tm=null;$('flp').textContent='▶ Play';}
function go(k){i=Math.max(0,Math.min(SC[cur].steps.length-1,k));paint();}
$('flp').addEventListener('click',function(){if(tm){stop();return;}if(i>=SC[cur].steps.length-1)go(0);this.textContent='⏸ Pause';tm=setInterval(function(){if(i>=SC[cur].steps.length-1){stop();return;}go(i+1);},2000);});
$('flb').addEventListener('click',function(){stop();go(i-1);});$('fln').addEventListener('click',function(){stop();go(i+1);});
document.querySelectorAll('.fl-sc button').forEach(function(b){b.addEventListener('click',function(){stop();document.querySelectorAll('.fl-sc button').forEach(function(x){x.classList.toggle('on',x===b);});cur=b.dataset.s;go(0);});});
document.querySelectorAll('.flow .fn').forEach(function(g){function sh(){var d=INFO[g.dataset.id];if(!d)return;$('fli').innerHTML='<b>'+d[0]+'.</b> '+d[1]+' <a hre'+'f="'+d[2]+'" target="_blank" rel="noopener">AWS docs ↗</a>';}
g.addEventListener('click',sh);g.addEventListener('keydown',function(e){if(e.key==='Enter'||e.key===' '){sh();e.preventDefault();}});});go(0);})();</script>'''
CSS = '''<style>
.wr-hero p{color:#e2e8f0}
.fl{border:1px solid #d0d7de;border-radius:14px;background:#f8fafc;padding:12px;margin:18px 0}
.fl-sc{display:flex;flex-wrap:wrap;gap:6px;margin-bottom:8px}.fl-sc button,.fl-ctl button{border:1px solid #cbd5e1;background:#fff;border-radius:999px;padding:5px 12px;font:600 .85rem system-ui;cursor:pointer}
.fl-sc button.on{background:#1e293b;color:#fff;border-color:#1e293b}.fl-ctl{display:flex;gap:8px;align-items:center}.fl-ctl button{border-radius:8px}
#flc{font:600 .8rem ui-monospace,monospace;color:#475569}
.fl-cap{min-height:2.8em;margin:8px 0;background:#fff;border-left:4px solid #f59e0b;border-radius:6px;padding:8px 12px;font-size:.95rem}
.fl-wrap{max-height:640px;overflow:auto;background:#fff;border:1px solid #e2e8f0;border-radius:10px;scroll-behavior:smooth}
.flow{display:block;width:100%;max-width:720px;margin:0 auto;font-family:Inter,system-ui,sans-serif}
.flow .ft{font-size:15px;font-weight:700;fill:#0f172a}.flow .fs{font-size:12px;fill:#475569}.flow .fc{font-size:11.5px;fill:#134e4a}.flow .fk{font-size:11px;font-weight:700;fill:#b45309;letter-spacing:.6px}
.flow .fy{font-size:12px;fill:#15803d}.flow .fd{font-size:11.5px;fill:#dc2626}
.flow .fe{stroke:#64748b;stroke-width:1.8}.flow .fe.dash{stroke:#dc2626;stroke-dasharray:6 5;opacity:.75}
.flow .fn{cursor:pointer;transition:opacity .3s}.flow .fn:focus{outline:none}.flow .fn:focus rect,.flow .fn:focus polygon{stroke-width:3}
.flow.playing .fn{opacity:.45}
.flow .fn.done{opacity:.85}.flow .fn.on{opacity:1}.flow .fn.on>rect,.flow .fn.on>polygon{stroke-width:3.5;filter:drop-shadow(0 0 6px rgba(245,158,11,.8))}
.flow .fe.on{stroke:#f59e0b;stroke-width:3.5;stroke-dasharray:8 6;animation:fe 0.8s linear infinite;opacity:1}.flow .fe.done{stroke:#f59e0b;opacity:.7}
@keyframes fe{to{stroke-dashoffset:-14}}
.fl-info{margin-top:10px;background:#fff;border:1px dashed #94a3b8;border-radius:8px;padding:8px 12px;font-size:.93rem}
@media (max-width:600px){.fl-wrap{max-height:520px}}
@media (prefers-reduced-motion:reduce){.flow .fe.on{animation:none}}
</style>'''
JS = JS.replace("function paint(){", "function paint(){document.querySelector('.flow').classList.add('playing');")

def P(*ps): return ''.join(f'<p>{p}</p>' for p in ps)
def TBL(hd, rows): return '<div class="wr-scroll"><table class="as-cmp mini"><tr>' + ''.join(f'<th>{h}</th>' for h in hd) + '</tr>' + ''.join('<tr>' + ''.join(f'<td>{c}</td>' for c in r) + '</tr>' for r in rows) + '</table></div>'
def UL(*xs): return '<ul class="mo-pts">' + ''.join(f'<li>{x}</li>' for x in xs) + '</ul>'
def YT(q, a): return f'<details class="yt"><summary>🤔 Your turn: {q}</summary><p>{a}</p></details>'
SEC = []
def sec(i, t, b): SEC.append((i, t, b))

sec('what', 'What the harness is',
P('Every agent has the same inner loop: call the model, run the tools it asks for, feed results back, repeat. Running that loop for many users needs a lot around it: an isolated sandbox per user, memory, identity, tool credentials, limits and tracing. '
  'AWS calls the whole package the <b>agent harness</b>, and its managed version in Amazon Bedrock AgentCore turns it into configuration: you declare the model, instructions, tools, skills, memory and limits, and AgentCore runs the loop (' + D('harness', 'AgentCore harness') + ').')
+ UL('<b>Runs on AgentCore Runtime:</b> one Firecracker microVM per session, with its own filesystem and shell.',
     '<b>The loop is Strands Agents</b>, the AWS open-source agent framework; you can export a harness to Strands code when configuration is not enough.',
     '<b>No separate charge</b> for the harness; you pay for the Runtime, Memory, tools and model tokens it uses (AWS\'s statement).',
     '<b>Generally available</b> in the Regions AWS lists, per the developer guide as read on 8 December 2026.')
+ P('The flow below is one request through that harness, in thirteen steps. Pick a scenario and press play, or tap any box.'))

sec('flow', 'The flow, interactive',
PLAYER + P('<i>Our reading:</i> the order of steps 3 to 6 is the conceptual order the diagram shows. The documentation states explicitly only that <code>before_invocation</code> runs before session state is restored; exactly when the microVM starts relative to it is not documented, so treat step 3\'s position as approximate.'))

sec('steps', 'All thirteen steps, with what AWS documents',
TBL(['#', 'Step', 'What happens', 'What you configure'], [
 ['1', 'Authentication', 'IAM SigV4, or a JWT from your identity provider. Only JWT carries the end user\'s identity on to tools.', 'Execution role; JWT authorizer'],
 ['2', 'InvokeHarness', 'An endpoint resolves an immutable version; per-call overrides allowed.', 'Endpoints, versions, overrides'],
 ['3', 'Session', 'microVM started or reused; idle timeout 900 s by default, 8 h maximum life.', 'Lifecycle timeouts, custom container, S3 Files or EFS mounts, VPC'],
 ['4', 'before_invocation', 'Sees the request messages; Lambda deny stops everything (<code>hook_stopped</code>).', 'Hooks (up to 20): Lambda, SNS, EventBridge'],
 ['5', 'Memory', 'Loads short-term history and long-term records for actor + session.', 'Managed or existing memory; strategies; expiry'],
 ['6', 'Context', 'Prompt, skills, tool definitions (~3,000 tokens for the built-in set), history.', 'System prompt, skills, allowedTools, truncation'],
 ['7', 'Model', 'Bedrock, OpenAI, Gemini or LiteLLM; switchable mid-session.', 'Model config; per-call override'],
 ['8', 'before_tool_call', 'Sees tool name and input; Lambda deny skips the tool only.', 'Hooks'],
 ['9', 'Tool', 'Six tool types plus built-in shell, files, plan, subagent, fetch; inline functions run on the client.', 'Tools, Gateway, MCP URLs, connections'],
 ['10', 'after_tool_call', 'Sees the result; Lambda deny keeps it and stops the invocation.', 'Hooks'],
 ['11', 'Update context', 'Result added; large results offloaded; limits checked.', 'maxIterations 75, timeoutSeconds 3,600, maxTokens'],
 ['12', 'Response', 'Streamed back; state saved to memory.', 'Streaming client'],
 ['13', 'after_invocation', 'Stop reason and token counts; a deny cannot retract output.', 'Hooks']]))

sec('hooks', 'The four hooks, side by side',
P('The most useful part of the diagram is where it puts the red boxes. The documentation is precise about what a "deny" from a Lambda target does at each one, and they are not the same (' + D('harness-lifecycle-hooks', 'lifecycle hooks') + '):')
+ TBL(['Hook', 'The target receives', 'A Lambda deny…', 'Typical use'], [
 ['before_invocation', 'The request\'s messages, before state is restored', '…stops the invocation before the agent starts', 'Input validation, tenant checks, quotas'],
 ['before_tool_call', 'Tool name, type, tool-use ID, model-generated input', '…skips that tool; the loop continues', 'Block risky actions, argument checks'],
 ['after_tool_call', 'Tool result, plus an error string if it failed', '…keeps the result, then stops', 'Data-leak checks, anomaly stops'],
 ['after_invocation', 'Stop reason, input and output token counts', '…is reported; output already streamed stays', 'Usage records, follow-up workflows']])
+ UL('<b>Only Lambda decides.</b> SNS and EventBridge targets are notifications: they never block the loop, and a delivery error does not stop it. Ordering is only preserved for SNS FIFO topics.',
     '<b>Hooks are set on the harness, not per call.</b> They cannot be overridden in an InvokeHarness request.',
     '<b>A Lambda can fail.</b> Each Lambda hook has a timeout and a <code>failureMode</code>; the documentation\'s example sets it to deny, so a broken checker blocks rather than waves through.',
     '<b>Subagents share them.</b> A child agent created with the subagent tool shares the invocation\'s limits and tool-call hooks.'))

sec('human', 'Human approval is your application\'s job',
P('The diagram marks human approval with an asterisk, and the documentation explains why. The harness has no approval screen. Instead, you declare an <b>inline function</b>: when the model calls it, the harness pauses and returns the call to your code with stop reason <code>tool_use</code>. '
  'Your application asks a person, then sends the result back in a <i>new</i> InvokeHarness request with the same session ID, and the loop resumes (' + D('harness-tools', 'tools') + ').')
+ UL('Because the follow-up is a new invocation, the invocation hooks run again; <code>before_tool_call</code> for the pending call does not repeat, and <code>after_tool_call</code> runs once on the returned result.',
     'AWS warns that <code>after_tool_call</code> on an inline function confirms only that the harness received a result from the client, not that the client really performed the action. Authenticate and validate before treating it as an audit record.'))

sec('controls', 'The production controls around the loop',
TBL(['Control', 'What AWS documents'], [
 ['Identity', 'IAM execution role you own; inbound OAuth (JWT) for per-user identity; AgentCore Identity token vault for user-scoped credentials (JWT path only).'],
 ['Network', 'VPC connectivity for private resources.'],
 ['Policy', 'Policies on AgentCore Gateway (Cedar is one of the languages listed) gate which actions a caller can invoke and with which arguments.'],
 ['Limits', 'maxIterations (75), timeoutSeconds (3,600), maxTokens, idle and lifetime limits for the microVM.'],
 ['Observability', 'Traces, logs and metrics in CloudWatch (Transaction Search must be on); CloudTrail records harness calls under the Runtime resource type.'],
 ['Change management', 'Immutable versions on every update; named endpoints for dev, staging and production; roll back by repointing an endpoint; evaluations and A/B tests on real traffic.']])
+ P('AWS describes security as shared: the harness enforces IAM or JWT authentication and microVM isolation, but anyone who passes that gate reaches every tool configured on the harness, so <b>caller authorization and input validation are the customer\'s responsibility</b> (' + D('harness-security', 'security') + '). That is what the before_invocation and before_tool_call hooks are for.'))

sec('vs', 'Harness or Runtime?',
TBL(['', 'AgentCore harness', 'AgentCore Runtime'], [
 ['The loop', 'Provided (Strands Agents)', 'Your own code, any framework'],
 ['Change a model or tool', 'Configuration change', 'Code change and redeploy'],
 ['Memory, tools, skills, observability', 'Configuration fields', 'Called from your code via the SDK'],
 ['When to choose it', 'Standard tool-using agents', 'Custom orchestration the harness cannot express']])
+ P('Source: ' + D('harness-vs-runtime', 'harness vs Runtime') + '. <i>Our reading:</i> the harness is AWS\'s answer to the managed agent runtimes compared in ' + '<a href="harness-architecture-comparison.html">our architecture comparison</a>; what is distinctive is how much of the control surface (four hooks, per-call overrides, versioned endpoints) is configuration rather than code.'))

sec('check', 'Check yourself',
YT('A before_tool_call Lambda denies a database write. Does the user get an error?', 'Not necessarily. The tool is skipped and the loop continues; the model sees that the call did not run and may answer another way. Only before_invocation and after_tool_call denials stop the invocation.')
+ YT('Your EventBridge hook target is down. What happens to the agent?', 'Nothing: EventBridge and SNS deliveries are not awaited, and a delivery error does not stop the invocation. Only Lambda targets can change the loop.')
+ YT('Why can\'t an after_invocation hook stop a bad answer?', 'The answer has already streamed to the client. It can only record the decision. Checks that must block belong in the earlier hooks.')
+ YT('Your callers sign requests with IAM. Can tools act with each end user\'s own credentials?', 'No. Per-user identity flows to tools only when callers authenticate with a JWT through inbound OAuth.')
+ YT('A support agent loops on the same tool. What stops it?', 'maxIterations (75 by default) and timeoutSeconds (3,600 by default), plus an optional maxTokens budget, set on the harness or per call.'))

sec('related', 'Related on this site',
UL('<a href="agentic-bedrock-agentcore.html">Amazon Bedrock AgentCore, taken apart</a>: each AgentCore service on its own.',
   '<a href="agentic-blueprint-aws.html">A production-ready agent on AWS, layer by layer</a>.',
   '<a href="harness-architecture-comparison.html">Harness product architectures compared</a>, and <a href="harness-production-engineering.html">harness production engineering</a>.',
   '<a href="g4-pattern-10-human-in-the-loop.html">The human-in-the-loop pattern</a> on another platform.'))

sec('sources', 'Sources',
UL('AWS AgentCore developer guide, read 8 December 2026: ' + ', '.join(D(p, t) for p, t in [('harness', 'overview'), ('harness-lifecycle-hooks', 'lifecycle hooks'), ('harness-tools', 'tools'), ('harness-models', 'models'), ('harness-memory', 'memory'),
   ('harness-environment', 'environment'), ('harness-operations', 'observability and cost controls'), ('harness-versioning', 'versioning'), ('harness-security', 'security'), ('harness-vs-runtime', 'harness vs Runtime')]) + '. Product details are AWS\'s own statements and can change.',
   'Layout adapted from a public infographic by Suman Kamireddy.'))

nav = '<div class="wr-section-nav">' + ''.join(f'<a href="#{i}">{E(t)}</a>' for i, t, _ in SEC) + '</div>'
body = ''.join(f'<h2 id="{i}" class="wr-sec">{k+1}. {E(t)}</h2>\n{b}\n' for k, (i, t, b) in enumerate(SEC))
words = len(re.sub(r'<[^>]+>', ' ', re.sub(r'<svg.*?</svg>|<script.*?</script>', '', body, flags=re.S)).split())
T = open(R + 'blog/computer-use-labs.html').read()
head = T[:T.index('<!-- NAV:END -->') + len('<!-- NAV:END -->')]
head = re.sub(r'<title>.*?</title>', '<title>' + E(TITLE) + ' — FrontierAGI Academy</title>', head, 1)
head = re.sub(r'<!-- SEO:START -->.*?<!-- SEO:END -->\n?', '', head, 1, flags=re.S)
tail_css = T[T.index('</main>') + 7:T.index('<script src="../app.js')].replace('linear-gradient(135deg,#0f172a,#7c3aed 50%,#d97706)', 'linear-gradient(135deg,#0f172a,#0f766e 50%,#d97706)')
BASE = open(R + 'scripts/generators/capstone/story.py').read().split("CSS = '''")[1].split("'''")[0]
main = f'''
<main style="padding-top: 94px;">
  <div class="blog-post-wrap st">
    <div class="blog-breadcrumb"><a href="../index.html">Home</a><span>›</span><a href="../pages/blog.html">Blog</a><span>›</span><span>Harness Engineering</span></div>
    <div class="wr-hero cs-hero as-hero sf-hero">
      <span class="wr-badge">Harness Engineering · product deep dive · interactive flow</span>
      <h1>{E(TITLE)}</h1>
      <p>Amazon Bedrock AgentCore's managed harness runs the agent loop for you. Follow one request through its thirteen steps, play six scenarios (a tool call, a denied request, a skipped tool, a stop after a tool, a human approval), and see exactly what each of its four lifecycle hooks can and cannot do, checked against AWS's documentation.</p>
    </div>
    <div class="blog-meta-row"><div class="blog-author-chip"><div class="blog-author-avatar">FL</div><div><div class="blog-author-name">FrontierAGI Team</div><div class="blog-post-date">December 8, 2026 · {round(words/230)} min read</div></div></div></div>
    <div class="wr-box wr-caveat"><b class="l">⚠️ How to read this</b>Product facts are AWS's own documentation as read on 8 December 2026 and can change; the scenarios are illustrations, not recordings of a real run.
    <i>Our reading</i> marks judgement. <b>Disclosure:</b> Claude, made by Anthropic, helps write this site; AgentCore can run Anthropic models among others, and Amazon is an investor in Anthropic. We do not recommend one agent platform over another.</div>
    {nav}
{body}
</main>{tail_css}{JS}<script src="../app.js"></script>
</body>
</html>
'''
open(R + 'blog/' + SLUG + '.html', 'w').write(head.replace('</head>', BASE + CSS + '</head>', 1) + main)
print(SLUG, 'words', words)
