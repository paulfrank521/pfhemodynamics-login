#!/usr/bin/env python3
"""Generates /waveforms/index.html (interactive waveform trainer). Run from the repo root:
   python3 _src/build_waveforms.py   (build_calculators.py also lists it in the sitemap)"""
import os, sys
sys.path.insert(0, os.path.dirname(__file__))
import build_calculators as bc

HERE = os.path.dirname(__file__)
PATH = '/waveforms/'
TITLE = 'Hemodynamic Waveform Trainer: Arterial, CVP, PA and Wedge'
DESC = ('Free interactive quiz to learn invasive pressure waveforms: arterial line, central venous, pulmonary artery '
        'and wedge traces, including damping, aortic stenosis, tamponade and mitral regurgitation.')

INFO = [
 ('How to read an arterial line',
  '<p>Look at the shape before the numbers. A steep upstroke, a peak, a dicrotic notch (aortic valve closure) and a smooth diastolic runoff mean a healthy system with a normal aortic valve. '
  'Slow and late suggests aortic stenosis. Tall with a very low diastolic suggests aortic regurgitation. Variation with the breath points to fluid responsiveness or tamponade.</p>'),
 ('Zeroing, leveling and damping',
  '<p>Level the transducer to the phlebostatic axis (fourth intercostal space, mid-axillary line) and zero it to air. A fast flush test shows damping: about one to two oscillations before the trace settles is optimal; more is underdamped (systolic reads too high) and none is overdamped (systolic reads too low). The mean pressure is the most reliable number in both cases.</p>'),
 ('CVP and wedge waves',
  '<p>The a wave follows the P wave, the c wave is tricuspid closure, the x descent is atrial relaxation, the v wave is atrial filling and the y descent is tricuspid opening. In the wedge trace the same waves occur later because they cross the pulmonary vasculature. Always read pressures at end-expiration.</p>'),
 ('Pulmonary artery catheter insertion',
  '<p>Pressure traces tell you where the tip is. Right atrium: a, c and v waves with low pressure. Right ventricle: tall systolic upstroke with a diastolic near zero. Pulmonary artery: a dicrotic notch and a higher diastolic. Wedge: a damped trace with small a and v waves and a lower mean than the PA diastolic.</p>'),
]

def build():
    css = open(os.path.join(HERE, 'waveforms.css')).read()
    js = open(os.path.join(HERE, 'waveforms.js')).read()
    h = bc.head(TITLE, DESC, PATH, bc.ld(TITLE, PATH, DESC, [('Home', '/'), ('Waveform trainer', PATH)]))
    h = h.replace('</head>', '<style>\n%s</style>\n</head>' % css, 1)
    h += bc.top()
    h += ('<main class="wrap wf">\n<nav class="crumb"><a href="/">Home</a> › Waveform trainer</nav>\n'
          '<h1>Hemodynamic Waveform Trainer</h1>\n'
          '<p class="lead">Name the pressure trace. Arterial line, CVP, pulmonary artery catheter and wedge waveforms, '
          'each with what to look for and why it happens.</p>\n')
    h += ('<div class="tabs" role="tablist"><button type="button" class="tab on" role="tab" data-m="quiz">Quiz</button>'
          '<button type="button" class="tab" role="tab" data-m="learn">Learn</button></div>\n')
    h += ('<section class="card" id="pq" aria-label="Quiz">\n'
          '<div class="flts"><button type="button" class="chip flt on" data-f="all">All</button>'
          '<button type="button" class="chip flt" data-f="art">Arterial</button>'
          '<button type="button" class="chip flt" data-f="cvp">CVP</button>'
          '<button type="button" class="chip flt" data-f="pa">PA catheter</button></div>\n'
          '<div class="qhead"><span id="qline"></span><span class="score" aria-live="polite">'
          'Score<b id="sc">0 / 0</b>Streak<b id="stk">0</b>Best<b id="bst">0</b>'
          '<button type="button" class="chip" id="reset">Reset</button></span></div>\n'
          '<canvas id="qcv" role="img" aria-label="Pressure waveform to identify"></canvas>\n'
          '<div id="opts"></div>\n<div id="res" hidden></div>\n'
          '<button type="button" class="btn pri" id="next" hidden>Next waveform</button>\n</section>\n')
    h += ('<section class="card" id="pl" aria-label="Learn" hidden>\n<div id="llist"></div>\n'
          '<h2 id="ltitle"></h2><div id="lline"></div>\n'
          '<canvas id="lcv" role="img" aria-label="Annotated pressure waveform" style="margin-top:8px"></canvas>\n'
          '<p id="ltell"></p><p id="lwhy"></p>\n</section>\n')
    h += ('<section class="cta"><div><h2>Now treat the patient</h2><p>Tamponade, aortic stenosis, mitral regurgitation and more '
          'run live in the simulator, with the monitor responding to what you do.</p></div>'
          '<a class="btn pri" href="/?utm_source=waveforms&amp;utm_medium=trainer&amp;utm_campaign=sim_cta">Open the simulator</a></section>\n')
    h += '<section class="info">\n'
    for t, body in INFO:
        h += '<details><summary>%s</summary>\n%s\n</details>\n' % (t, body)
    h += ('<h2>Related</h2><div class="more"><a href="/calculators/svr/">SVR calculator</a>'
          '<a href="/calculators/pvr/">PVR calculator</a><a href="/calculators/">All calculators</a></div>\n</section>\n')
    h += ('<p class="disc">For education only. Waveforms are synthetic illustrations generated in your browser, not patient '
          'tracings, and real traces vary with heart rate, vascular tone, catheter and monitor settings.</p>\n</main>\n')
    h += bc.foot()
    h += '<script>\n%s</script>\n</body></html>\n' % js
    return h

if __name__ == '__main__':
    bc.write(os.path.join(bc.ROOT, 'waveforms', 'index.html'), build())
    print('built waveforms')
