import importlib.util,itertools
from pathlib import Path
from fractions import Fraction as F
s=importlib.util.spec_from_file_location('m',Path(__file__).with_name('MMM-MICRO-036-CODE.py'));m=importlib.util.module_from_spec(s);s.loader.exec_module(m)
g={}
for a in itertools.product(range(6),repeat=4):
 if sum(a)!=10:continue
 labels=[[1]*i+[0]*(5-i) for i in a]
 pairs=sum(x==y for s in labels for x,y in itertools.combinations(s,2))
 h=F(sum(len(set(t))==1 for t in itertools.product(*labels)),625)
 g.setdefault(pairs,[]).append(h)
r=m.run();assert r['allocations']==sum(map(len,g.values()))
for a in r['groups']:
 t=g[a['within_stratum_matching_pairs']];assert (a['count'],F(a['min']),F(a['max']))==(len(t),min(t),max(t))
print('PASS: explicit 625 stratified draws per allocation; pair counts and homogeneous extrema agree.')
