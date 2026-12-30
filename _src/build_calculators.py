#!/usr/bin/env python3
"""Generates /calculators/ (hub + one page per calculator), calc.css, calc.js and the sitemap.
Run from the repo root:  python3 _src/build_calculators.py
"""
import html, json, os, sys
sys.path.insert(0, os.path.dirname(__file__))
from assets import CSS, JS
import hashlib
VER = hashlib.md5((CSS + JS).encode()).hexdigest()[:8]  # cache-buster so phones never keep stale CSS/JS

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), '..'))
OUT = os.path.join(ROOT, 'calculators')
SITE = 'https://pfhemodynamics.com'
LASTMOD = '2026-12-06'


def f(k, label, unit='', ph='', opt=False, hint='', val=''):
    if opt:
        return ''
    v = ' value="%s"' % val if val != '' else ''
    pad = ' style="padding-right:%dpx"' % (18 + 8 * len(unit)) if unit else ''
    u = '<i>%s</i>' % unit if unit else ''
    return ('<label class="f"><span class="l">%s</span><span class="inp">'
            '<input type="number" inputmode="decimal" step="any" min="0" data-k="%s" placeholder="%s" autocomplete="off"%s%s>%s</span></label>'
            % (label, k, ph, v, pad, u))


def body_fields(hint='Used for body surface area (Mosteller) and indexed values.', keep=False):
    if not keep:
        return ''
    return ('<div class="f"><span class="l">Height</span><span class="combo">'
            '<input type="number" inputmode="decimal" step="any" min="0" data-k="ht" placeholder="e.g. 175" autocomplete="off" aria-label="Height">'
            '<select data-k="htu" aria-label="Height unit"><option value="cm" selected>cm</option><option value="in">in</option></select></span>'
            '<small>%s</small></div>'
            '<div class="f"><span class="l">Weight</span><span class="combo">'
            '<input type="number" inputmode="decimal" step="any" min="0" data-k="wt" placeholder="e.g. 80" autocomplete="off" aria-label="Weight">'
            '<select data-k="wtu" aria-label="Weight unit"><option value="kg" selected>kg</option><option value="lb">lb</option></select></span></div>'
            % hint)


SIM_INTRO = 'Free account, runs in your browser.'

PAGES = [
# ---------------------------------------------------------------- SVR
dict(
 slug='svr', name='SVR', short='Systemic vascular resistance',
 title='SVR Calculator – Systemic Vascular Resistance & SVRI',
 h1='SVR Calculator',
 desc='Free SVR calculator: systemic vascular resistance in dyn·s·cm⁻⁵ and Wood units, plus indexed SVRI, from MAP, CVP and cardiac output. Normal ranges and interpretation.',
 lead='Calculate systemic vascular resistance (SVR) in dyn·s·cm⁻⁵ and Wood units, and the indexed value (SVRI), from MAP, CVP and cardiac output.',
 groups=[('Pressures', [f('map', 'Mean arterial pressure (MAP)', 'mmHg', 'e.g. 70'),
                         f('sbp', 'Systolic BP', 'mmHg', 'e.g. 110', True, 'Only used to estimate MAP if MAP is blank.'),
                         f('dbp', 'Diastolic BP', 'mmHg', 'e.g. 60', True),
                         f('cvp', 'Central venous pressure (CVP)', 'mmHg', 'e.g. 8')]),
         ('Flow', [f('co', 'Cardiac output (CO)', 'L/min', 'e.g. 5.0'), body_fields('Optional: gives SVRI and cardiac index.')])],
 js=r"""
Calc.init({compute:function(v){
  var I=Calc.isNum,map=v.map;
  if(!I(map)&&I(v.sbp)&&I(v.dbp))map=v.dbp+(v.sbp-v.dbp)/3;
  if(!I(map)||!I(v.cvp)||!I(v.co)||v.co<=0)return{need:'Enter MAP, CVP and cardiac output.'};
  if(map<=v.cvp)return{need:'MAP must be higher than CVP.'};
  var b=Calc.body(v),wu=(map-v.cvp)/v.co,svr=wu*80,rows=[];
  rows.push({label:'SVR',val:svr,unit:'dyn·s·cm⁻⁵',dec:0,range:[800,1200],primary:true});
  rows.push({label:'SVR',val:wu,unit:'Wood units',dec:1,range:[10,15]});
  if(I(b.bsa)){
    rows.push({label:'SVRI',val:svr*b.bsa,unit:'dyn·s·cm⁻⁵·m²',dec:0,range:[1970,2390]});
    rows.push({label:'Cardiac index',val:v.co/b.bsa,unit:'L/min/m²',dec:2,range:[2.5,4]});
  }
  rows.push({label:'MAP used',val:map,unit:'mmHg',dec:0});
  var cta=svr<800?'Low SVR is the hallmark of vasoplegia and septic shock. Practise treating it on a live bedside monitor.':svr>1200?'High SVR with low flow: practise afterload reduction and vasodilator titration in the simulator.':'';
  return{rows:rows,cta:cta,sim:{map:map,cvp:v.cvp,co:v.co,ci:I(b.bsa)?v.co/b.bsa:null}};
}});
""",
 cta_h='Practise vasoplegia, septic shock and afterload management',
 cta_t='The simulator shows MAP, CVP, cardiac output and SVR respond to vasopressors, vasodilators, volume and anesthetics in real time.',
 info=[
  ('Formulas', '<ul><li><code>SVR = 80 × (MAP − CVP) ÷ CO</code> in dyn·s·cm⁻⁵</li><li>Wood units = (MAP − CVP) ÷ CO. 1 Wood unit = 80 dyn·s·cm⁻⁵.</li><li><code>SVRI = 80 × (MAP − CVP) ÷ CI</code> = SVR × BSA. Cardiac index (CI) = CO ÷ BSA.</li><li>If MAP is blank, MAP is estimated as diastolic + (systolic − diastolic) ÷ 3.</li><li>BSA uses the Mosteller formula: √(height cm × weight kg ÷ 3600).</li></ul>'),
  ('Normal values', '<div class="tw"><table><tr><th>Measure</th><th>Normal</th></tr><tr><td>SVR</td><td>800–1200 dyn·s·cm⁻⁵ (10–15 Wood units)</td></tr><tr><td>SVRI</td><td>1970–2390 dyn·s·cm⁻⁵·m²</td></tr><tr><td>Cardiac index</td><td>2.5–4.0 L/min/m²</td></tr></table></div>'),
  ('Interpretation', '<ul><li><b>Low SVR (vasodilatory):</b> sepsis, vasoplegia after bypass, anaphylaxis, neuraxial or general anesthesia, liver failure, vasodilator drugs.</li><li><b>High SVR:</b> compensatory vasoconstriction in cardiogenic or hypovolemic shock, vasopressor effect, hypothermia, hypertension.</li></ul><p>A normal SVR does not exclude shock: always read it with cardiac output, filling pressures and the clinical picture.</p>'),
  ('Limits', '<ul><li>SVR is a calculated index of afterload, not a measured property. It assumes steady flow and ignores pulsatile load.</li><li>Thermodilution error in cardiac output carries straight into SVR, so trend values rather than relying on one number.</li><li>An unmeasured or wrong CVP shifts the result, mainly when CVP is high.</li></ul>'),
 ],
 related=['pvr', 'bsa-ci', 'oxygen-delivery'],
),
# ---------------------------------------------------------------- PVR
dict(
 slug='pvr', name='PVR', short='Pulmonary vascular resistance',
 title='PVR Calculator – Pulmonary Vascular Resistance in Wood Units',
 h1='PVR Calculator',
 desc='Free PVR calculator: pulmonary vascular resistance in Wood units and dyn·s·cm⁻⁵, transpulmonary and diastolic pulmonary gradients, and the 2022 ESC/ERS pulmonary hypertension pattern.',
 lead='Calculate pulmonary vascular resistance (PVR) from mean PA pressure, wedge pressure and cardiac output. Includes the transpulmonary gradient and the pulmonary hypertension hemodynamic pattern.',
 groups=[('Pressures', [f('mpap', 'Mean PA pressure (mPAP)', 'mmHg', 'e.g. 35'),
                         f('paop', 'PA occlusion (wedge) pressure', 'mmHg', 'e.g. 12'),
                         f('dpap', 'Diastolic PA pressure', 'mmHg', 'e.g. 22', True, 'Gives the diastolic pulmonary gradient.')]),
         ('Flow', [f('co', 'Cardiac output (CO)', 'L/min', 'e.g. 4.5'), body_fields('Optional: gives PVRI (Wood units × m²).')])],
 js=r"""
Calc.init({compute:function(v){
  var I=Calc.isNum;
  if(!I(v.mpap)||!I(v.paop)||!I(v.co)||v.co<=0)return{need:'Enter mean PA pressure, wedge pressure and cardiac output.'};
  var b=Calc.body(v),tpg=v.mpap-v.paop,wu=tpg/v.co,rows=[],msg,cta='';
  rows.push({label:'PVR',val:wu,unit:'Wood units',dec:1,range:[null,2],primary:true});
  rows.push({label:'PVR',val:wu*80,unit:'dyn·s·cm⁻⁵',dec:0,range:[null,160]});
  rows.push({label:'Transpulmonary gradient (mPAP − PAWP)',val:tpg,unit:'mmHg',dec:0,range:[null,12]});
  if(I(v.dpap))rows.push({label:'Diastolic pulmonary gradient (dPAP − PAWP)',val:v.dpap-v.paop,unit:'mmHg',dec:0,range:[null,7]});
  if(I(b.bsa))rows.push({label:'PVRI',val:wu*b.bsa,unit:'Wood units·m²',dec:1});
  if(v.mpap<=20){msg='Mean PA pressure ≤20 mmHg: not pulmonary hypertension at rest by the 2022 ESC/ERS definition.';}
  else if(v.paop<=15){msg=wu>2?'<b>Pre-capillary pattern</b> (mPAP >20, PAWP ≤15, PVR >2 WU): pulmonary arterial hypertension, lung disease or chronic thromboembolic disease.':'mPAP >20 with PAWP ≤15 and PVR ≤2 WU: unclassified pulmonary hypertension in the 2022 ESC/ERS scheme (for example high flow).';}
  else{msg=wu>2?'<b>Combined pre- and post-capillary pattern</b> (mPAP >20, PAWP >15, PVR >2 WU).':'<b>Isolated post-capillary pattern</b> (mPAP >20, PAWP >15, PVR ≤2 WU): left heart disease.';}
  if(wu>2)cta='Raised PVR loads the right ventricle. Practise RV failure, pulmonary embolism and inhaled nitric oxide in the simulator.';
  return{rows:rows,msg:msg,cta:cta,sim:{mpap:v.mpap,dpap:v.dpap,paop:v.paop,co:v.co,ci:I(b.bsa)?v.co/b.bsa:null}};
}});
""",
 cta_h='Practise RV failure, PE and pulmonary hypertension',
 cta_t='Change ventilator settings, FiO₂, inhaled nitric oxide and inotropes and watch PA pressures, CVP and cardiac output respond.',
 info=[
  ('Formulas', '<ul><li><code>PVR (Wood units) = (mPAP − PAWP) ÷ CO</code></li><li><code>PVR (dyn·s·cm⁻⁵) = 80 × (mPAP − PAWP) ÷ CO</code></li><li>Transpulmonary gradient (TPG) = mPAP − PAWP. Diastolic pulmonary gradient (DPG) = dPAP − PAWP.</li><li>PVRI = PVR × BSA = TPG ÷ cardiac index.</li></ul>'),
  ('Reference values', '<div class="tw"><table><tr><th>Measure</th><th>Reference</th></tr><tr><td>PVR</td><td>≤2 Wood units (≈160 dyn·s·cm⁻⁵). Older texts quote 20–130 dyn·s·cm⁻⁵ as normal.</td></tr><tr><td>TPG</td><td>≤12 mmHg</td></tr><tr><td>DPG</td><td>&lt;7 mmHg</td></tr></table></div>'),
  ('Hemodynamic definitions (2022 ESC/ERS)', '<ul><li>Pulmonary hypertension: mean PA pressure &gt;20 mmHg at rest.</li><li>Pre-capillary: PAWP ≤15 mmHg and PVR &gt;2 WU.</li><li>Isolated post-capillary: PAWP &gt;15 mmHg and PVR ≤2 WU.</li><li>Combined pre- and post-capillary: PAWP &gt;15 mmHg and PVR &gt;2 WU.</li></ul>'),
  ('Limits', '<ul><li>Wedge pressure is affected by respiratory swings, so measure at end-expiration. Over-wedging or a wrongly placed catheter gives false values.</li><li>PVR is flow-dependent and falls as cardiac output rises. Compare with the same flow conditions.</li><li>In severe tricuspid regurgitation, thermodilution cardiac output can be unreliable.</li></ul>'),
 ],
 related=['svr', 'qp-qs', 'fick-cardiac-output'],
),
# ---------------------------------------------------------------- Fick
dict(
 slug='fick-cardiac-output', name='Fick cardiac output', short='Cardiac output by the Fick principle',
 title='Fick Cardiac Output Calculator – Assumed and Measured VO₂',
 h1='Fick Cardiac Output Calculator',
 desc='Free Fick cardiac output calculator: cardiac output and index from hemoglobin, arterial and mixed venous saturation, using measured or assumed oxygen consumption. Shows O₂ contents and a–v difference.',
 lead='Estimate cardiac output with the Fick principle from hemoglobin, arterial and mixed venous saturations, and oxygen consumption (measured, or assumed from body surface area).',
 groups=[('Blood gas data', [f('hb', 'Hemoglobin', 'g/dL', 'e.g. 12'),
                              f('sao2', 'Arterial O₂ saturation (SaO₂)', '%', 'e.g. 97'),
                              f('svo2', 'Mixed venous O₂ saturation (SvO₂)', '%', 'e.g. 68', False, 'Pulmonary artery blood.'),
                              f('pao2', 'PaO₂', 'mmHg', 'e.g. 100', True, 'Adds the small dissolved O₂ term.'),
                              f('pvo2', 'Mixed venous PO₂', 'mmHg', 'e.g. 38', True)]),
         ('Oxygen consumption', [f('vo2', 'Measured VO₂', 'mL/min', 'e.g. 250'),
                                 f('vo2i', 'Assumed VO₂ index', 'mL/min/m²', '125', True, 'Commonly 125 mL/min/m².', '125'),
                                 body_fields('Needed for the assumed VO₂ and for cardiac index.')])],
 js=r"""
Calc.init({compute:function(v){
  var I=Calc.isNum,b=Calc.body(v);
  if(!I(v.hb)||!I(v.sao2)||!I(v.svo2))return{need:'Enter hemoglobin, arterial saturation and mixed venous saturation.'};
  var ca=1.34*v.hb*v.sao2/100+(I(v.pao2)?0.003*v.pao2:0);
  var cv=1.34*v.hb*v.svo2/100+(I(v.pvo2)?0.003*v.pvo2:0);
  var d=ca-cv;
  if(d<=0)return{need:'Arterial O₂ content must be higher than mixed venous content.'};
  var vo2,src;
  if(I(v.vo2)&&v.vo2>0){vo2=v.vo2;src='measured'}
  else if(I(b.bsa)&&I(v.vo2i)&&v.vo2i>0){vo2=v.vo2i*b.bsa;src='assumed ('+v.vo2i+' mL/min/m² × BSA)'}
  else return{need:'Enter measured VO₂.'};
  var co=vo2/(d*10),rows=[];
  rows.push({label:'Cardiac output',val:co,unit:'L/min',dec:2,range:[4,8],primary:true});
  if(I(b.bsa))rows.push({label:'Cardiac index',val:co/b.bsa,unit:'L/min/m²',dec:2,range:[2.5,4]});
  rows.push({label:'Arterial O₂ content (CaO₂)',val:ca,unit:'mL/dL',dec:1,range:[16,22]});
  rows.push({label:'Mixed venous O₂ content (CvO₂)',val:cv,unit:'mL/dL',dec:1});
  rows.push({label:'Arterial–venous O₂ difference',val:d,unit:'mL/dL',dec:1,range:[3.5,5.5]});
  rows.push({label:'VO₂ used',val:vo2,unit:'mL/min',dec:0,sub:src});
  if(I(b.bsa))rows.push({label:'BSA (Mosteller)',val:b.bsa,unit:'m²',dec:2});
  var msg=src.indexOf('assumed')===0?'Assumed VO₂ can differ from true consumption by 25% or more, especially in critical illness, fever or sedation, and it carries straight into cardiac output.':'';
  return{rows:rows,msg:msg,sim:{co:co,ci:I(b.bsa)?co/b.bsa:null,hb:v.hb,spo2:v.sao2,svo2:v.svo2}};
}});
""",
 cta_h='See how cardiac output, SvO₂ and oxygen delivery move together',
 cta_t='In the simulator, transfusion, inotropes, ventilation and ECMO change cardiac output, SvO₂ and saturation on a live monitor.',
 info=[
  ('Formulas', '<ul><li><code>CaO₂ = 1.34 × Hb × SaO₂ + 0.003 × PaO₂</code> (mL/dL; SaO₂ as a fraction)</li><li><code>CvO₂</code> uses the same equation with the mixed venous values.</li><li><code>CO = VO₂ ÷ [(CaO₂ − CvO₂) × 10]</code> in L/min, with VO₂ in mL/min and contents in mL/dL.</li><li>Assumed VO₂ = VO₂ index × BSA. 125 mL/min/m² is a common default.</li></ul><p>If PaO₂ or PvO₂ is left blank, the dissolved O₂ term is left out of that content.</p>'),
  ('Typical values', '<div class="tw"><table><tr><th>Measure</th><th>Typical</th></tr><tr><td>Cardiac output</td><td>4–8 L/min</td></tr><tr><td>Cardiac index</td><td>2.5–4.0 L/min/m²</td></tr><tr><td>Arterial–venous O₂ difference</td><td>3.5–5.5 mL/dL</td></tr><tr><td>Mixed venous saturation</td><td>65–75%</td></tr></table></div>'),
  ('When it is used', '<ul><li>Right heart catheterization when thermodilution is unreliable, for example with a shunt or severe tricuspid regurgitation.</li><li>Cross-checking a thermodilution value that does not fit the clinical picture.</li></ul>'),
  ('Limits', '<ul><li>Assumed VO₂ is the main source of error. Use measured VO₂ (indirect calorimetry) when accuracy matters.</li><li>The mixed venous sample must come from the pulmonary artery. A right atrial sample can be contaminated by a shunt.</li></ul>'),
 ],
 related=['oxygen-delivery', 'qp-qs', 'bsa-ci'],
),
# ---------------------------------------------------------------- Qp:Qs
dict(
 slug='qp-qs', name='Qp:Qs shunt', short='Shunt fraction from oximetry',
 title='Qp:Qs Shunt Ratio Calculator – Oximetry Run',
 h1='Qp:Qs Shunt Ratio Calculator',
 desc='Free Qp:Qs calculator: shunt ratio and shunt fraction from oxygen saturations in the SVC, IVC, pulmonary artery and systemic arteries. Includes the Flamm mixed venous formula.',
 lead='Calculate the pulmonary to systemic flow ratio (Qp:Qs) from oxygen saturations measured during a cardiac catheterization oximetry run.',
 groups=[('Saturations (%)', [f('sao2', 'Systemic arterial (SaO₂)', '%', 'e.g. 97'),
                               f('pa', 'Pulmonary artery (SpaO₂)', '%', 'e.g. 82'),
                               f('pv', 'Pulmonary vein (SpvO₂)', '%', 'e.g. 98', True, 'If blank: SaO₂ when ≥95%, otherwise 98%.')]),
         ('Mixed venous saturation', [f('svc', 'SVC saturation', '%', 'e.g. 70'),
                                      f('ivc', 'IVC saturation', '%', 'e.g. 78'),
                                      f('mv', 'Mixed venous (SmvO₂), or use SVC + IVC', '%', 'e.g. 72'),
                                      f('qs', 'Systemic flow (Qs)', 'L/min', 'e.g. 5.0', True, 'Gives pulmonary flow and shunt flow.')])],
 js=r"""
Calc.init({compute:function(v){
  var I=Calc.isNum,mv,flamm=false;
  if(I(v.svc)&&I(v.ivc)){mv=(3*v.svc+v.ivc)/4;flamm=true}else mv=v.mv;
  if(!I(v.sao2)||!I(mv)||!I(v.pa))return{need:'Enter arterial, pulmonary artery and mixed venous (or SVC and IVC) saturations.'};
  var pvAssumed=!I(v.pv),pv=pvAssumed?(v.sao2>=95?v.sao2:98):v.pv;
  var num=v.sao2-mv,den=pv-v.pa;
  if(num<=0||den<=0)return{need:'Arterial saturation must exceed mixed venous saturation, and pulmonary vein saturation must exceed PA saturation.'};
  var q=num/den,rows=[],fl;
  if(q<0.8)fl={t:'Net right-to-left',c:'warn'};else if(q<=1.2)fl={t:'No significant shunt',c:'ok'};else if(q<1.5)fl={t:'Small left-to-right',c:'warn'};else if(q<=2)fl={t:'Significant left-to-right',c:'bad'};else fl={t:'Large left-to-right',c:'bad'};
  rows.push({label:'Qp:Qs',val:q,unit:'',dec:2,flag:fl,primary:true,normTxt:'1.0 (no shunt)'});
  if(q>=1)rows.push({label:'Left-to-right shunt fraction',sub:'(Qp − Qs) ÷ Qp',val:(1-1/q)*100,unit:'% of pulmonary flow',dec:0});
  else rows.push({label:'Right-to-left shunt fraction',sub:'(Qs − Qp) ÷ Qs',val:(1-q)*100,unit:'% of systemic flow',dec:0});
  rows.push({label:'Mixed venous saturation used',val:mv,unit:'%',dec:1,sub:flamm?'Flamm: (3 × SVC + IVC) ÷ 4':'entered'});
  rows.push({label:'Pulmonary vein saturation used',val:pv,unit:'%',dec:0,sub:pvAssumed?'assumed':'entered'});
  if(I(v.qs)&&v.qs>0){rows.push({label:'Pulmonary flow (Qp)',val:q*v.qs,unit:'L/min',dec:2});rows.push({label:'Net shunt flow (Qp − Qs)',val:q*v.qs-v.qs,unit:'L/min',dec:2});}
  var msg='A ratio of 1.5 or more is the usual threshold for a hemodynamically significant left-to-right shunt (for example atrial septal defect closure when the right heart is volume loaded). Values near 1.0 are within measurement error of no shunt.';
  var cta=q>=1.5?'Shunt physiology is hard to learn from numbers alone. The simulator has post-infarct VSD cases with an oximetry run.':'';
  return{rows:rows,msg:msg,cta:cta,sim:{spo2:v.sao2,svo2:mv,co:I(v.qs)?v.qs:null}};
}});
""",
 cta_h='Practise a post-infarct VSD with an oximetry run',
 cta_t='The simulator models left-to-right shunting, systemic output and how afterload, ventilation and mechanical support change Qp:Qs.',
 info=[
  ('Formulas', '<ul><li><code>Qp:Qs = (SaO₂ − SmvO₂) ÷ (SpvO₂ − SpaO₂)</code></li><li>Mixed venous saturation for an atrial-level shunt (Flamm): <code>(3 × SVC + IVC) ÷ 4</code></li><li>Left-to-right shunt fraction = (Qp − Qs) ÷ Qp = 1 − 1 ÷ (Qp:Qs)</li></ul><p>Saturations replace O₂ contents because the hemoglobin and the 1.34 factor cancel in the ratio. Dissolved oxygen is ignored, which is accurate on room air but less so at high FiO₂.</p>'),
  ('Reading the ratio', '<div class="tw"><table><tr><th>Qp:Qs</th><th>Meaning</th></tr><tr><td>&lt;0.8</td><td>Net right-to-left shunt predominates</td></tr><tr><td>0.8–1.2</td><td>No significant shunt</td></tr><tr><td>1.2–1.5</td><td>Small left-to-right shunt</td></tr><tr><td>1.5–2.0</td><td>Significant left-to-right shunt</td></tr><tr><td>&gt;2.0</td><td>Large shunt</td></tr></table></div>'),
  ('Where to sample', '<ul><li>The mixed venous sample must come from upstream of the shunt. For an atrial septal defect the right atrium is contaminated, so use SVC and IVC (Flamm). For a VSD or PDA the right atrium is usually a fair mixed venous sample.</li><li>If pulmonary vein saturation was not measured, 98% is a common assumption when systemic saturation is low. When systemic saturation is already ≥95%, it is used instead.</li></ul>'),
  ('Limits', '<ul><li>Small sampling errors in saturation make big changes in the ratio, especially with a small arteriovenous difference.</li><li>Samples should be taken close together in time, at steady state, and on stable FiO₂.</li><li>With bidirectional shunting the ratio reports only the net direction.</li></ul>'),
 ],
 related=['fick-cardiac-output', 'pvr', 'oxygen-delivery'],
),
# ---------------------------------------------------------------- AVA
dict(
 slug='aortic-valve-area', name='Aortic valve area', short='Continuity equation',
 title='Aortic Valve Area Calculator – Continuity Equation and DVI',
 h1='Aortic Valve Area Calculator',
 desc='Free aortic valve area calculator using the continuity equation: AVA, dimensionless index, indexed AVA and stroke volume index, with severe aortic stenosis thresholds and low-flow low-gradient flags.',
 lead='Calculate aortic valve area (AVA) with the continuity equation from echocardiographic LVOT diameter and velocity time integrals. Also gives the dimensionless index, indexed AVA and stroke volume index.',
 groups=[('Echo measurements', [f('lvotd', 'LVOT diameter', 'cm', 'e.g. 2.0'),
                                  f('vtilvot', 'LVOT VTI', 'cm', 'e.g. 20'),
                                  f('vtiav', 'Aortic valve VTI', 'cm', 'e.g. 80'),
                                  f('mg', 'Mean gradient', 'mmHg', 'e.g. 45', True),
                                  f('vmax', 'Peak velocity (Vmax)', 'm/s', 'e.g. 4.2', True)]),
         ('Body size', [body_fields('Optional: gives AVA index and stroke volume index.')]),
         ('Catheterization (optional)', [f('co', 'Cardiac output', 'L/min', 'e.g. 4.5', True, 'With a gradient, gives the Hakki estimate.'),
                                           f('grad', 'Mean or peak-to-peak gradient', 'mmHg', 'e.g. 40', True)])],
 js=r"""
Calc.init({compute:function(v){
  var I=Calc.isNum,b=Calc.body(v),rows=[],m=[];
  var hasEcho=I(v.lvotd)&&I(v.vtilvot)&&I(v.vtiav)&&v.vtiav>0&&v.lvotd>0;
  var hasCath=I(v.co)&&I(v.grad)&&v.grad>0;
  if(!hasEcho&&!hasCath)return{need:'Enter LVOT diameter, LVOT VTI and aortic valve VTI.'};
  var ava,svi,cta='';
  if(hasEcho){
    var area=Math.PI*Math.pow(v.lvotd/2,2),sv=area*v.vtilvot,dvi=v.vtilvot/v.vtiav;
    ava=sv/v.vtiav;
    var fl=ava<=1?{t:'Severe range',c:'bad'}:ava<=1.5?{t:'Moderate range',c:'warn'}:{t:'Not severe',c:'ok'};
    rows.push({label:'Aortic valve area (continuity)',val:ava,unit:'cm²',dec:2,flag:fl,primary:true,normTxt:'3.0–4.0 (severe ≤1.0)'});
    rows.push({label:'Dimensionless index (VTI ratio)',val:dvi,unit:'',dec:2,flag:dvi<=0.25?{t:'Severe range',c:'bad'}:{t:'Not severe',c:'ok'},normTxt:'≥0.5 (severe ≤0.25)'});
    if(I(b.bsa)){
      rows.push({label:'Indexed AVA',val:ava/b.bsa,unit:'cm²/m²',dec:2,flag:ava/b.bsa<=0.6?{t:'Severe range',c:'bad'}:{t:'Not severe',c:'ok'},normTxt:'severe ≤0.6'});
      svi=sv/b.bsa;
      rows.push({label:'Stroke volume index',val:svi,unit:'mL/m²',dec:0,range:[35,null],sub:'low flow if <35'});
    }
    rows.push({label:'LVOT area',val:area,unit:'cm²',dec:2});
    rows.push({label:'Stroke volume (LVOT)',val:sv,unit:'mL',dec:0});
    if(I(v.mg))m.push('Mean gradient '+v.mg+' mmHg ('+(v.mg>=40?'severe range, ≥40':'below 40')+').');
    if(I(v.vmax))m.push('Peak velocity '+v.vmax+' m/s ('+(v.vmax>=4?'severe range, ≥4.0':'below 4.0')+').');
    if(ava<=1&&I(v.mg)&&v.mg<40)m.push('<b>AVA ≤1.0 cm² with a mean gradient below 40 mmHg:</b> check for low flow (stroke volume index <35 mL/m²) and discordant measurements. Low-flow, low-gradient severe aortic stenosis can occur with reduced or preserved ejection fraction.');
    if(ava<=1)cta='Severe aortic stenosis tolerates tachycardia, vasodilation and loss of sinus rhythm badly. Practise it in the simulator.';
  }
  if(hasCath)rows.push({label:'Aortic valve area (Hakki, cath)',sub:'CO ÷ √gradient',val:v.co/Math.sqrt(v.grad),unit:'cm²',dec:2,flag:v.co/Math.sqrt(v.grad)<=1?{t:'Severe range',c:'bad'}:{t:'Not severe',c:'ok'}});
  return{rows:rows,msg:m.join(' '),cta:cta,sim:{co:hasCath?v.co:null}};
}});
""",
 cta_h='Practise severe aortic stenosis',
 cta_t='In the simulator, AS cases start unfavourable. Heart rate, rhythm, preload and SVR change forward flow and the gradient, as in the OR or ICU.',
 info=[
  ('Formulas', '<ul><li>LVOT area = π × (LVOT diameter ÷ 2)²</li><li>Stroke volume = LVOT area × LVOT VTI</li><li><code>AVA = LVOT area × LVOT VTI ÷ AV VTI</code></li><li>Dimensionless index = LVOT VTI ÷ AV VTI. This avoids the LVOT diameter, which is the largest source of error.</li><li>Hakki (cath): <code>AVA ≈ CO ÷ √gradient</code>, with CO in L/min.</li></ul>'),
  ('Severe aortic stenosis (2020 ACC/AHA, ASE)', '<div class="tw"><table><tr><th>Parameter</th><th>Severe</th></tr><tr><td>Aortic valve area</td><td>≤1.0 cm²</td></tr><tr><td>Indexed AVA</td><td>≤0.6 cm²/m²</td></tr><tr><td>Peak velocity</td><td>≥4.0 m/s</td></tr><tr><td>Mean gradient</td><td>≥40 mmHg</td></tr><tr><td>Dimensionless index</td><td>≤0.25</td></tr><tr><td>Low flow</td><td>stroke volume index &lt;35 mL/m²</td></tr></table></div>'),
  ('Limits', '<ul><li>LVOT diameter is squared, so a 1 mm error changes the area by about 10%.</li><li>Measure the LVOT diameter and the LVOT VTI at the same site, and align the Doppler beam with the flow.</li><li>Atrial fibrillation: average several beats. Significant aortic regurgitation or a very small valve can distort the result.</li></ul>'),
 ],
 related=['mitral-valve-area', 'bsa-ci', 'svr'],
),
# ---------------------------------------------------------------- MVA
dict(
 slug='mitral-valve-area', name='Mitral valve area', short='Pressure half-time',
 title='Mitral Valve Area Calculator – Pressure Half-Time (220/PHT)',
 h1='Mitral Valve Area Calculator',
 desc='Free mitral valve area calculator from the pressure half-time (MVA = 220 / PHT), with the Hakki catheterization estimate and mitral stenosis severity thresholds.',
 lead='Estimate mitral valve area from the Doppler pressure half-time (220 ÷ PHT), or from cardiac output and mean gradient with the Hakki formula.',
 groups=[('Echo', [f('pht', 'Pressure half-time (PHT)', 'ms', 'e.g. 220')]),
         ('Catheterization (optional)', [f('co', 'Cardiac output', 'L/min', 'e.g. 4.5', True),
                                           f('mg', 'Mean transmitral gradient', 'mmHg', 'e.g. 10', True)])],
 js=r"""
Calc.init({compute:function(v){
  var I=Calc.isNum,rows=[],cta='';
  var hasP=I(v.pht)&&v.pht>0,hasC=I(v.co)&&v.co>0&&I(v.mg)&&v.mg>0;
  if(!hasP&&!hasC)return{need:'Enter the pressure half-time.'};
  function flag(a){return a<=1?{t:'Very severe',c:'bad'}:a<=1.5?{t:'Severe',c:'bad'}:a<4?{t:'Mild–moderate',c:'warn'}:{t:'Normal',c:'ok'}}
  if(hasP){var a=220/v.pht;rows.push({label:'Mitral valve area (PHT)',sub:'220 ÷ PHT',val:a,unit:'cm²',dec:2,flag:flag(a),primary:true,normTxt:'4.0–6.0'});if(a<=1.5)cta='Mitral stenosis is poorly tolerated with fast rates and atrial fibrillation. The simulator has mitral stenosis cases, including pregnancy and the nitric oxide trap.'}
  if(hasC){var h=v.co/Math.sqrt(v.mg);rows.push({label:'Mitral valve area (Hakki, cath)',sub:'CO ÷ √gradient',val:h,unit:'cm²',dec:2,flag:flag(h),primary:!hasP,normTxt:'4.0–6.0'});}
  var msg='ACC/AHA 2020 defines severe mitral stenosis as MVA ≤1.5 cm² (PHT ≥150 ms). ASE grades 1.0–1.5 cm² as moderate and ≤1.0 cm² as severe, so state which scheme you use.';
  return{rows:rows,msg:msg,cta:cta,sim:{co:hasC?v.co:null}};
}});
""",
 cta_h='Practise mitral stenosis cases',
 cta_t='In the simulator, heart rate, atrial fibrillation, volume and pulmonary vasodilators change the transmitral gradient, wedge pressure and oxygenation.',
 info=[
  ('Formulas', '<ul><li><code>MVA = 220 ÷ PHT</code> (cm², PHT in ms)</li><li>PHT is the time for the peak E-wave pressure gradient to fall by half. Pressure falls to half when velocity falls to 70% of its peak.</li><li>Hakki: <code>MVA ≈ CO ÷ √mean gradient</code>, with CO in L/min. It works best at heart rates 60–100.</li></ul>'),
  ('Severity', '<div class="tw"><table><tr><th>Measure</th><th>ACC/AHA 2020 severe</th></tr><tr><td>MVA</td><td>≤1.5 cm²</td></tr><tr><td>PHT</td><td>≥150 ms</td></tr><tr><td>Normal MVA</td><td>4–6 cm²</td></tr></table></div>'),
  ('Limits', '<ul><li>PHT is not valid immediately after balloon valvuloplasty, with significant aortic regurgitation, after mitral valve replacement, or with abnormal LV compliance.</li><li>Fast heart rates shorten diastole and make the half-time hard to trace. In atrial fibrillation, average several beats.</li><li>Use planimetry on 2D or 3D echo when PHT is unreliable.</li></ul>'),
 ],
 related=['aortic-valve-area', 'pvr', 'bsa-ci'],
),
# ---------------------------------------------------------------- DO2
dict(
 slug='oxygen-delivery', name='Oxygen delivery', short='DO₂, CaO₂ and extraction',
 title='Oxygen Delivery (DO₂) Calculator – CaO₂, DO₂I and O₂ Extraction',
 h1='Oxygen Delivery (DO₂) Calculator',
 desc='Free oxygen delivery calculator: arterial oxygen content (CaO₂), DO₂ and DO₂I from hemoglobin, saturation and cardiac output, plus oxygen extraction ratio and VO₂ from SvO₂.',
 lead='Calculate arterial oxygen content, oxygen delivery (DO₂), indexed delivery (DO₂I) and, with SvO₂, oxygen consumption and extraction.',
 groups=[('Oxygen content', [f('hb', 'Hemoglobin', 'g/dL', 'e.g. 10'),
                              f('sao2', 'Arterial O₂ saturation (SaO₂)', '%', 'e.g. 98'),
                              f('pao2', 'PaO₂', 'mmHg', 'e.g. 100', True, 'Adds the dissolved O₂ term.')]),
         ('Flow and consumption', [f('co', 'Cardiac output (CO)', 'L/min', 'e.g. 5.0'),
                                    f('svo2', 'Mixed venous saturation (SvO₂)', '%', 'e.g. 65', True, 'Gives VO₂ and extraction ratio.'),
                                    f('vo2', 'Measured VO₂', 'mL/min', 'e.g. 250', True, 'Used if SvO₂ is blank.'),
                                    body_fields('Optional: gives DO₂I.')])],
 js=r"""
Calc.init({compute:function(v){
  var I=Calc.isNum,b=Calc.body(v),rows=[],msg='',cta='';
  if(!I(v.hb)||!I(v.sao2))return{need:'Enter hemoglobin and arterial saturation (and cardiac output for delivery).'};
  var ca=1.34*v.hb*v.sao2/100+(I(v.pao2)?0.003*v.pao2:0);
  rows.push({label:'Arterial O₂ content (CaO₂)',val:ca,unit:'mL/dL',dec:1,range:[16,22],primary:!(I(v.co)&&v.co>0)});
  if(I(v.co)&&v.co>0){
    var d=v.co*ca*10;
    rows.unshift({label:'Oxygen delivery (DO₂)',val:d,unit:'mL/min',dec:0,range:[900,1100],primary:true});
    if(I(b.bsa))rows.splice(1,0,{label:'Indexed delivery (DO₂I)',val:d/b.bsa,unit:'mL/min/m²',dec:0,range:[500,600]});
    var vo2=null,cv=null;
    if(I(v.svo2)){cv=1.34*v.hb*v.svo2/100;vo2=v.co*(ca-cv)*10;rows.push({label:'Mixed venous O₂ content (CvO₂)',val:cv,unit:'mL/dL',dec:1});rows.push({label:'Oxygen consumption (VO₂, Fick)',val:vo2,unit:'mL/min',dec:0,range:[200,300]});}
    else if(I(v.vo2)&&v.vo2>0)vo2=v.vo2;
    if(vo2!=null){var er=vo2/d*100;rows.push({label:'Oxygen extraction ratio',val:er,unit:'%',dec:0,range:[22,32]});rows.push({label:'DO₂ : VO₂ ratio',val:d/vo2,unit:'',dec:1,normTxt:'≥5 : 1'});if(er>40)msg='Extraction above about 40% means delivery is falling short of demand. Look for anemia, low flow or hypoxemia, and for lactate or SvO₂ trends.';}
    if(d<900)cta='Low delivery is fixed at the bedside by raising flow, hemoglobin or saturation. Try it on the simulator monitor.';
  }
  return{rows:rows,msg:msg,cta:cta,sim:{hb:v.hb,spo2:v.sao2,svo2:v.svo2,co:v.co,ci:(I(v.co)&&I(b.bsa))?v.co/b.bsa:null}};
}});
""",
 cta_h='Practise restoring oxygen delivery',
 cta_t='In the simulator, hemorrhage, anemia, hypoxemia and low output change delivery. Transfuse, change the ventilator, add inotropes or start ECMO and watch SvO₂ and lactate respond.',
 info=[
  ('Formulas', '<ul><li><code>CaO₂ = 1.34 × Hb × SaO₂ + 0.003 × PaO₂</code> (mL/dL; SaO₂ as a fraction)</li><li><code>DO₂ = CO × CaO₂ × 10</code> (mL/min, CO in L/min). DO₂I = DO₂ ÷ BSA.</li><li><code>VO₂ = CO × (CaO₂ − CvO₂) × 10</code> (Fick). Extraction ratio = VO₂ ÷ DO₂.</li><li>The venous content leaves out the dissolved O₂ term, which is small.</li></ul>'),
  ('Typical values', '<div class="tw"><table><tr><th>Measure</th><th>Typical</th></tr><tr><td>CaO₂</td><td>16–22 mL/dL</td></tr><tr><td>DO₂</td><td>900–1100 mL/min</td></tr><tr><td>DO₂I</td><td>500–600 mL/min/m²</td></tr><tr><td>VO₂</td><td>200–300 mL/min (about 120–160 mL/min/m²)</td></tr><tr><td>Extraction ratio</td><td>22–32%</td></tr></table></div>'),
  ('Three levers', '<p>Delivery depends on hemoglobin, saturation and cardiac output. Hemoglobin is the one that is easy to forget: at a given flow, halving hemoglobin roughly halves delivery.</p>'),
  ('Limits', '<ul><li>These are whole-body values. Regional delivery and microcirculatory problems are not captured.</li><li>Pulse oximetry saturation can differ from co-oximetry, especially with carboxyhemoglobin, methemoglobin or low perfusion.</li></ul>'),
 ],
 related=['fick-cardiac-output', 'bsa-ci', 'svr'],
),
# ---------------------------------------------------------------- BSA / CI
dict(
 slug='bsa-ci', name='BSA, cardiac index and stroke volume', short='BSA, CI, SV, SVI and CPO',
 title='BSA, Cardiac Index & Stroke Volume Calculator',
 h1='BSA, Cardiac Index and Stroke Volume Calculator',
 desc='Free calculator for body surface area (Mosteller and DuBois), cardiac index, stroke volume, stroke volume index, MAP, pulse pressure and cardiac power output.',
 lead='Index cardiac output to body size and derive stroke volume, MAP, pulse pressure and cardiac power output in one place.',
 groups=[('Body size', [body_fields('Used for body surface area.', keep=True)]),
         ('Hemodynamics', [f('co', 'Cardiac output (CO)', 'L/min', 'e.g. 5.0'),
                            f('hr', 'Heart rate', 'bpm', 'e.g. 75'),
                            f('sbp', 'Systolic BP', 'mmHg', 'e.g. 120'),
                            f('dbp', 'Diastolic BP', 'mmHg', 'e.g. 70'),
                            f('map', 'MAP', 'mmHg', 'e.g. 85')])],
 js=r"""
Calc.init({compute:function(v){
  var I=Calc.isNum,b=Calc.body(v),rows=[],map=v.map,msg='';
  if(!I(map)&&I(v.sbp)&&I(v.dbp))map=v.dbp+(v.sbp-v.dbp)/3;
  if(I(b.bsa)){
    rows.push({label:'BSA (Mosteller)',val:b.bsa,unit:'m²',dec:2,primary:true,normTxt:'1.7–2.0 (adult)'});
    rows.push({label:'BSA (DuBois)',val:0.007184*Math.pow(b.wt,0.425)*Math.pow(b.ht,0.725),unit:'m²',dec:2});
  }
  var hasCO=I(v.co)&&v.co>0;
  if(hasCO&&I(b.bsa))rows.push({label:'Cardiac index',val:v.co/b.bsa,unit:'L/min/m²',dec:2,range:[2.5,4],primary:rows.length===0});
  if(hasCO&&I(v.hr)&&v.hr>0){
    var sv=v.co/v.hr*1000;
    rows.push({label:'Stroke volume',val:sv,unit:'mL',dec:0,range:[60,100]});
    if(I(b.bsa))rows.push({label:'Stroke volume index',val:sv/b.bsa,unit:'mL/m²',dec:0,range:[33,47]});
  }
  if(I(map)&&hasCO){var cpo=map*v.co/451;rows.push({label:'Cardiac power output',sub:'MAP × CO ÷ 451',val:cpo,unit:'W',dec:2,flag:cpo<0.6?{t:'Low',c:'bad'}:{t:'Not low',c:'ok'},normTxt:'about 1.0 (low <0.6)'});}
  if(I(map))rows.push({label:'MAP',val:map,unit:'mmHg',dec:0,range:[65,100]});
  if(I(v.sbp)&&I(v.dbp))rows.push({label:'Pulse pressure',val:v.sbp-v.dbp,unit:'mmHg',dec:0,range:[30,50]});
  if(!rows.length)return{need:'Enter height and weight, and any hemodynamic values you have.'};
  if(hasCO&&!I(b.bsa))msg='Add height and weight to get the indexed values.';
  return{rows:rows,msg:msg,sim:{co:hasCO?v.co:null,ci:(hasCO&&I(b.bsa))?v.co/b.bsa:null,hr:v.hr,sbp:v.sbp,dbp:v.dbp,map:map}};
}});
""",
 cta_h='Watch indexed flow change in real time',
 cta_t='Every case in the simulator starts with a patient, a monitor and a problem. Treat it and watch cardiac index, MAP and SVR respond.',
 info=[
  ('Formulas', '<ul><li>BSA (Mosteller) = √(height cm × weight kg ÷ 3600)</li><li>BSA (DuBois) = 0.007184 × weight<sup>0.425</sup> × height<sup>0.725</sup></li><li>Cardiac index = CO ÷ BSA. Stroke volume = CO ÷ heart rate × 1000. SVI = SV ÷ BSA.</li><li>MAP ≈ diastolic + (systolic − diastolic) ÷ 3. Pulse pressure = systolic − diastolic.</li><li>Cardiac power output (W) = MAP × CO ÷ 451.</li></ul>'),
  ('Typical values', '<div class="tw"><table><tr><th>Measure</th><th>Typical</th></tr><tr><td>Cardiac index</td><td>2.5–4.0 L/min/m²</td></tr><tr><td>Stroke volume</td><td>60–100 mL</td></tr><tr><td>Stroke volume index</td><td>33–47 mL/m²</td></tr><tr><td>Cardiac power output</td><td>about 1.0 W at rest; below 0.6 W signals severe pump failure in cardiogenic shock</td></tr></table></div>'),
  ('Limits', '<ul><li>BSA formulas are less accurate at extremes of body size. Mosteller and DuBois usually agree within a few percent in adults.</li><li>Indexed ranges assume a resting adult. Pediatric and pregnancy values differ.</li></ul>'),
 ],
 related=['svr', 'fick-cardiac-output', 'oxygen-delivery'],
),
]

BY_SLUG = {p['slug']: p for p in PAGES}

SUBFORM = ('<form class="card sub" id="sub" novalidate><h2>Get new calculators and cases</h2>'
           '<p>Occasional email when new tools are added. No spam.</p>'
           '<div class="subrow"><input type="email" id="subEmail" placeholder="you@hospital.org" autocomplete="email" aria-label="Email address">'
           '<input type="text" id="subHp" class="hp" tabindex="-1" autocomplete="off" aria-hidden="true">'
           '<button class="btn pri" type="submit">Notify me</button></div><p id="subMsg" aria-live="polite"></p></form>\n')

DISC = ('For education only. These calculators are not a substitute for clinical judgment, institutional protocols or the product labeling of any device. '
        'Values are computed in your browser and are not stored or sent, unless you click Open the simulator, which passes them to the simulator in the page address. '
        'We count anonymous page views (page and referring site only; no cookies, no values).')


def cta_url(slug):
    return '/?utm_source=calculators&amp;utm_medium=%s&amp;utm_campaign=sim_cta&amp;from=%s' % (slug, slug)


def head(title, desc, path, extra_ld=''):
    url = SITE + path
    return ('<!DOCTYPE html>\n<html lang="en"><head>\n<meta charset="utf-8">\n'
            '<meta name="viewport" content="width=device-width,initial-scale=1">\n'
            '<title>%(t)s | PF Hemodynamics</title>\n<meta name="color-scheme" content="dark">\n'
            '<meta name="description" content="%(d)s">\n<link rel="canonical" href="%(u)s">\n'
            '<meta property="og:type" content="website"><meta property="og:url" content="%(u)s">\n'
            '<meta property="og:title" content="%(t)s"><meta property="og:description" content="%(d)s">\n'
            '<meta name="twitter:card" content="summary">\n'
            '<link rel="stylesheet" href="/calculators/calc.css?v=%(v)s">\n%(ld)s</head><body>\n'
            % dict(t=html.escape(title, True), d=html.escape(desc, True), u=url, ld=extra_ld, v=VER))


def top():
    return ('<header class="top"><a class="brand" href="/">PF <b>Hemodynamics</b></a>'
            '<nav><a href="/waveforms/">Waveform trainer</a><a href="/calculators/">All calculators</a></nav></header>\n')


def foot():
    return ('<footer>© 2026 Paul Frank MD · <a href="/">Hemodynamics Simulator</a> · '
            '<a href="/calculators/">Calculators</a> · <a href="/waveforms/">Waveform trainer</a></footer>\n')


def ld(name, path, desc, crumbs):
    items = [{'@type': 'ListItem', 'position': i + 1, 'name': n, 'item': SITE + u} for i, (n, u) in enumerate(crumbs)]
    app = {'@context': 'https://schema.org', '@type': 'WebApplication', 'name': name, 'url': SITE + path,
           'description': desc, 'applicationCategory': 'EducationalApplication', 'operatingSystem': 'Web browser',
           'isAccessibleForFree': True, 'author': {'@type': 'Person', 'name': 'Paul Frank MD'}}
    bc = {'@context': 'https://schema.org', '@type': 'BreadcrumbList', 'itemListElement': items}
    return ''.join('<script type="application/ld+json">%s</script>\n' % json.dumps(x, ensure_ascii=False) for x in (app, bc))


def build_page(p):
    path = '/calculators/%s/' % p['slug']
    h = head(p['title'], p['desc'], path, ld(p['title'], path, p['desc'], [('Home', '/'), ('Calculators', '/calculators/'), (p['name'], path)]))
    h += top()
    h += '<main class="wrap">\n<nav class="crumb"><a href="/">Home</a> › <a href="/calculators/">Calculators</a> › %s</nav>\n' % p['name']
    h += '<h1>%s</h1>\n<p class="lead">%s</p>\n' % (p['h1'], p['lead'])
    h += '<div class="two">\n<section class="card" aria-label="Inputs">\n'
    for title, fields in p['groups']:
        fields = [x for x in fields if x]
        if not fields:
            continue
        h += '<h2>%s</h2>\n<div class="grid">%s</div>\n' % (title, ''.join(fields))
    h += '<div class="acts"><button class="btn" id="clear" type="button">Clear</button></div>\n</section>\n'
    h += ('<section class="card" aria-live="polite"><h2>Results</h2><div id="out"></div><p id="msg"></p>'
          '<div class="acts"><button class="btn" id="copy" type="button">Copy results</button></div></section>\n</div>\n')
    h += ('<section class="cta"><div><h2>%s</h2><p id="ctaDyn"></p><p>%s</p></div>'
          '<a class="btn pri" id="simBtn" href="%s" data-href="%s">Open the simulator</a></section>\n' % (p['cta_h'], p['cta_t'], cta_url(p['slug']), cta_url(p['slug'])))
    h += SUBFORM
    h += '<section class="info">\n'
    for t, body in p['info']:
        h += '<details><summary>%s</summary>\n%s\n</details>\n' % (t, body)
    h += '<h2>Related calculators</h2><div class="more">%s</div>\n</section>\n' % ''.join(
        '<a href="/calculators/%s/">%s</a>' % (s, BY_SLUG[s]['name']) for s in p['related'])
    h += '<p class="disc">%s</p>\n</main>\n' % DISC
    h += foot()
    h += '<script src="/calculators/calc.js?v=' + VER + '"></script>\n<script>%s</script>\n</body></html>\n' % p['js']
    return h


def build_hub():
    path = '/calculators/'
    title = 'Hemodynamic Calculators for Anesthesia and Critical Care'
    desc = 'Free hemodynamic calculators: SVR, PVR, Fick cardiac output, Qp:Qs shunt, aortic and mitral valve area, oxygen delivery, BSA and cardiac index. Runs in your browser.'
    h = head(title, desc, path, ld(title, path, desc, [('Home', '/'), ('Calculators', path)]))
    h += top()
    h += '<main class="wrap">\n<nav class="crumb"><a href="/">Home</a> › Calculators</nav>\n<h1>Hemodynamic Calculators</h1>\n'
    h += ('<p class="lead">Free, fast calculators for anesthesiology, critical care, cardiology and cardiac surgery. '
          'Every result shows the formula, the normal range and the limits of the method.</p>\n<div class="cards">\n')
    for p in PAGES:
        h += '<a href="/calculators/%s/"><b>%s</b><span>%s</span></a>\n' % (p['slug'], p['name'], p['short'])
    h += '</div>\n'
    h += ('<section class="cta"><div><h2>Put the numbers to work</h2><p>The Hemodynamics Simulator is a realistic ICU and OR bedside monitor with 50+ case types. '
          'Treat the patient and watch the same variables change. %s</p></div>'
          '<a class="btn pri" href="%s">Open the simulator</a></section>\n' % (SIM_INTRO, cta_url('hub')))
    h += SUBFORM
    h += '<p class="disc">%s</p>\n</main>\n' % DISC
    h += foot() + '<script src="/calculators/calc.js?v=' + VER + '"></script>\n</body></html>\n'
    return h


def write(path, text):
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, 'w', encoding='utf-8') as fh:
        fh.write(text)


def main():
    write(os.path.join(OUT, 'calc.css'), CSS.strip() + '\n')
    write(os.path.join(OUT, 'calc.js'), JS.strip() + '\n')
    write(os.path.join(OUT, 'index.html'), build_hub())
    for p in PAGES:
        write(os.path.join(OUT, p['slug'], 'index.html'), build_page(p))
    urls = ['/'] + ['/calculators/'] + ['/calculators/%s/' % p['slug'] for p in PAGES] + ['/waveforms/', '/echo/']
    LASTMODS = {'/echo/': '2026-12-30'}   # pages changed since LASTMOD
    sm = '<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'
    for u in urls:
        sm += '  <url><loc>%s%s</loc><lastmod>%s</lastmod></url>\n' % (SITE, u, LASTMODS.get(u, LASTMOD))
    sm += '</urlset>\n'
    write(os.path.join(ROOT, 'sitemap.xml'), sm)
    print('built', len(PAGES), 'calculators')


if __name__ == '__main__':
    main()
