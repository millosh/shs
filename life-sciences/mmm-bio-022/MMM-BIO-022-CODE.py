"""Four-state anonymous stochastic matrices, integer rows and columns of sum four."""
from itertools import product
from collections import Counter,defaultdict
import json
def solve():
 rows=[]
 for i in range(4):
  rs=[]
  for v in product(range(3),repeat=3):
   if sum(v)!=2:continue
   it=iter(v);rs.append(tuple(2 if j==i else next(it) for j in range(4)))
  rows.append(rs)
 groups=defaultdict(Counter);w={};n=0
 for M in product(*rows):
  if any(sum(M[i][j] for i in range(4))!=4 for j in range(4)):continue
  n+=1;diag2=tuple(sum(M[i][j]*M[j][i] for j in range(4)) for i in range(4))
  curr=sum(abs(M[i][j]-M[j][i]) for i in range(4) for j in range(i+1,4))
  key=str(diag2);groups[key][curr]+=1;w.setdefault((key,curr),M)
 ambiguous=[k for k in sorted(groups) if len(groups[k])>1];mixed=[k for k in sorted(groups) if 0 in groups[k] and len(groups[k])>1]
 key=mixed[0] if mixed else ambiguous[0]
 return {'matrices':n,'classes':len(groups),'different_current_classes':len(ambiguous),'reversible_and_nonreversible_classes':len(mixed),'rows':[{'diag2_numerator':k,'current_numerator_histogram':dict(sorted(v.items()))} for k,v in sorted(groups.items())],'witness':{'key':key,'low_current':min(groups[key]),'high_current':max(groups[key]),'low_matrix':w[key,min(groups[key])],'high_matrix':w[key,max(groups[key])]}}
if __name__=='__main__':print(json.dumps(solve(),indent=2,sort_keys=True))
