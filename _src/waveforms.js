(function(){
'use strict';
var TAU=Math.PI*2;
function g(x,m,s){var d=(x-m)/s;return Math.exp(-d*d/2)}
function ag(x,m,sl,sr){return g(x,m,x<m?sl:sr)}
function sg(x){return 1/(1+Math.exp(-x))}
function rnd(b){var x=Math.sin(b*127.1+311.7)*43758.5453;return x-Math.floor(x)}
/* arterial-type pressure pulse, scaled to a given systolic and diastolic */
function art(sys,dia,o){
  o=o||{};
  var tp=o.tp||.17,sl=o.sl||.045,sr=o.sr||.08,dn=o.dn==null?.12:o.dn,da=o.da==null?.32:o.da,
      dd=o.dd==null?.22:o.dd,rt=o.rt||4.5,sh=o.sh||0,pk2=o.pk2||0;
  function raw(p){
    var v=ag(p,tp,sl,sr)+da*g(p,tp+.2,.07)-dn*g(p,tp+.14,.018)+sh*g(p,tp-.07,.02)+pk2*ag(p,tp+.13,.03,.05);
    v+=dd*sg((p-(tp+.12))/.02)*Math.exp(-(p-(tp+.12))*rt);
    return v;
  }
  var hi=-1e9,i;for(i=0;i<=400;i++){var r=raw(i/400);if(r>hi)hi=r}
  var lo=raw(1);
  return function(p){return dia+(sys-dia)*(raw(p)-lo)/(hi-lo)};
}
var aN=art(120,80),aAS=art(100,72,{tp:.27,sl:.09,sr:.11,dn:.04,da:.15,dd:.25,sh:.25}),
    aAR=art(150,45,{tp:.14,sl:.04,sr:.06,dn:0,da:.05,dd:.5,rt:7}),
    aBI=art(125,60,{tp:.13,sl:.035,sr:.05,dn:.05,da:.1,pk2:.9}),
    aWk=art(104,82),aOv=art(98,78,{tp:.2,sl:.09,sr:.14,dn:0,da:0,dd:.15}),
    aUn=art(140,70,{tp:.15,sl:.03,sr:.06}),
    aIu=art(118,82),aIa=art(100,70,{da:0,dn:.2}),
    aPv=art(125,72);
var PA=art(25,10,{tp:.2,sl:.05,sr:.09,dn:.1,da:.2,dd:.12}),
    PH=art(72,32,{tp:.17,sl:.04,sr:.07,dn:.2,da:.3,dd:.1});
function ins(t){return .5*(1-Math.cos(TAU*t/4))}   /* spontaneous or mechanical breath every 4 s */
function cvpA(p){return 5+4*ag(p,.12,.03,.035)+1.2*g(p,.27,.02)-2.5*g(p,.37,.05)+3.5*ag(p,.60,.07,.06)-1.5*g(p,.82,.05)}
var W=[
/* ---------- Arterial line ---------- */
{id:'art_normal',grp:'art',name:'Normal arterial waveform',hr:72,y:[40,160,20],fn:function(p){return aN(p)},
 tell:'Steep upstroke, dicrotic notch, gradual diastolic runoff.',
 why:'A steep systolic upstroke reaches a peak, then the dicrotic notch marks aortic valve closure, followed by a gradual diastolic runoff. Diastolic pressure is the trough, and the mean sits about one third of the way up from diastolic to systolic.',
 ann:[[.17,'Systolic peak',-1],[.31,'Dicrotic notch',1],[.97,'Diastolic trough',1]]},
{id:'art_as',grp:'art',name:'Aortic stenosis (pulsus parvus et tardus)',hr:68,y:[40,160,20],fn:function(p){return aAS(p)},
 tell:'Slow, late, low peak and a narrow pulse pressure.',
 why:'The upstroke is slow and the peak is late and low, giving a narrow pulse pressure (parvus et tardus). A notch can sit on the upstroke (anacrotic), and the dicrotic notch is often blunted. In the operating room the numbers may look acceptable while the waveform gives it away.',
 ann:[[.27,'Slow, late, low peak',-1],[.95,'Narrow pulse pressure',1]]},
{id:'art_ar',grp:'art',name:'Aortic regurgitation (bounding pulse)',hr:78,y:[20,180,20],fn:function(p){return aAR(p)},
 tell:'Tall brisk peak, very low diastolic, no clear notch.',
 why:'A rapid, tall upstroke with a wide pulse pressure and a low diastolic pressure, because blood leaks back into the left ventricle. The dicrotic notch is usually lost. In acute severe AR the diastolic pressure can fall below 40 mmHg.',
 ann:[[.14,'Tall, brisk peak',-1],[.4,'Steep diastolic fall',-1],[.97,'Very low diastolic',1]]},
{id:'art_bisf',grp:'art',name:'Bisferiens pulse',hr:70,y:[20,160,20],fn:function(p){return aBI(p)},
 tell:'Two systolic peaks with a trough between them.',
 why:'Two systolic peaks separated by a trough. Typical of significant aortic regurgitation, mixed aortic stenosis and regurgitation, and hypertrophic obstructive cardiomyopathy.',
 ann:[[.13,'Peak 1',-1],[.195,'Trough',1],[.27,'Peak 2',-1]]},
{id:'art_alt',grp:'art',name:'Pulsus alternans',hr:75,y:[40,160,20],ab:3,
 fn:function(p,b){return b%2?aWk(p):aN(p)},
 tell:'Regular rhythm with alternating strong and weak beats.',
 why:'Beats alternate between strong and weak although the rhythm is regular. It reflects severe left ventricular systolic dysfunction, with beat-to-beat changes in preload and contractility.',
 ann:[[.17,'Weak beat',-1]]},
{id:'art_para',grp:'art',name:'Pulsus paradoxus',hr:96,y:[40,160,20],
 fn:function(p,b,t){var a=1-.34*ins(t);return 80+(aN(p)-80)*a-6*ins(t)},
 tell:'Systolic pressure falls markedly with each spontaneous inspiration.',
 why:'Systolic pressure falls by more than 10 mmHg during spontaneous inspiration. The classic cause is cardiac tamponade; others are severe asthma or COPD, pulmonary embolism and constrictive pericarditis. It is an exaggeration of normal ventricular interdependence.',
 ann:[]},
{id:'art_iabp',grp:'art',name:'Intra-aortic balloon pump (1:2)',hr:76,y:[30,150,20],ab:3,
 fn:function(p,b){
   var j=12*(1-sg((p-.10)/.04));
   if(b%2===0)return aIu(p)-j;
   return aIa(p)+j+48*ag(p,.43,.06,.075)*sg((p-.34)/.01)-10*g(p,.33,.012);
 },
 tell:'Every second beat has a tall diastolic peak and a lower systolic.',
 why:'Every second beat is assisted. The assisted beat shows diastolic augmentation (balloon inflation after the dicrotic notch), a lower end-diastolic pressure and a lower systolic pressure than the unassisted beat. Compare both beats to check timing.',
 ann:[[.42,'Diastolic augmentation',-1],[.97,'Lower end-diastolic',1]]},
{id:'art_ppv',grp:'art',name:'Respiratory variation in hypovolemia',hr:82,y:[40,160,20],
 fn:function(p,b,t){var m=Math.sin(TAU*t/4);return 72+(aPv(p)-72)*(1+.17*m)+3*m},
 tell:'Systolic and pulse pressure swing with each ventilator breath.',
 why:'Systolic pressure and pulse pressure rise and fall with each mechanical breath. Variation above roughly 10 to 13 percent suggests fluid responsiveness in a ventilated patient with a regular rhythm and adequate tidal volume. It is not reliable with arrhythmias or spontaneous breathing.',
 ann:[]},
{id:'art_under',grp:'art',name:'Underdamped (overshoot) trace',hr:72,y:[30,180,30],
 fn:function(p){var s=sg((p-.11)/.008);return aUn(p)+22*s*Math.exp(-(p-.11)/.1)*Math.sin(TAU*(p-.11)/.065)},
 tell:'Spiky systolic peak with ringing after the upstroke.',
 why:'A sharp, spiky systolic peak with ringing. Systolic is read falsely high and diastolic falsely low; the mean stays close to correct. After a fast flush, an underdamped system shows more than two oscillations. Add damping, for example by removing a very stiff short tube or adding a damping device.',
 ann:[[.17,'Overshoot and ringing',-1]]},
{id:'art_over',grp:'art',name:'Overdamped trace',hr:72,y:[40,140,20],fn:function(p){return aOv(p)},
 tell:'Rounded, slurred trace with no dicrotic notch.',
 why:'A slurred, rounded trace with no dicrotic notch and a narrow pulse pressure. Systolic is read falsely low and diastolic falsely high; the mean is close to correct. Look for air bubbles, a kink, a clot, a loose connection or an under-inflated pressure bag. A fast flush returns slowly with no oscillations.',
 ann:[[.2,'Rounded peak, no notch',-1]]},
/* ---------- Central venous ---------- */
{id:'cvp_normal',grp:'cvp',name:'Normal CVP waveform',hr:72,y:[0,20,5],fn:cvpA,
 tell:'Small a, c and v waves with x and y descents.',
 why:'The a wave is atrial contraction (after the P wave). The c wave is the tricuspid valve bulging in early systole. The x descent is atrial relaxation. The v wave is atrial filling during ventricular systole, and the y descent is the tricuspid valve opening.',
 ann:[[.12,'a',-1],[.27,'c',-1],[.37,'x',1],[.60,'v',-1],[.82,'y',1]]},
{id:'cvp_tr',grp:'cvp',name:'Tricuspid regurgitation',hr:76,y:[0,30,5],
 fn:function(p){return 7+2.5*g(p,.12,.035)+12*ag(p,.48,.12,.09)-3*g(p,.84,.04)},
 tell:'Giant systolic wave that erases the x descent.',
 why:'A large systolic CV (or giant v) wave fuses with the c wave and erases the x descent. The trace can look like a ventricular pressure tracing. Mean CVP is raised and the y descent is steep.',
 ann:[[.48,'Giant CV wave',-1],[.84,'Steep y',1]]},
{id:'cvp_cannon',grp:'cvp',name:'Cannon a waves',hr:48,y:[0,35,5],dissoc:true,Pa:.67,
 fn:function(p,b,t,w){var v=5+3*ag(p,.62,.07,.06)-1.5*g(p,.84,.05),k0=Math.floor(t/w.Pa),k,ta,bk,pk,am;
   for(k=k0-1;k<=k0+1;k++){ta=k*w.Pa;bk=locate(w,ta);pk=(ta-w._s[bk])/(w._s[bk+1]-w._s[bk]);am=3.5+17*g(pk,.30,.14);v+=am*ag(t-(ta+.08),0,.025,.035)}
   return v},
 tell:'Intermittent giant a waves that vary in timing.',
 why:'Giant a waves appear when the atrium contracts against a closed tricuspid valve. Seen with complete heart block, junctional rhythm, ventricular pacing without atrial sensing and ventricular tachycardia. Because atria and ventricles beat independently, the timing and size of the a waves varies from beat to beat.',
 ann:[]},
{id:'cvp_af',grp:'cvp',name:'Atrial fibrillation',hr:100,y:[0,20,5],irr:true,noP:true,
 fn:function(p,b,t){return 6-3*g(p,.30,.05)+2.5*ag(p,.55,.09,.08)-1.5*g(p,.75,.05)+.5*Math.sin(TAU*9*t)+.4*Math.sin(TAU*13.1*t+1)},
 tell:'Irregular rhythm, no a wave, fibrillatory baseline.',
 why:'There is no a wave, because the atrium no longer contracts effectively. The x descent is prominent, the baseline is fibrillatory and the rhythm is irregularly irregular.',
 ann:[[.30,'x',1],[.55,'v',-1]]},
{id:'cvp_constrict',grp:'cvp',name:'Constrictive pericarditis (M or W)',hr:72,y:[0,25,5],
 fn:function(p){return 12+4*ag(p,.12,.03,.035)-5.5*g(p,.30,.05)+2*ag(p,.58,.06,.05)-5*g(p,.80,.04)},
 tell:'Raised pressure with deep, steep x and y descents.',
 why:'Rapid x and y descents with preserved a and v waves give an M or W shape. The y descent is steep because early ventricular filling is rapid, then stops abruptly. Venous pressure is raised and may fail to fall on inspiration (Kussmaul sign).',
 ann:[[.30,'Deep x',1],[.80,'Steep y',1],[.12,'a',-1]]},
{id:'cvp_tamp',grp:'cvp',name:'Cardiac tamponade',hr:104,y:[0,25,5],
 fn:function(p){return 15+4*ag(p,.12,.03,.035)-5*g(p,.33,.06)+2.5*ag(p,.60,.06,.05)-.5*g(p,.82,.05)},
 tell:'Raised pressure, prominent x, blunted or absent y.',
 why:'The x descent remains prominent but the y descent is blunted or absent, because the ventricle cannot fill in early diastole. Pressure is raised, and the patient is typically tachycardic. Look for pulsus paradoxus on the arterial line.',
 ann:[[.33,'Prominent x',1],[.82,'Absent y',1]]},
{id:'cvp_biga',grp:'cvp',name:'Large a waves',hr:72,y:[0,30,5],
 fn:function(p){return 7+14*ag(p,.12,.035,.04)+1*g(p,.27,.02)-2*g(p,.37,.05)+3*ag(p,.60,.07,.06)-1.5*g(p,.82,.05)},
 tell:'Tall a wave, normal v wave, sinus rhythm.',
 why:'A raised a wave means the atrium is contracting against a stiff or obstructed outflow. Causes include tricuspid stenosis, right ventricular hypertrophy, pulmonary hypertension and pulmonary stenosis. They are absent in atrial fibrillation.',
 ann:[[.12,'Tall a',-1],[.60,'Normal v',-1]]},
/* ---------- PA catheter ---------- */
{id:'pa_normal',grp:'pa',name:'Normal pulmonary artery',hr:72,y:[0,40,10],fn:function(p){return PA(p)},
 tell:'Systolic peak ~25, notch, diastolic ~10.',
 why:'A systolic upstroke after right ventricular ejection, a dicrotic notch from pulmonic valve closure, and a diastolic runoff to about 8 to 15 mmHg. Typical values are 25/10 with a mean of 15 mmHg.',
 ann:[[.2,'Systolic ~25',-1],[.34,'Notch',1],[.97,'Diastolic ~10',1]]},
{id:'pa_ph',grp:'pa',name:'Pulmonary hypertension',hr:80,y:[0,90,10],fn:function(p){return PH(p)},
 tell:'Same shape as PA, but pressures far above normal.',
 why:'High systolic and diastolic pressures with a brisk upstroke and an early, sharp dicrotic notch. A wide gap between PA diastolic and wedge pressure suggests a pre-capillary component.',
 ann:[[.17,'Systolic >70',-1],[.97,'Raised diastolic',1]]},
{id:'rv',grp:'pa',name:'Right ventricle',hr:72,y:[0,40,10],
 fn:function(p){return 5+21*ag(p,.18,.05,.085)-3*g(p,.5,.12)+2*g(p,.93,.03)},
 tell:'Rapid rise, no notch, drops to near zero in diastole.',
 why:'A rapid systolic upstroke with no dicrotic notch, then a fall to a diastolic pressure near zero that rises gradually during filling. The diastolic is much lower than the PA diastolic. This is how you know the catheter tip is still in the RV during insertion.',
 ann:[[.18,'Systolic ~25',-1],[.5,'Diastolic ~2',1],[.93,'a wave',-1]]},
{id:'pcwp_normal',grp:'pa',q:.08,name:'Normal wedge (PAOP)',hr:72,y:[0,30,5],
 fn:function(p){return 9+3*ag(p,.20,.035,.04)-1.5*g(p,.42,.05)+4*ag(p,.66,.07,.06)-2*g(p,.88,.05)},
 tell:'Mean ~10 with small a and v waves, later than CVP.',
 why:'Mean 6 to 12 mmHg with small a and v waves. They occur later in the cardiac cycle than the CVP waves because of transmission across the pulmonary vasculature. Measure at end-expiration.',
 ann:[[.20,'a',-1],[.66,'v',-1]]},
{id:'pcwp_mr',grp:'pa',q:.08,name:'Mitral regurgitation (wedge)',hr:78,y:[0,50,10],
 fn:function(p){return 12+3*ag(p,.20,.035,.04)+22*ag(p,.52,.10,.09)-4*g(p,.88,.05)},
 tell:'Giant v waves in the wedge trace.',
 why:'Tall v waves from regurgitant flow into the left atrium, taller than the a wave. A mean wedge may overstate left ventricular preload, so read the end-diastolic wave instead. Giant v waves also occur with a ventricular septal defect or a stiff, non-compliant left atrium.',
 ann:[[.52,'Giant v wave',-1],[.2,'a',-1]]}
];
var LINE={art:'Arterial line',cvp:'Central venous pressure',pa:'Pulmonary artery catheter'};
var COL={art:'#ff6b6b',cvp:'#5aa9ff',pa:'#f3d34f'};
var BYID={};W.forEach(function(w){if(w.q==null)w.q=(w.grp==='cvp'?.19:0);BYID[w.id]=w;w._s=[0]});
/* beat clock: start time of each beat; AF is irregular */
function rr(w,b){var T=60/w.hr;return w.irr?T*(.55+.9*rnd(b+3)):T}
function ensure(w,t){var s=w._s;while(s[s.length-1]<=t+3){s.push(s[s.length-1]+rr(w,s.length-1))}}
function locate(w,t){ensure(w,t);var s=w._s,lo=0,hi=s.length-1;while(hi-lo>1){var m=(lo+hi)>>1;if(s[m]<=t)lo=m;else hi=m}return lo}
function val(w,t){var b=locate(w,t),s=w._s,p=(t-s[b])/(s[b+1]-s[b]);return w.fn(p,b,t,w)}
function bg(){var c=getComputedStyle(document.documentElement);return{ink:(c.getPropertyValue('--mut')||'#8da').trim()||'#8da'}}
/* ECG (lead II style), synthesised from the beat clock; R wave sits at w.q of the beat */
function ecg(w,t){
  var s=w._s,b=locate(w,t),v=0,k,i;
  for(k=Math.max(0,b-2);k<=b+2;k++){
    var rr=s[k+1]-s[k],R=s[k]+(w.q||0)*rr,d=t-R;
    if(!w.noP&&!w.dissoc)v+=.13*g(d,-.16,.035);
    v+=-.09*g(d,-.014,.007)+1*g(d,0,.011)-.2*g(d,.017,.009)+.3*g(d,.10+.18*Math.sqrt(rr),.05);
  }
  if(w.dissoc){var k0=Math.floor(t/w.Pa);for(i=k0-1;i<=k0+1;i++)v+=.13*g(t-i*w.Pa,0,.035)}
  if(w.noP)v+=.035*Math.sin(TAU*8.7*t)+.03*Math.sin(TAU*12.3*t+2);
  return v;
}
var TRK={pa:null};
/* opts: {sweep:true} overwrites left to right with a gap, like a monitor; {ann:true} labels one beat */
function draw(cv,w,t1,span,opts){
  opts=opts||{};
  var dpr=Math.min(window.devicePixelRatio||1,2),cw=cv.clientWidth,ch=cv.clientHeight;
  if(cv.width!==Math.round(cw*dpr)||cv.height!==Math.round(ch*dpr)){cv.width=Math.round(cw*dpr);cv.height=Math.round(ch*dpr)}
  var x=cv.getContext('2d');x.setTransform(dpr,0,0,dpr,0,0);x.clearRect(0,0,cw,ch);
  var L=34,R=8,T=8,B=8,pw=cw-L-R,eh=Math.round((ch-T-B)*.27),gap=10,pT=T+eh+gap,ph=ch-pT-B,y0=w.y[0],y1=w.y[1],st=w.y[2];
  function Y(v){return pT+ph-(v-y0)/(y1-y0)*ph}
  function YE(v){return T+eh-(v+.45)/1.75*eh}
  x.fillStyle='#050d12';x.fillRect(0,0,cw,ch);
  x.font='11px system-ui,sans-serif';x.textBaseline='middle';x.textAlign='right';
  for(var v=y0;v<=y1;v+=st){var yy=Math.round(Y(v))+.5;
    x.strokeStyle='rgba(120,170,180,.16)';x.lineWidth=1;x.beginPath();x.moveTo(L,yy);x.lineTo(L+pw,yy);x.stroke();
    x.fillStyle='rgba(160,200,208,.7)';x.fillText(v,L-6,yy)}
  x.textAlign='left';x.fillStyle='rgba(160,200,208,.7)';x.fillText('ECG',L+4,T+8);
  x.strokeStyle='rgba(120,170,180,.16)';x.beginPath();x.moveTo(L,Math.round(YE(0))+.5);x.lineTo(L+pw,Math.round(YE(0))+.5);x.stroke();
  var sweep=!!opts.sweep,base=Math.floor(t1/span)*span,head=(t1-base)/span,gapF=.05;
  var n=Math.min(Math.round(pw),700);
  function tAt(f){ /* time shown at horizontal fraction f */
    if(!sweep)return t1-span+span*f;
    if(f<=head)return base+span*f;
    if(f>=head+gapF)return base-span+span*f;
    return null;
  }
  function trace(fn,Yf,color,lw){
    x.save();x.beginPath();x.rect(L,T,pw,ch-T-B);x.clip();
    x.strokeStyle=color;x.lineWidth=lw;x.lineJoin='round';x.shadowColor=color;x.shadowBlur=5;
    x.beginPath();var pen=false,lx=0,ly=0;
    for(var i=0;i<=n;i++){var f=i/n,t=tAt(f);
      if(t===null){pen=false;continue}
      var px=L+pw*f,py=Yf(fn(t));
      if(!pen){x.moveTo(px,py);pen=true}else x.lineTo(px,py);
      if(sweep&&f<=head){lx=px;ly=py}
    }
    x.stroke();
    if(sweep){x.shadowBlur=0;x.fillStyle='#fff';x.beginPath();x.arc(lx,ly,2.6,0,TAU);x.fill()}
    x.restore();
  }
  trace(function(t){return ecg(w,t)},YE,'#7be3a1',1.6);
  trace(function(t){return val(w,t)},Y,COL[w.grp],2.2);
  if(opts.ann&&w.ann&&w.ann.length&&!sweep){
    var ab=w.ab||2,s0=w._s[ab],sn=w._s[ab+1];
    x.font='600 11.5px system-ui,sans-serif';x.textAlign='center';x.textBaseline='middle';
    w.ann.forEach(function(a){
      var t=s0+(sn-s0)*a[0];if(t<t1-span||t>t1)return;
      var px=L+pw*(t-(t1-span))/span,py=Y(val(w,t)),dir=a[2]||-1,ly=py+dir*22;
      ly=Math.max(pT+8,Math.min(pT+ph-8,ly));
      x.strokeStyle='rgba(255,255,255,.55)';x.lineWidth=1;x.beginPath();x.moveTo(px,py+dir*3);x.lineTo(px,ly-dir*7);x.stroke();
      x.fillStyle='#e7f3f1';x.fillText(a[1],Math.max(L+30,Math.min(L+pw-30,px)),ly);
      x.fillStyle=COL[w.grp];x.beginPath();x.arc(px,py,3,0,TAU);x.fill();
    });
  }
}
/* ---------- UI ---------- */
function $(s){return document.querySelector(s)}
var reduce=window.matchMedia&&window.matchMedia('(prefers-reduced-motion: reduce)').matches;
var state={mode:'quiz',filter:'all',q:null,score:load()};
function load(){try{var o=JSON.parse(localStorage.getItem('wf_score')||'');if(o&&typeof o.t==='number')return o}catch(e){}return{r:0,t:0,best:0,streak:0}}
function save(){try{localStorage.setItem('wf_score',JSON.stringify(state.score))}catch(e){}}
function shuffle(a){for(var i=a.length-1;i>0;i--){var j=Math.floor(Math.random()*(i+1)),t=a[i];a[i]=a[j];a[j]=t}return a}
function pool(){return W.filter(function(w){return state.filter==='all'||w.grp===state.filter})}
function nextQ(){
  var pl=pool(),w,k=0;do{w=pl[Math.floor(Math.random()*pl.length)];k++}while(state.q&&w===state.q.w&&k<10);
  var same=W.filter(function(x){return x.grp===w.grp&&x!==w});
  var opts=shuffle([w].concat(shuffle(same).slice(0,3)));
  state.q={w:w,opts:opts,done:false,t0:performance.now(),off:10+Math.random()*20};
  w._s=[0];
  renderQ();
}
function renderQ(){
  var q=state.q,w=q.w;
  $('#qline').textContent=LINE[w.grp];
  $('#qline').style.color=COL[w.grp];
  var h='';q.opts.forEach(function(o,i){h+='<button type="button" class="opt" data-i="'+i+'"><kbd>'+(i+1)+'</kbd>'+o.name+'</button>'});
  $('#opts').innerHTML=h;
  $('#res').hidden=true;$('#next').hidden=true;
  scoreUI();
  if(reduce){ensure(w,12);draw($('#qcv'),w,12,5,{})}
}
function drawAnn(cv,w){ensure(w,12);draw(cv,w,w._s[7],w._s[7]-w._s[1],{ann:true})}
function answer(i){
  var q=state.q;if(!q||q.done)return;q.done=true;
  var ok=q.opts[i]===q.w,s=state.score;
  s.t++;if(ok){s.r++;s.streak++;if(s.streak>s.best)s.best=s.streak}else s.streak=0;save();
  var btns=document.querySelectorAll('#opts .opt');
  btns.forEach(function(b,k){b.disabled=true;if(q.opts[k]===q.w)b.classList.add('ok');else if(k===i)b.classList.add('bad')});
  var r=$('#res');r.hidden=false;
  r.innerHTML='<b class="'+(ok?'g':'r')+'">'+(ok?'Correct':'Not quite')+': '+q.w.name+'</b><p>'+q.w.why+'</p>';
  $('#next').hidden=false;$('#next').focus();
  scoreUI();
  if(reduce)drawAnn($('#qcv'),q.w);
}
function scoreUI(){var s=state.score;$('#sc').textContent=s.r+' / '+s.t;$('#stk').textContent=s.streak;$('#bst').textContent=s.best}
function frame(){
  if(state.mode==='quiz'&&state.q&&!reduce){
    var q=state.q;
    if(q.done){if(!q.frozen){q.frozen=1;drawAnn($('#qcv'),q.w)}}
    else{var t=q.off+(performance.now()-q.t0)/1000;q.ft=t;draw($('#qcv'),q.w,t,5,{sweep:true})}
  }
  requestAnimationFrame(frame);
}
/* learn */
function learnList(){
  var h='';['art','cvp','pa'].forEach(function(gr){
    h+='<h3 style="color:'+COL[gr]+'">'+LINE[gr]+'</h3><div class="chips">';
    W.filter(function(w){return w.grp===gr}).forEach(function(w){h+='<button type="button" class="chip" data-id="'+w.id+'">'+w.name+'</button>'});
    h+='</div>'});
  $('#llist').innerHTML=h;
}
function showLearn(id){
  var w=BYID[id];state.learn=id;
  document.querySelectorAll('#llist .chip').forEach(function(c){c.classList.toggle('on',c.dataset.id===id)});
  $('#ltitle').textContent=w.name;$('#lline').textContent=LINE[w.grp];$('#lline').style.color=COL[w.grp];
  $('#ltell').textContent='What to look for: '+w.tell;$('#lwhy').textContent=w.why;
  w._s=[0];ensure(w,12);
  requestAnimationFrame(function(){draw($('#lcv'),w,w._s[7],w._s[7]-w._s[1],{ann:true})});
}
function setMode(m){
  state.mode=m;
  document.querySelectorAll('.tab').forEach(function(t){var on=t.dataset.m===m;t.classList.toggle('on',on);t.setAttribute('aria-selected',on)});
  $('#pq').hidden=m!=='quiz';$('#pl').hidden=m!=='learn';
  if(m==='learn'&&!state.learn)showLearn('art_normal');else if(m==='learn')showLearn(state.learn);
  if(m==='quiz'&&!state.q)nextQ();
}
document.addEventListener('click',function(e){
  var t=e.target.closest('button');if(!t)return;
  if(t.classList.contains('opt'))answer(+t.dataset.i);
  else if(t.id==='next')nextQ();
  else if(t.classList.contains('tab'))setMode(t.dataset.m);
  else if(t.classList.contains('chip')){if(t.dataset.f){state.filter=t.dataset.f;document.querySelectorAll('.flt').forEach(function(c){c.classList.toggle('on',c===t)});nextQ()}else showLearn(t.dataset.id)}
  else if(t.id==='reset'){state.score={r:0,t:0,best:0,streak:0};save();scoreUI()}
});
document.addEventListener('keydown',function(e){
  if(state.mode!=='quiz'||!state.q||e.ctrlKey||e.metaKey||e.altKey)return;
  if(e.key>='1'&&e.key<='4'&&!state.q.done){answer(+e.key-1)}
  else if((e.key==='n'||e.key==='N')&&state.q.done)nextQ();
});
window.addEventListener('resize',function(){if(state.mode==='learn'&&state.learn)showLearn(state.learn)});
learnList();setMode('quiz');requestAnimationFrame(frame);
window.WF={W:W,val:val,draw:draw};
})();
