from itertools import permutations,product
from collections import Counter
import json
def run():
 a=(0,1,2,3); b=(1,2,3,4); rows=[]
 for p in permutations(b):
  ds=tuple(y-x for x,y in zip(a,p))
  tail=sum(abs(sum(s*d for s,d in zip(sign,ds)))>=abs(sum(ds)) for sign in product((-1,1),repeat=4))
  rows.append(dict(b=p,differences=ds,tail_count=tail,total_assignments=16))
 hist=Counter(r['tail_count'] for r in rows)
 return dict(n_pairings=len(rows),fixed_A=a,fixed_B=b,contrast_sum=4,tail_histogram=dict(sorted(hist.items())),min_case=min(rows,key=lambda r:r['tail_count']),max_case=max(rows,key=lambda r:r['tail_count']),rows=rows)
if __name__=='__main__':print(json.dumps(run(),indent=2))
