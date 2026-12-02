"""Builds blog/decision-models-explained.html (head/tail from computer-use-labs.html)."""
import os, re
R = os.path.join(os.path.dirname(__file__), '..', '..', '..')
src = open(os.path.join(R, 'blog/computer-use-labs.html'), encoding='utf-8').read()
TITLE = 'Decision Models: AI That Picks an Answer Instead of Writing One'
head = src[:src.index('<main')]
head = re.sub(r'<title>.*?</title>', f'<title>{TITLE} — FrontierAGI Academy</title>', head, flags=re.S)
tail = src[src.index('</main>'):]
L = lambda h, t: f'<a href="{h}" target="_blank" rel="noopener">{t}</a>'
rows = [
 ('22 Sep 2026', 'vLLM Semantic Router', 'Decision 1.0: six open models, Kai-0.6B to Lux-9B', 'Open weights', L('https://vllm-sr.ai/blog/decision-models/', 'vLLM-SR blog')),
 ('5–15 Oct 2026', 'Liquid AI', 'd1 (with vision), open d1 edge models, d1-ultra', 'API + open edge models', L('https://www.liquid.ai/blog/d1-decision-model', 'Liquid blog')),
 ('15 Sep 2026', 'TypeSafe AI', 'Jev, a “System One” decision model, early access', 'API', L('https://typesafe.ai/blog/introducing-system-one-models-and-jev', 'TypeSafe blog')),
 ('1–9 Oct 2026', 'Cloudflare', 'Clef (27B), Clef-flash (9B), then Clef-omni with audio and video', 'Open weights (Apache 2.0) + Workers AI', L('https://developers.cloudflare.com/changelog/post/2026-10-01-clef-workers-ai/', 'Cloudflare changelog')),
 ('Oct 2026', 'OpenAI', 'Decisions API on GPT-6 Luna: public beta, then generally available', 'API', L('https://openai.com/index/decisions-api/', 'OpenAI')),
 ('Oct 2026', 'Microsoft', 'Microsoft-Decision-1 in Foundry, post-trained from Qwen3.5-9B', 'API', L('https://techcommunity.microsoft.com/blog/azure-ai-foundry-blog/introducing-microsoft-decision-1-in-microsoft-foundry-for-decision-and-classific/4562742', 'Microsoft')),
 ('Nov 2026', 'Google', 'Gemini Decisions API on Gemini Decision 1', 'API (AI Studio)', L('https://blog.google/innovation-and-ai/technology/developers-tools/gemini-decisions-api/', 'Google blog')),
 ('16 Nov 2026', 'Liquid AI', 'd1.2 and d1.2-ultra: audio input, five new tasks', 'API', L('https://www.liquid.ai/blog/d1-2', 'Liquid blog')),
 ('17 Nov 2026', 'Microsoft', 'Microsoft-Decision-1.1 GA: Gemma 4 26B A4B base, image input', 'API', L('https://blogs.microsoft.com/blog/2026/11/17/ignite-2026-building-the-frontier-ecosystem/', 'Microsoft blog')),
 ('12 Nov 2026', 'Perplexity', 'Decider v1.3 and flash-v1.3, with a “locate” span feature', 'Open weights + API', L('https://community.perplexity.ai/t/were-rolling-out-pplx-decider-v1-3-and-pplx-decider-flash-v1-3-the-latest-version-of-our-open-weight-decision-models/6606', 'Perplexity forum')),
 ('19 Nov 2026', 'Research paper', 'GLiDE: open decision models, 0.4B to 27B', 'Open (paper)', L('https://arxiv.org/abs/2611.26509', 'arXiv 2611.26509')),
]
tbl = '<div style="overflow-x:auto;max-width:100%"><table class="wr-table"><thead><tr><th>When</th><th>Who</th><th>What</th><th>Access</th><th>Source</th></tr></thead><tbody>' + ''.join('<tr>' + ''.join(f'<td>{c}</td>' for c in r) + '</tr>' for r in rows) + '</tbody></table></div>'
main = f'''<main style="padding-top: 94px;">
  <div class="blog-post-wrap">
    <div class="blog-breadcrumb"><a href="../index.html">Home</a><span>›</span><a href="../pages/blog.html">Blog</a><span>›</span><span>Decision Models</span></div>
    <div class="wr-hero cs-hero">
      <span class="wr-badge">Models in depth · Explainer</span>
      <h1>{TITLE}</h1>
      <p>Since September 2026 a new kind of model has appeared next to the chatbots: one that does not write text at all. You give it an input and a fixed list of possible answers, and it returns a probability for each. Here is what these decision models are, who ships them, and when one is the right tool.</p>
    </div>
    <div class="blog-meta-row">
      <div class="blog-author-chip"><div class="blog-author-avatar">FL</div><div><div class="blog-author-name">FrontierAGI Team</div><div class="blog-post-date">December 2, 2026 · 6 min read</div></div></div>
    </div>
    <div class="wr-box wr-caveat"><b class="l">⚠️ How to read this (as of 2 Dec 2026)</b>Launch details come from each company's own post, linked below. Speed, accuracy and price figures are the companies' claims, not our measurements. We leave benchmark rankings out: the decision leaderboards are only a few weeks old and their versions keep changing.</div>
    <div class="wr-section-nav"><a href="#what">What a decision model is</a><a href="#why">Why not just ask a chatbot?</a><a href="#who">Who ships them</a><a href="#use">Where they fit</a><a href="#limits">Limits</a><a href="#map">On the map</a></div>
<h2 id="what" class="wr-sec">1. What a decision model is</h2>
<p>A chat model writes its answer one token at a time. A decision model is given the answer options up front, such as <i>yes / no</i>, <i>refund / replace / escalate</i>, or a 1–5 rubric score, and scores every option in one forward pass. What comes back is not prose but a probability per option, so your code can read the top choice and how sure the model is.</p>
<p>Google's announcement describes exactly this shape: yes/no checks, multiple choice and ordered rubric scores, each answer with a confidence value, and up to 1,000 questions over one shared input in a single call. Microsoft describes Microsoft-Decision-1 the same way: given a fixed set of options, it returns a calibrated probability for each.</p>
<h2 id="why" class="wr-sec">2. Why not just ask a chatbot?</h2>
<p>You can, and many teams do: "Answer only YES or NO." Decision models change three things.</p>
<ul class="mo-pts"><li><b>Speed.</b> No text is generated, so there is no long output to wait for. OpenAI's docs say a decision request can carry up to 400 questions about one input; press reports quote OpenAI as saying it is up to 10× faster than asking the same model through its normal API ⚠️.</li><li><b>Price.</b> Output is free because there is none to bill: Google lists $0.10 per million input tokens and $0 for output; Microsoft lists $0.042 per million input tokens for Microsoft-Decision-1 (company figures).</li><li><b>A usable confidence.</b> The probabilities are trained to be <i>calibrated</i>: when the model says 80%, it should be right about 80% of the time. That lets software send low-confidence cases to a human or a bigger model instead of guessing.</li></ul>
<p><b>Our reading:</b> the third point matters most. A chatbot's "YES" carries no reliable measure of doubt; a calibrated score turns a model into something you can put a threshold on.</p>
<h2 id="who" class="wr-sec">3. Who ships them</h2>
<p>The category is unusual: open projects and smaller labs moved first, and the big labs followed within weeks.</p>
{tbl}
<p>Two of the lab models are built on open bases: Microsoft says Decision-1 was post-trained from Qwen3.5-9B and Decision-1.1 from Gemma 4 26B A4B. Research is moving just as fast; for example the "Large Decision Models" paper ({L('https://arxiv.org/abs/2610.15501', 'arXiv 2610.15501')}) proposes training recipes and a benchmark.</p>
<h2 id="use" class="wr-sec">4. Where they fit</h2>
<ul class="mo-pts"><li><b>Routing.</b> Which model, tool or team should handle this request? Microsoft says Decision-1.1 powers the automatic effort setting in one of its products (company claim).</li><li><b>Guardrails and agent checks.</b> "Is this tool call allowed?", "Did the agent finish the task?" asked hundreds of times per run.</li><li><b>Labelling and triage.</b> Sorting tickets, feedback, documents or incidents into fixed categories.</li><li><b>Judging.</b> Scoring answers against a rubric when you need many cheap, consistent scores.</li></ul>
<p>The pattern in each case: the set of possible answers is known in advance, and you need the answer fast, cheaply and many times.</p>
<h2 id="limits" class="wr-sec">5. Limits</h2>
<ul class="mo-pts"><li>They cannot explain, write or plan. If the answer is not in your option list, the model cannot give it.</li><li>Calibration is measured on the vendors' test sets; check it on your own data before trusting a threshold.</li><li>The APIs are new: several are labelled beta or preview, and request formats differ between providers.</li></ul>
<h2 id="map" class="wr-sec">6. On the Model Release Map</h2>
<p>We added a ⚖️ Decision models lane (updated 2 Dec 2026 with TypeSafe, Cloudflare and Perplexity) to the {'<a href="../pages/model-releases.html">Model Release Map</a>'}, with every release above and its source. We will add a decision benchmark view once the leaderboards settle.</p>
  </div>
'''
open(os.path.join(R, 'blog/decision-models-explained.html'), 'w', encoding='utf-8').write(head + main + tail)
