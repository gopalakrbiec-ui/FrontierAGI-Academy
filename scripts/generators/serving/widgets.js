(function(){
  var KEY='srv-predictions', st={};
  try{ st=JSON.parse(localStorage.getItem(KEY)||'{}'); }catch(e){}
  function save(){ try{ localStorage.setItem(KEY, JSON.stringify(st)); }catch(e){} }
  var all=document.querySelectorAll('.pr');
  function prog(){ var ok=0; all.forEach(function(p){ if(st[p.dataset.id]===1) ok++; });
    document.querySelectorAll('.pr-prog').forEach(function(x){ x.textContent='🎯 '+ok+' of '+all.length+' predictions right on this page (kept in this browser)'; }); }
  all.forEach(function(p){
    var bs=p.querySelectorAll('.pr-o button'), right=+p.dataset.right, r=p.querySelector('.pr-r');
    function show(i){ bs.forEach(function(b,j){ b.disabled=true; if(j===right) b.classList.add('ok'); else if(j===i) b.classList.add('no'); }); r.hidden=false; }
    if(p.dataset.id in st) show(st[p.dataset.id]===1?right:-1);
    bs.forEach(function(b,i){ b.addEventListener('click',function(){ st[p.dataset.id]=(i===right)?1:0; save(); show(i); prog(); }); });
  });
  prog();
  document.querySelectorAll('.tr').forEach(function(t){var li=t.querySelectorAll('.tr-l li'),i=0,n=li.length,tm=null,pb=t.querySelector('.tr-play');
    function go(k){i=Math.max(0,Math.min(n-1,k));li.forEach(function(x,j){x.classList.toggle('on',j===i);x.classList.toggle('done',j<i);});t.querySelector('.tr-n').textContent='step '+(i+1)+' / '+n;}
    function stop(){clearInterval(tm);tm=null;pb.textContent='▶ Play';}
    pb.addEventListener('click',function(){if(tm){stop();return;}if(i>=n-1)go(0);pb.textContent='⏸ Pause';tm=setInterval(function(){if(i>=n-1){stop();return;}go(i+1);},2400);});
    t.querySelector('.tr-prev').addEventListener('click',function(){stop();go(i-1);});t.querySelector('.tr-next').addEventListener('click',function(){stop();go(i+1);});
    li.forEach(function(x,j){x.addEventListener('click',function(){stop();go(j);});});go(0);});
})();
