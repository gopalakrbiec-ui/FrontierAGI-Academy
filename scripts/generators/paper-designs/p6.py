HERO = 'OpenClaw is an open-source personal assistant that runs on your own computer and talks to you through the chat apps you already use. It is not a research paper but a working system, developed in the open by the OpenClaw Foundation, and it is a good case study in the hardest design problem for personal agents: an assistant that can read messages from anyone and act on your files, email and devices.'
CAV = 'Facts come from the OpenClaw README (github.com/openclaw/openclaw, read 1 Dec 2026) and a forensic study of OpenClaw by Gruber and Hilgert (arXiv 2604.05589). Its docs site was not opened, so details beyond the README are marked ⚠️. Our toy script is a simplified gateway, not OpenClaw’s code.'

sec('what', 'What it is', P(
 'In its own words, OpenClaw is “an open-source AI assistant that runs on your own computer and meets you in the channels you already use”: Discord, iMessage, Slack, Teams, Telegram, WhatsApp and more than twenty others, plus apps for macOS, iOS and Android. The README’s promise is “Yours, with no catch”: state, memory and credentials live on your hardware, and models and agent harnesses (it names Claude, Codex and local models) are plugins you can swap. It also states plainly that a daily update check is on by default and records version, platform and approximate location.') + MAP)

sec('arch', 'The design: a local gateway in the middle',
 FIG('6-openclaw.svg', 'Channels into a local gateway, an agent with swappable model, tools, memory, device nodes and security', 'Our simplification from the README and the forensic study.') +
 P('The README describes the pieces. The <b>Gateway</b> is the local control plane for sessions, tools, events and channel connections; the Control UI, command line and terminal UI all talk to it. <b>Channels</b> bring the assistant into messaging apps. <b>Companion apps and nodes</b> add voice, a canvas, camera, screen and device actions. <b>Tools, skills and plugins</b> extend what it can do, with a skills hub for sharing.',
   'The forensic study adds the agent’s side: a central gateway and a primary agent that can spawn sub-agents, with skills for sending email, controlling a browser, managing a calendar and working with local files, plus persistent memory. Its main finding for designers: rule-based parts of the system leave the same traces every time, while what the agent writes (reasoning, tool choices, its own memory entries) varies run to run, so reconstructing “why did it do that?” is harder than for ordinary software.') +
 YT('why put a gateway between the chat apps and the agent?', 'So that one place decides who is allowed to talk to the assistant, which session a message belongs to, and which tools that session may use. Without it, every channel integration would need its own security rules.'))

sec('security', 'The hard part: everything inbound is untrusted', P(
 'A personal assistant reads text written by strangers (emails, group chats, web pages) and has tools that act on your life. That is exactly the combination behind most agent security incidents (see ' + L('agent-failures-injection', 'prompt injection cases') + '). OpenClaw’s README is direct about it: treat inbound messages as untrusted input. Direct-message channels pair unknown senders by default, and the owner approves a pairing with a command. Tools run on the host for the main session unless you configure sandboxing, and the project points users to a security guide and an exposure runbook before going further ⚠️.',
   'Read that last part carefully: the default trades safety for convenience on the main session. Any personal assistant has to make this choice somewhere, and the right default depends on who installs it.'))

sec('toy', 'Build it: a tiny gateway',
 P('The script is not OpenClaw’s code. It shows three gateway rules: unknown senders are held until paired, tools are checked against a per-session policy, and risky tools wait for the owner even when the request comes from the owner’s own account (a forwarded email can carry someone else’s instructions).') +
 RUN('openclaw_toy.py'))

sec('lessons', 'Design lessons',
 LES('Put one gate in front of every channel', 'Identity, pairing, sessions and tool policy in one place, not per integration.') +
 LES('Separate “who is asking” from “what the text says”', 'A message from your own account can still contain an attacker’s words.') +
 LES('Default to asking for irreversible actions', 'Sending email, deleting files and payments deserve an approval step.') +
 LES('Keep state local when you promise privacy, and say what still leaves', 'OpenClaw is explicit that prompts go to the model provider and that update checks report details. Honest defaults build trust.') +
 LES('Log for reconstruction', 'Agent-written actions vary between runs; keep enough traces to answer “why did it do that?”.'))

sec('exercise', 'Design exercise: your own assistant', P(
 'Pick three channels and five tools for a personal assistant. For each tool, decide allow, ask or deny for (a) you, (b) a paired family member, (c) text inside a forwarded message. Then decide what is stored locally, what goes to the model provider and what you log. Compare your answer with the gateway rules above and with ' + L('agent-identity-permissions', 'agent identity and permissions') + '.'))

sec('sources', 'Sources', P(A('https://github.com/openclaw/openclaw', 'OpenClaw repository and README') + ' · ' + A('https://arxiv.org/abs/2604.05589', 'Gruber and Hilgert: Foundations for Investigations of Agentic AI Systems from the Forensic Analysis of OpenClaw (arXiv 2604.05589)') + '. Script: <code>data/code/design-openclaw/openclaw_toy.py</code>.'))
sec('fails', 'How it fails, and what to watch', P(
 'For any personal agent of this kind, the realistic failures are the ones from our ' + L('agent-failures-injection', 'failures series') + ': a forwarded email or shared document carrying instructions; a skill from a shared hub that does more than it says (a supply-chain risk); a tool that runs on the host instead of a sandbox; and an assistant reachable from a channel the owner forgot about. The defences are the ones in the README and our toy: pairing, a per-session tool policy, approvals for irreversible actions, sandboxing, and reviewing which skills are installed.',
 'There is also an honest privacy trade-off: running locally keeps state and memory on your machine, but prompts still go to whichever model provider you choose, unless you run a local model.'))
