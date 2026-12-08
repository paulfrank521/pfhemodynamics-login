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
