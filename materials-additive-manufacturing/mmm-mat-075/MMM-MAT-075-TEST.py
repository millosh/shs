import collections,json,subprocess,sys,itertools
rows=json.loads(subprocess.check_output([sys.executable,'MMM-MAT-075-CODE.py']))
cells=set(itertools.product(range(4),repeat=2))
def touching(a,b):return abs(a[0]-b[0])+abs(a[1]-b[1])==1
family={frozenset([p]) for p in cells}
for n in range(2,9):
 family={s|{q} for s in family for q in cells-s if any(touching(p,q) for p in s)}
 if n<6:continue
 groups=collections.defaultdict(set)
 for s in family:
  A=B=C=0;edges=0
  for (x,y),(u,v) in itertools.combinations(s,2):
   A+=(x-u)**2;B+=(y-v)**2;C+=(x-u)*(y-v);edges+=touching((x,y),(u,v))
  xs,ys=zip(*s)
  groups[max(xs)-min(xs)+1,max(ys)-min(ys)+1,4*n-2*edges,sum(xs),sum(ys),A+B].add((A-B)**2+4*C*C)
 r=next(x for x in rows if x['n']==n)
 assert r['masks']==len(family) and r['classes']==len(groups) and r['varying_anisotropy_classes']==sum(len(v)>1 for v in groups.values())
 if r['witness']:assert set(map(int,r['witness']['discriminant_to_mask']))==groups[tuple(r['witness']['descriptor'])]
print('PASS: connected growth and independent pairwise moment identity for sizes six, seven, eight.')
