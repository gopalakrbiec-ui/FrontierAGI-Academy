# Animated hop-by-hop trace for "how it is built" parts (exec'd by gen.py): TRACE(id, hops) + TRACE_CSS + TRACE_JS
def TRACE(did, hops):
    items = ''.join(f'<li data-k="{k}"><span class="tr-i">{e}</span><b>{t}</b><span class="tr-t">{tm}</span><p>{d}</p></li>' for k, (e, t, d, tm) in enumerate(hops))
    return (f'<div class="tr" id="{did}"><div class="tr-ctl"><button type="button" class="tr-play">▶ Play the trace</button>'
            f'<button type="button" class="tr-prev">‹</button><button type="button" class="tr-next">›</button><span class="tr-n"></span></div>'
            f'<ol class="tr-l">{items}</ol></div>')

TRACE_CSS = '''<style>
.tr{border:1px solid #d0d7de;border-radius:14px;background:#f8fafc;padding:10px 12px;margin:18px 0}
.tr-ctl{display:flex;gap:8px;align-items:center;margin-bottom:8px}.tr-ctl button{border:1px solid #cbd5e1;background:#fff;border-radius:8px;padding:5px 12px;font:700 .85rem system-ui;cursor:pointer}
.tr-n{font:600 .82rem ui-monospace,monospace;color:#475569}
.tr-l{list-style:none;margin:0;padding:0;position:relative}.tr-l:before{content:"";position:absolute;left:17px;top:8px;bottom:8px;width:2px;background:#cbd5e1}
.tr-l li{position:relative;padding:6px 8px 6px 44px;border-radius:10px;transition:background .3s,opacity .3s;opacity:.55;cursor:pointer}
.tr-l li .tr-i{position:absolute;left:4px;top:6px;width:28px;height:28px;border-radius:50%;background:#fff;border:2px solid #cbd5e1;display:flex;align-items:center;justify-content:center;font-size:.9rem}
.tr-l li b{font-size:.95rem}.tr-t{margin-left:8px;font:600 .75rem ui-monospace,monospace;color:#64748b}.tr-l li p{margin:2px 0 0;font-size:.9rem;display:none}
.tr-l li.done{opacity:.85}.tr-l li.done .tr-i{border-color:#16a34a}
.tr-l li.on{opacity:1;background:#fff;box-shadow:0 2px 10px rgba(15,23,42,.08)}.tr-l li.on .tr-i{border-color:#1d4ed8;background:#eff6ff}.tr-l li.on p{display:block}
@media (prefers-reduced-motion:reduce){.tr-l li{transition:none}}
</style>'''
TRACE_JS = '''<script>
(function(){document.querySelectorAll('.tr').forEach(function(t){var li=t.querySelectorAll('.tr-l li'),i=0,n=li.length,tm=null,pb=t.querySelector('.tr-play');
function go(k){i=Math.max(0,Math.min(n-1,k));li.forEach(function(x,j){x.classList.toggle('on',j===i);x.classList.toggle('done',j<i);});t.querySelector('.tr-n').textContent='hop '+(i+1)+' / '+n;}
function stop(){clearInterval(tm);tm=null;pb.textContent='▶ Play the trace';}
pb.addEventListener('click',function(){if(tm){stop();return;}if(i>=n-1)go(0);pb.textContent='⏸ Pause';tm=setInterval(function(){if(i>=n-1){stop();return;}go(i+1);},2200);});
t.querySelector('.tr-prev').addEventListener('click',function(){stop();go(i-1);});t.querySelector('.tr-next').addEventListener('click',function(){stop();go(i+1);});
li.forEach(function(x,j){x.addEventListener('click',function(){stop();go(j);});});go(0);});})();
</script>'''

