from itertools import combinations
from fractions import Fraction as F
from runpy import run_path
from pathlib import Path
m=run_path(str(Path(__file__).with_name('MMM-MICRO-034-CODE.py')))
for t,i,d in m['cases']():
 labels=[j for j,n in enumerate(t) for _ in range(n)]
 samples=[]
 for s in combinations(range(12),3):
  idx=sum(1<<k for k in s);lab=sum(1<<v for v in {labels[k] for k in s});samples.append((idx,lab))
 u=v=n=0
 for a,x in samples:
  for b,y in samples:
   h=(x&y).bit_count();u+=h
   if a&b==0:v+=h;n+=1
 assert F(u,len(samples)**2)==i and F(v,n)==d
print('PASS all finite spectra against exhaustive ordered index-subset pairs, independent and disjoint')
