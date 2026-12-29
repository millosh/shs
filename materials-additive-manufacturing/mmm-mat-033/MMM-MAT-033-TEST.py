import itertools as it,collections as co,math,json,unittest
from pathlib import Path
R=json.loads(Path(__file__).with_name('MMM-MAT-033-RESULTS.json').read_text())
N=[{j for j in range(12) if abs(i//4-j//4)+abs(i%4-j%4)==1} for i in range(12)]
def conn(s):
 if not s:return False
 first=min(s);q=[first];seen={first}
 for u in q:
  for v in N[u]&s-seen:seen.add(v);q.append(v)
 return seen==s
class QC(unittest.TestCase):
 def test_mask_count(self):self.assertEqual(R['mask_count'],math.comb(12,6))
 def test_bitmask_oracle(self):
  g=co.defaultdict(set);counts=co.Counter()
  for bits in range(1<<12):
   if bits.bit_count()!=6:continue
   s={i for i in range(12) if bits>>i&1}
   if not conn(s):continue
   key=(sum(4-len(N[i]&s) for i in s),max(i//4 for i in s)-min(i//4 for i in s)+1,max(i%4 for i in s)-min(i%4 for i in s)+1)
   vals=[]
   for p in it.combinations(s,3):
    a=set(p);b=s-a
    if conn(a) and conn(b):vals.append(sum(len(N[i]&b) for i in a))
   c=min(vals,default=-1);counts[str(c)]+=1;g[key].add(c)
  self.assertEqual(dict(counts),R['cost_counts']);self.assertEqual({k:sorted(v) for k,v in g.items()},{tuple(x['summary']):x['costs'] for x in R['classes']})
 def test_mixed(self):
  self.assertEqual(R['ambiguous'],sum(len(x['costs'])>1 for x in R['classes']))
  self.assertEqual(R['mixed_feasibility_classes'],sum(-1 in x['costs'] and len(x['costs'])>1 for x in R['classes']))
if __name__=='__main__':unittest.main()
