# In-page slide decks for North Star Engagements (exec'd by gen.py).
# A deck = the slides a party in the story would really present (consultant to steering committee,
# finance lead to CFO, ...). Slides are HTML (sharp, searchable, readable aloud), 16:9, with arrows,
# swipe, keyboard, a counter, full screen and speaker notes. Every deck carries a "Scenario deck" footer.
#
#   DECK(id, title, presenter, audience, when, slides)
#   slide = {'t': title, 'k': kind, 'c': content, 'n': speaker notes, 'tag': optional '🔶' / '⚠️' note}
#   kinds: 'title' (c = subtitle), 'bullets' (c = [str]), 'kpis' (c = [(big, label)]), 'table' (c = (head, rows)),
#          'bars' (c = [(label, value, max, text)]), 'two' (c = (left_title, [str], right_title, [str])), 'quote' (c = (text, who))
import html as _html
_E = _html.escape

DECK_CSS = '''<style>
.dk{margin:22px 0 26px;border:1px solid #d0d7de;border-radius:14px;background:#f8fafc;padding:10px 10px 8px}
.dk-cap{display:flex;flex-wrap:wrap;gap:6px 12px;align-items:baseline;padding:2px 6px 8px;font-size:.88rem;color:#475569}
.dk-cap b{color:#0f172a;font-size:.98rem}.dk-cap .who{font-family:ui-monospace,monospace;font-size:.78rem;background:#eef2ff;color:#3730a3;border-radius:6px;padding:2px 8px}
.dk-stage{position:relative;aspect-ratio:16/9;background:#fff;border:1px solid #cbd5e1;border-radius:10px;overflow:hidden;box-shadow:0 6px 20px rgba(15,23,42,.08)}
.dk-s{position:absolute;inset:0;display:none;flex-direction:column;padding:4.2% 5% 7%;box-sizing:border-box;font-size:clamp(9px,1.55vw,17px);color:#0f172a}
.dk-s.on{display:flex;animation:dkin .35s ease-out}
@keyframes dkin{from{opacity:0;transform:translateX(12px)}}
.dk-s h4{margin:0 0 .7em;font:800 1.55em/1.15 Inter,system-ui,sans-serif;color:#0f172a;border-left:.25em solid var(--dc,#1d4ed8);padding-left:.5em}
.dk-s.title{justify-content:center;background:linear-gradient(135deg,#eff6ff,#fff 60%)}.dk-s.title h4{font-size:2.3em;border:0;padding:0}
.dk-s.title p{font-size:1.15em;color:#475569;margin:.3em 0 0}
.dk-s ul{margin:0;padding-left:1.2em;line-height:1.45}.dk-s li{margin:.25em 0}
.dk-kpi{display:grid;grid-template-columns:repeat(auto-fit,minmax(0,1fr));gap:.8em;margin-top:.4em}
.dk-kpi div{background:#f1f5f9;border-radius:.6em;padding:.7em .8em}.dk-kpi b{display:block;font:800 1.9em/1.05 Inter,system-ui;color:var(--dc,#1d4ed8)}.dk-kpi span{font-size:.85em;color:#334155}
.dk-s table{border-collapse:collapse;width:100%;font-size:.86em}.dk-s th{background:#f1f5f9;text-align:left}.dk-s th,.dk-s td{border-bottom:1px solid #e2e8f0;padding:.32em .5em;vertical-align:top}
.dk-bar{display:grid;grid-template-columns:34% 1fr;gap:.25em .7em;align-items:center;font-size:.9em}.dk-bar i{display:block;height:1.1em;border-radius:.3em;background:var(--dc,#1d4ed8)}
.dk-bar em{font-style:normal;font-size:.85em;color:#475569;margin-left:.4em}
.dk-two{display:grid;grid-template-columns:1fr 1fr;gap:1.2em}.dk-two h5{margin:0 0 .3em;font-size:1em}
.dk-q{font:600 1.35em/1.35 Inter,system-ui;color:#1e293b;margin:auto 0}.dk-q small{display:block;font-size:.65em;color:#64748b;margin-top:.6em}
.dk-tag{position:absolute;right:4%;top:3.5%;font-size:.72em;background:#fffbeb;color:#92400e;border:1px solid #fcd34d;border-radius:.4em;padding:.15em .5em;max-width:40%}
.dk-foot{position:absolute;left:5%;right:5%;bottom:2.6%;display:flex;justify-content:space-between;font-size:.62em;color:#94a3b8;border-top:1px solid #e2e8f0;padding-top:.4em}
.dk-ctl{display:flex;align-items:center;gap:8px;padding:8px 4px 2px;flex-wrap:wrap}
.dk-ctl button{border:1px solid #cbd5e1;background:#fff;border-radius:8px;padding:5px 12px;font:700 .85rem system-ui;cursor:pointer}
.dk-ctl button:hover{background:#e2e8f0}.dk-n{font:600 .82rem ui-monospace,monospace;color:#475569;min-width:52px;text-align:center}
.dk-dots{display:flex;gap:4px;margin-left:4px}.dk-dots i{width:7px;height:7px;border-radius:50%;background:#cbd5e1}.dk-dots i.on{background:#1d4ed8}
.dk-sp{margin-left:auto}
.dk-notes{display:none;margin:8px 4px 2px;background:#fff;border:1px dashed #cbd5e1;border-radius:8px;padding:8px 12px;font-size:.92rem;color:#334155}
.dk.notes .dk-notes{display:block}
.dk:fullscreen{background:#0f172a;display:flex;flex-direction:column;justify-content:center;padding:2vh 3vw}.dk:fullscreen .dk-cap,.dk:fullscreen .dk-notes{color:#e2e8f0}
.dk:fullscreen .dk-stage{max-height:86vh;margin:0 auto;width:min(100%,153vh)}.dk:fullscreen .dk-s{font-size:min(2.1vw,3.6vh)}
@media (max-width:600px){.dk-two{grid-template-columns:1fr}.dk-sp{margin-left:0}.dk-stage{aspect-ratio:auto;min-height:240px}.dk-s{position:relative;inset:auto;font-size:13px;padding:16px 14px 40px}.dk-s.title{min-height:240px}.dk-kpi{grid-template-columns:1fr 1fr}.dk-bar{grid-template-columns:30% 1fr}}
.dk-bar em{white-space:nowrap}
@media (prefers-reduced-motion:reduce){.dk-s.on{animation:none}}
</style>'''

DECK_JS = '''<script>
(function(){
  document.querySelectorAll('.dk').forEach(function(dk){
    var s = dk.querySelectorAll('.dk-s'), notes = dk.querySelectorAll('.dk-nt'), i = 0, n = s.length,
        cnt = dk.querySelector('.dk-n'), dots = dk.querySelectorAll('.dk-dots i'), nb = dk.querySelector('.dk-notes');
    function go(k){ i = Math.max(0, Math.min(n - 1, k)); s.forEach(function(x, j){ x.classList.toggle('on', j === i); });
      dots.forEach(function(x, j){ x.classList.toggle('on', j === i); }); cnt.textContent = (i + 1) + ' / ' + n; nb.innerHTML = notes[i] ? notes[i].innerHTML : ''; }
    dk.querySelector('.dk-prev').addEventListener('click', function(){ go(i - 1); });
    dk.querySelector('.dk-next').addEventListener('click', function(){ go(i + 1); });
    dk.querySelector('.dk-nbtn').addEventListener('click', function(){ dk.classList.toggle('notes'); this.setAttribute('aria-pressed', dk.classList.contains('notes')); });
    dk.querySelector('.dk-fs').addEventListener('click', function(){ if (document.fullscreenElement) document.exitFullscreen(); else if (dk.requestFullscreen) dk.requestFullscreen(); });
    dk.addEventListener('keydown', function(e){ if (e.key === 'ArrowRight' || e.key === 'PageDown'){ go(i + 1); e.preventDefault(); } if (e.key === 'ArrowLeft' || e.key === 'PageUp'){ go(i - 1); e.preventDefault(); } });
    var x0 = null, st = dk.querySelector('.dk-stage');
    st.addEventListener('touchstart', function(e){ x0 = e.touches[0].clientX; }, {passive: true});
    st.addEventListener('touchend', function(e){ if (x0 === null) return; var dx = e.changedTouches[0].clientX - x0; if (Math.abs(dx) > 40) go(i + (dx < 0 ? 1 : -1)); x0 = null; });
    go(0);
  });
})();
</script>'''

def _slide(sl, k, n, title, color):
    kind, c = sl.get('k', 'bullets'), sl.get('c')
    body = ''
    if kind == 'title':
        body = f'<p>{c}</p>'
    elif kind == 'bullets':
        body = '<ul>' + ''.join(f'<li>{x}</li>' for x in c) + '</ul>'
    elif kind == 'kpis':
        body = '<div class="dk-kpi">' + ''.join(f'<div><b>{a}</b><span>{b}</span></div>' for a, b in c) + '</div>'
    elif kind == 'table':
        hd, rows = c
        body = '<table><tr>' + ''.join(f'<th>{h}</th>' for h in hd) + '</tr>' + ''.join('<tr>' + ''.join(f'<td>{x}</td>' for x in r) + '</tr>' for r in rows) + '</table>'
    elif kind == 'bars':
        body = '<div class="dk-bar">' + ''.join(f'<span>{lab}</span><span style="display:flex;align-items:center"><i style="width:{max(2, 100 * v / mx):.0f}%"></i><em>{txt}</em></span>' for lab, v, mx, txt in c) + '</div>'
    elif kind == 'two':
        lt, la, rt, ra = c
        body = f'<div class="dk-two"><div><h5>{lt}</h5><ul>' + ''.join(f'<li>{x}</li>' for x in la) + f'</ul></div><div><h5>{rt}</h5><ul>' + ''.join(f'<li>{x}</li>' for x in ra) + '</ul></div></div>'
    elif kind == 'quote':
        q, who = c
        body = f'<p class="dk-q">“{q}”<small>{who}</small></p>'
    tag = f'<span class="dk-tag">{sl["tag"]}</span>' if sl.get('tag') else ''
    cls = 'dk-s title' if kind == 'title' else 'dk-s'
    return (f'<section class="{cls}" style="--dc:{color}" aria-roledescription="slide" aria-label="Slide {k} of {n}">{tag}<h4>{sl["t"]}</h4>{body}'
            f'<div class="dk-foot"><span>{_E(title)}</span><span>Scenario deck · fictional client · {k}/{n}</span></div></section>')

def DECK(did, title, presenter, audience, when, slides, color='#1d4ed8'):
    n = len(slides)
    ss = ''.join(_slide(sl, k + 1, n, title, color) for k, sl in enumerate(slides))
    notes = ''.join(f'<div class="dk-nt" hidden><b>Speaker notes:</b> {sl.get("n", "")}</div>' for sl in slides)
    dots = ''.join('<i></i>' for _ in slides)
    return (f'<div class="dk" id="{did}" tabindex="0" aria-label="Slide deck: {_E(title)}"><div class="dk-cap"><b>🖥️ {_E(title)}</b><span class="who">{_E(presenter)} → {_E(audience)}</span><span>{_E(when)}</span></div>'
            f'<div class="dk-stage">{ss}</div>{notes}<div class="dk-ctl"><button type="button" class="dk-prev" aria-label="Previous slide">‹</button><span class="dk-n"></span>'
            f'<button type="button" class="dk-next" aria-label="Next slide">›</button><span class="dk-dots">{dots}</span><span class="dk-sp"></span>'
            f'<button type="button" class="dk-nbtn" aria-pressed="false">🗒 Speaker notes</button><button type="button" class="dk-fs">⛶ Full screen</button></div><div class="dk-notes"></div></div>')
