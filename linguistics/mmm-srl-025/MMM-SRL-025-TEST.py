from runpy import run_path
from pathlib import Path
m=run_path(str(Path(__file__).with_name('MMM-SRL-025-CODE.py')));a=m['run']()
rows=[]
for x in range(282):
 for y in range(91):
  if x+y==292:rows.append((x,x*90-y*281))
assert a['intersection']==[min(x for x,d in rows),max(x for x,d in rows)]
assert a['positive_cases']==sum(d>0 for _,d in rows) and a['negative_cases']==sum(d<0 for _,d in rows)
assert a['min_positive']==min(x for x,d in rows if d>0)
print('PASS exact two-by-two integer cell and cross-product enumeration')
