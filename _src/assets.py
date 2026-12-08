CSS = r"""
:root{color-scheme:dark;--bg:#04080c;--panel:#0a1418;--line:#1d3b3f;--ink:#e8f1f2;--mut:#7fa3a6;--mut2:#a9c8ca;--acc:#19d3a3;--bad:#ff7b72;--warn:#e3b341;--ok:#7ee0a0}
*{box-sizing:border-box}
html{-webkit-text-size-adjust:100%}
body{margin:0;background:radial-gradient(ellipse at top,#0b1d22 0,#04080c 55%) fixed;background-color:var(--bg);color:var(--ink);font-family:Inter,system-ui,-apple-system,"Segoe UI",sans-serif;line-height:1.55;min-height:100vh}
a{color:#4fd8b4}
.top{display:flex;justify-content:space-between;align-items:center;gap:12px;padding:14px 20px;border-bottom:1px solid #12282b;max-width:980px;margin:0 auto}
.top a{text-decoration:none}
.brand{font-weight:700;color:var(--ink);letter-spacing:.2px}
.brand b{color:var(--acc)}
.top nav a{color:var(--mut2);font-size:14px}
.wrap{max-width:980px;margin:0 auto;padding:18px 20px 40px}
.crumb{font-size:13px;color:var(--mut);margin-bottom:6px}
.crumb a{color:var(--mut);text-decoration:none}
.crumb a:hover{text-decoration:underline}
h1{margin:4px 0 8px;font-size:28px;line-height:1.2;font-weight:700;letter-spacing:.2px}
h2{font-size:18px;margin:26px 0 8px;font-weight:650}
h3{font-size:15px;margin:16px 0 4px;color:var(--mut2)}
.lead{color:var(--mut2);margin:0 0 16px;font-size:16px;max-width:760px}
.card{background:linear-gradient(160deg,#0d1a1fcc,#08121acc);border:1px solid var(--line);border-radius:16px;padding:18px;margin:14px 0}
.card h2{margin:0 0 10px;font-size:15px;color:var(--mut2);text-transform:uppercase;letter-spacing:.6px;font-weight:650}
.grid{display:grid;grid-template-columns:repeat(auto-fit,minmax(210px,1fr));gap:12px}
.f{display:flex;flex-direction:column;gap:5px;font-size:14px;color:var(--mut2)}
.f .l{display:flex;justify-content:space-between;gap:8px}
.f .l i{font-style:normal;color:var(--mut);font-size:12px;white-space:nowrap}
.f .l em{font-style:normal;color:#4f7276;font-size:11px;text-transform:uppercase;letter-spacing:.5px}
.f small{color:#5f8185;font-size:12px;line-height:1.35}
input,select{width:100%;font-size:16px;padding:11px 12px;border-radius:10px;border:1px solid #234549;background:#06111699;color:var(--ink);outline:none;font-family:inherit;transition:border-color .15s,box-shadow .15s}
input::placeholder{color:#5f8185}
input:focus,select:focus{border-color:#19d3a3;box-shadow:0 0 0 3px #19d3a326}
select{appearance:none;-webkit-appearance:none;padding-right:30px;background-image:url("data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' width='12' height='8' viewBox='0 0 12 8'%3E%3Cpath d='M1 1l5 5 5-5' fill='none' stroke='%237fa3a6' stroke-width='1.8' stroke-linecap='round'/%3E%3C/svg%3E");background-repeat:no-repeat;background-position:right 10px center}
select option{background:#0a161c;color:var(--ink)}
.combo{display:flex;gap:6px}.combo input{flex:1;min-width:0}.combo select{width:74px;flex:none}
.acts{display:flex;gap:10px;margin-top:14px;flex-wrap:wrap}
.btn{font:inherit;font-size:15px;font-weight:600;padding:10px 16px;border-radius:10px;border:1px solid #2a4f53;background:transparent;color:var(--mut2);cursor:pointer;text-decoration:none;display:inline-block}
.btn.pri{background:linear-gradient(135deg,#14c99a,#1a8fd9);color:#03141a;border:0}
.row{display:flex;justify-content:space-between;align-items:baseline;gap:12px;padding:10px 0;border-bottom:1px solid #12282b;flex-wrap:wrap}
.row:last-child{border-bottom:0}
.row .n{color:var(--mut2);font-size:14px}
.row .n small{display:block;color:#5f8185;font-size:12px}
.row .v{font-size:20px;font-weight:700;text-align:right}
.row .v u{text-decoration:none;font-size:13px;font-weight:500;color:var(--mut);margin-left:5px}
.row.pri .v{font-size:30px;color:#fff}
.chip{display:inline-block;font-size:11px;font-weight:700;padding:2px 8px;border-radius:99px;margin-left:8px;vertical-align:middle;letter-spacing:.3px;text-transform:uppercase}
.chip.ok{background:#12372b;color:var(--ok)}.chip.warn{background:#3a3010;color:var(--warn)}.chip.bad{background:#3d1a18;color:var(--bad)}
.empty{color:var(--mut);margin:0}
#msg{margin:10px 0 0;color:var(--mut2);font-size:14px;line-height:1.5}
#msg:empty{display:none}
.cta{background:linear-gradient(135deg,#0b2a2a,#0a1d2c);border:1px solid #1f5a50;border-radius:16px;padding:18px;margin:16px 0;display:flex;gap:16px;align-items:center;justify-content:space-between;flex-wrap:wrap}
.cta h2{margin:0 0 4px;font-size:18px}
.cta p{margin:0;color:var(--mut2);font-size:14px;max-width:560px}
#ctaDyn{color:#c9efe4;margin-bottom:6px}
#ctaDyn:empty{display:none}
.info p,.info li{color:var(--mut2);font-size:15px}
.info ul{padding-left:20px;margin:6px 0}
.info code,.f code{background:#0b1d22;border:1px solid #16302f;border-radius:6px;padding:1px 6px;font-size:14px;color:#c9efe4}
table{border-collapse:collapse;width:100%;font-size:14px;margin:8px 0}
th,td{text-align:left;padding:7px 10px;border-bottom:1px solid #12282b;color:var(--mut2)}
th{color:var(--ink);font-weight:650}
.tw{overflow-x:auto}
.more{display:flex;flex-wrap:wrap;gap:8px;margin-top:8px}
.more a{border:1px solid #234549;border-radius:99px;padding:6px 12px;font-size:14px;text-decoration:none;color:var(--mut2)}
.more a:hover{border-color:var(--acc);color:#fff}
.disc{font-size:12.5px;color:#5f8185;margin-top:22px}
footer{border-top:1px solid #12282b;text-align:center;color:#4f7276;font-size:12px;padding:18px 20px}
footer a{color:#7fa3a6}
.cards{display:grid;grid-template-columns:repeat(auto-fit,minmax(260px,1fr));gap:12px;margin:14px 0}
.cards a{display:block;background:linear-gradient(160deg,#0d1a1fcc,#08121acc);border:1px solid var(--line);border-radius:14px;padding:16px;text-decoration:none;color:var(--ink)}
.cards a:hover{border-color:var(--acc)}
.cards b{display:block;font-size:16px;margin-bottom:4px}
.cards span{color:var(--mut2);font-size:14px}
.sub .subrow{display:flex;gap:10px;flex-wrap:wrap}.sub input[type=email]{flex:1;min-width:220px;width:auto}
.sub p{margin:0 0 10px;color:var(--mut2);font-size:14px}
#subMsg{margin:10px 0 0;font-size:14px;min-height:1.2em}#subMsg.ok{color:var(--ok)}#subMsg.err{color:var(--bad)}
.hp{position:absolute;left:-9999px;width:1px;height:1px;opacity:0}
@media(max-width:560px){h1{font-size:23px}.row .v{font-size:18px}.row.pri .v{font-size:26px}.wrap{padding:14px 14px 32px}.card{padding:14px}}

/* compact layout */
.top{padding:8px 20px}
.wrap{padding:10px 20px 28px}
.crumb{margin-bottom:2px;font-size:12px}
h1{font-size:24px;margin:2px 0 4px}
.lead{font-size:14px;margin:0 0 10px;line-height:1.45}
.card{padding:12px 14px;margin:10px 0;border-radius:14px}
.card h2{margin:0 0 8px;font-size:13px}
.grid{grid-template-columns:repeat(auto-fit,minmax(125px,1fr));gap:8px 10px;margin-bottom:10px}
.f{gap:3px;font-size:13px;min-width:0}.f .l{align-items:flex-end}
.f small{display:none}
input,select{padding:8px 10px;border-radius:8px}
.acts{margin-top:8px;gap:8px}
.btn{padding:7px 12px;font-size:14px}
.row{padding:6px 0}
.row .v{font-size:18px}.row.pri .v{font-size:24px}
.cta{padding:12px 14px;margin:10px 0;gap:10px}
.cta h2{font-size:16px}
.cta p{font-size:13px}
.two{display:grid;grid-template-columns:1fr;gap:0 14px;align-items:start}
@media(min-width:880px){.two{grid-template-columns:1.15fr 1fr}.two>.card:last-child{position:sticky;top:8px}}
.info details{border-bottom:1px solid #12282b}
.info summary{cursor:pointer;padding:9px 0;font-weight:650;font-size:15px;list-style:none;display:flex;justify-content:space-between}
.info summary::after{content:'+';color:var(--mut)}
.info details[open] summary::after{content:'\u2212'}
.info details>*:not(summary){margin-top:0}
.info h2{margin:14px 0 6px;font-size:15px}
.sub{padding:10px 14px}.sub h2{margin-bottom:4px}.sub p{margin:0 0 6px;font-size:13px}
.disc{margin-top:12px}
@media(max-width:560px){h1{font-size:21px}.wrap{padding:8px 12px 24px}.card{padding:10px 12px}.grid{grid-template-columns:repeat(2,minmax(0,1fr))}.f .l em{display:none}.f .l{flex-wrap:wrap;gap:0 6px}.combo select{width:62px}.top nav{display:none}}

/* visual polish + alignment */
body{background:radial-gradient(ellipse 80% 40% at 50% -5%,#0f3a3c 0,transparent 70%),radial-gradient(ellipse at bottom right,#0a1d33 0,transparent 60%) fixed,#04080c}
h1{background:linear-gradient(90deg,#fff,#9fe9d3);-webkit-background-clip:text;background-clip:text;color:transparent}
.card{position:relative;background:linear-gradient(160deg,#0f1f26e6,#09141bf2);border:1px solid #1f4448;box-shadow:0 8px 28px -14px #000,inset 0 1px 0 #ffffff0a}
.card h2{display:flex;align-items:center;gap:8px;color:var(--mut2)}
.card h2::before{content:'';width:4px;height:14px;border-radius:2px;background:linear-gradient(180deg,#19d3a3,#1a8fd9)}
.sub h2::before{display:none}
.grid{align-items:stretch}
.f{display:grid;grid-template-rows:1fr auto;gap:5px}
.f .l{display:block;align-self:end;font-size:12.5px;font-weight:600;line-height:1.25;color:var(--mut2);letter-spacing:.2px}
.inp{position:relative;display:block}
.inp i{position:absolute;right:11px;top:50%;transform:translateY(-50%);font-style:normal;font-size:12px;color:var(--mut);pointer-events:none;background:#0a161c;padding-left:4px}
input,select{background-color:#050e13;border-color:#25494d;height:42px;padding-top:0;padding-bottom:0}
.combo{align-items:stretch}
.row{padding:9px 12px;margin:0 -12px;border-radius:10px;border-bottom:0}
.row:nth-child(even){background:#ffffff06}
.row.pri{background:linear-gradient(135deg,#0f3b34,#0c2b3d);border:1px solid #1f6a5a;margin:0 0 6px;padding:12px 14px}
.row.pri .v{background:linear-gradient(90deg,#fff,#7cf0cf);-webkit-background-clip:text;background-clip:text;color:transparent}
.chip{box-shadow:0 0 0 1px #ffffff12 inset}
.btn.pri{box-shadow:0 6px 18px -8px #19d3a3}
.btn:hover{border-color:var(--acc);color:#fff}
.cta{background:linear-gradient(135deg,#0d3a35,#0a2438);border-color:#23806a}
.top{border-bottom-color:#1a3a3d}.brand{font-size:17px}
@media(max-width:560px){.f .l{font-size:12px}.inp i{font-size:11px}}
.row{flex-wrap:nowrap;align-items:center}
.row .n{flex:1;min-width:0}
.row .v{white-space:nowrap;flex:none}
@media(max-width:560px){.row .n{font-size:13px}.row .v{font-size:17px}.row.pri .v{font-size:23px}.row .v u{font-size:11px}}
.top nav a+a{margin-left:18px}
"""

JS = r"""
(function(){
'use strict';
var Calc=window.Calc={};
var $=function(s){return document.querySelector(s)};
var $$=function(s){return Array.prototype.slice.call(document.querySelectorAll(s))};
var isNum=function(x){return typeof x==='number'&&isFinite(x)};
Calc.isNum=isNum;
var SB='https://sdvxlrqszkbnkhwunqxu.supabase.co',KEY='sb_publishable_3C5mEBZhaQUIoxirgioqEg_phDH4_3R';
function rpc(fn,body,keep){return fetch(SB+'/rest/v1/rpc/'+fn,{method:'POST',headers:{'apikey':KEY,'Content-Type':'application/json'},body:JSON.stringify(body),keepalive:!!keep})}
var slug=(location.pathname.match(/^\/calculators\/([^\/]+)\//)||[])[1]||(/^\/calculators\/?$/.test(location.pathname)?'hub':'');
var live=/(^|\.)pfhemodynamics\.com$/.test(location.hostname)||window.CALC_TRACK_ANYWHERE;
/* anonymous usage counts only: event, page, referrer host. No cookies, no IDs, never the values entered. */
function track(ev,meta){
  try{
    if(!live||!slug||navigator.doNotTrack==='1'||localStorage.getItem('hs_notrack')==='1')return;
    var ref='';try{ref=document.referrer?new URL(document.referrer).hostname:''}catch(e){}
    if(ref===location.hostname)ref='';
    rpc('calc_event',{p_ev:ev,p_page:slug,p_ref:ref,p_meta:meta||null},true).catch(function(){});
  }catch(e){}
}
Calc.track=track;
track('view');
(function(){
  var form=$('#sub');if(!form)return;
  var msg=$('#subMsg'),btn=form.querySelector('button'),busy=false;
  form.addEventListener('submit',function(e){
    e.preventDefault();if(busy)return;
    var em=$('#subEmail').value.trim();
    if(!em){msg.className='err';msg.textContent='Enter your email address.';return}
    busy=true;btn.disabled=true;msg.className='';msg.textContent='Sending\u2026';
    rpc('calc_subscribe',{p_email:em,p_source:slug,p_hp:$('#subHp').value},false).then(function(r){
      return r.json().catch(function(){return{}}).then(function(j){
        if(r.ok){msg.className='ok';msg.textContent='Thanks, you are on the list.';$('#subEmail').value='';}
        else{msg.className='err';msg.textContent=(j&&j.message)||'Something went wrong. Please try again.'}
      });
    }).catch(function(){msg.className='err';msg.textContent='Could not reach the server. Please try again.'}).then(function(){busy=false;btn.disabled=false});
  });
})();
(function(){var sb=$('#simBtn');if(sb)sb.addEventListener('click',function(){track('cta',{sim:sb.href.indexOf('sim=1')>-1})})})();
function esc(s){return String(s).replace(/&/g,'&amp;').replace(/</g,'&lt;').replace(/>/g,'&gt;')}
function fx(x,d){return isNum(x)?x.toFixed(d==null?1:d):'—'}
Calc.bsa=function(ht,wt){return(isNum(ht)&&isNum(wt)&&ht>0&&wt>0)?Math.sqrt(ht*wt/3600):NaN};
Calc.body=function(v){
  var ht=v.ht,wt=v.wt;
  if(isNum(ht)&&v.htu==='in')ht*=2.54;
  if(isNum(wt)&&v.wtu==='lb')wt/=2.20462;
  return{ht:ht,wt:wt,bsa:Calc.bsa(ht,wt)};
};
Calc.read=function(){
  var v={};
  $$('[data-k]').forEach(function(el){
    var k=el.getAttribute('data-k');
    if(el.tagName==='SELECT'){v[k]=el.value}
    else{var s=el.value.trim();v[k]=s===''?NaN:parseFloat(s)}
  });
  return v;
};
function normTxt(r){
  if(r.normTxt)return r.normTxt;
  var g=r.range;if(!g)return'';
  if(g[0]!=null&&g[1]!=null)return g[0]+'–'+g[1];
  if(g[1]!=null)return'≤ '+g[1];
  if(g[0]!=null)return'≥ '+g[0];
  return'';
}
function chip(r){
  if(r.flag)return'<span class="chip '+r.flag.c+'">'+esc(r.flag.t)+'</span>';
  var g=r.range;if(!g||!isNum(r.val))return'';
  if(g[0]!=null&&r.val<g[0])return'<span class="chip warn">Low</span>';
  if(g[1]!=null&&r.val>g[1])return'<span class="chip warn">High</span>';
  return'<span class="chip ok">Normal</span>';
}
Calc.init=function(cfg){
  var out=$('#out'),msg=$('#msg'),cta=$('#ctaDyn'),timer=null,last=null,used=false;
  function render(){
    var v=Calc.read(),r=cfg.compute(v)||{};
    last=r;
    if(!r.rows||!r.rows.length){
      out.innerHTML='<p class="empty">'+esc(r.need||'Enter the values above to see results.')+'</p>';
      msg.innerHTML='';cta.textContent='';simLink(null);return;
    }
    if(!used){used=true;track('use')}
    var h='';
    r.rows.forEach(function(x){
      var nt=normTxt(x);
      h+='<div class="row'+(x.primary?' pri':'')+'"><div class="n">'+esc(x.label)+(nt?'<small>normal '+esc(nt)+'</small>':'')+(x.sub?'<small>'+esc(x.sub)+'</small>':'')+'</div>'
        +'<div class="v">'+fx(x.val,x.dec)+(x.unit?'<u>'+esc(x.unit)+'</u>':'')+chip(x)+'</div></div>';
    });
    out.innerHTML=h;
    msg.innerHTML=r.msg||'';
    cta.textContent=r.cta||'';
    simLink(r);
    sync();
  }
  function simLink(r){
    var sb=$('#simBtn');if(!sb)return;
    var s=(r&&r.sim)||{},q=[];
    Object.keys(s).forEach(function(k){if(isNum(s[k]))q.push(k+'='+(Math.round(s[k]*100)/100))});
    sb.href=sb.getAttribute('data-href')+(q.length?'&sim=1&'+q.join('&'):'');
  }
  function sync(){
    clearTimeout(timer);
    timer=setTimeout(function(){
      try{
        var p=new URLSearchParams();
        $$('[data-k]').forEach(function(el){
          var k=el.getAttribute('data-k');
          if(el.tagName==='SELECT'){var o=el.options[el.selectedIndex];if(o&&!o.defaultSelected)p.set(k,el.value)}
          else if(el.value.trim()!==''&&el.value!==el.defaultValue)p.set(k,el.value.trim());
        });
        var q=p.toString();
        history.replaceState(null,'',location.pathname+(q?'?'+q:''));
      }catch(e){}
    },500);
  }
  function prefill(){
    try{
      var p=new URLSearchParams(location.search);
      $$('[data-k]').forEach(function(el){
        var k=el.getAttribute('data-k');
        if(!p.has(k))return;
        var val=p.get(k);
        if(el.tagName==='SELECT'){
          for(var i=0;i<el.options.length;i++)if(el.options[i].value===val)el.selectedIndex=i;
        }else if(/^-?\d*\.?\d+$/.test(val)){el.value=val}
      });
    }catch(e){}
  }
  $$('[data-k]').forEach(function(el){el.addEventListener('input',render);el.addEventListener('change',render)});
  var clr=$('#clear');
  if(clr)clr.onclick=function(){
    $$('[data-k]').forEach(function(el){
      if(el.tagName==='SELECT'){for(var i=0;i<el.options.length;i++)el.options[i].selected=el.options[i].defaultSelected}
      else el.value=el.defaultValue;
    });
    render();
  };
  var cp=$('#copy');
  if(cp)cp.onclick=function(){
    if(!last||!last.rows||!last.rows.length)return;
    var t=document.title.split(' – ')[0]+'\n';
    last.rows.forEach(function(x){t+=x.label+': '+fx(x.val,x.dec)+(x.unit?' '+x.unit:'')+'\n'});
    t+=location.href;
    var done=function(){cp.textContent='Copied';setTimeout(function(){cp.textContent='Copy results'},1500)};
    if(navigator.clipboard&&navigator.clipboard.writeText){navigator.clipboard.writeText(t).then(done,function(){})}
    else{var a=document.createElement('textarea');a.value=t;document.body.appendChild(a);a.select();try{document.execCommand('copy');done()}catch(e){}document.body.removeChild(a)}
  };
  prefill();
  render();
};
})();
"""
