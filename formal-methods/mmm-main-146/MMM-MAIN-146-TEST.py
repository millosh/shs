import importlib.util
from pathlib import Path
from itertools import product
from collections import Counter
s=importlib.util.spec_from_file_location('m',Path(__file__).with_name('MMM-MAIN-146-CODE.py'));m=importlib.util.module_from_spec(s);s.loader.exec_module(m)
r=m.run();hist=Counter();target=0;stable=0
for p in product((0,1),repeat=2):
 for y0,y1,y2,y3 in product((0,1),repeat=4):
    b={(0,0):y0,(0,1):y1,(1,0):y2,(1,1):y3}
    q=[{b[x,y] for y in (0,1)} for x in (0,1)]
    e=sum(p[x]!=v for (x,y),v in b.items())
    target+=all(len(k)==1 for k in q);stable+=e==0;hist[e]+=1
assert r['source_sufficient']==sum(hist.values())==64
assert r['target_sufficient']==target==16 and r['same_predictor']==stable==4
assert r['target_error_numerator_over_4_histogram']==dict(sorted(hist.items()))
print('PASS: explicit source predictors and all target maps; exact target sufficiency, stability and error histogram.')
