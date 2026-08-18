from pathlib import Path
p=Path(__file__).resolve().parents[1]/'index.html'
s=p.read_text()
required=['role="tablist"','id="toastRegion"','id="preferenceChart"','id="capacityChart"','id="costChart"','id="mobileActionbar"','Research prototype','Version 4.0']
for x in required: assert x in s, x
for banned in ['What reviewers can do','MIT. See LICENSE','Mesfin Genie','\u2014']:
    assert banned not in s, banned
print('site checks passed')
