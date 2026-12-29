import itertools as it,collections as co,json,unittest
from pathlib import Path
R=json.loads(Path(__file__).with_name('MMM-MAT-034-RESULTS.json').read_text())
def connected(m):
 s={i for i in range(9) if m>>i&1};q=[min(s)];seen=set(q)
 for u in q:
  for v in s-seen:
   if abs(u//3-v//3)+abs(u%3-v%3)==1:seen.add(v);q.append(v)
 return seen==s
class QC(unittest.TestCase):
 def test_bitmask_oracle(self):
  masks=[m for m in range(512) if m.bit_count()==3 and connected(m)];g=co.defaultdict(set);counts=co.Counter()
  self.assertEqual(len(masks),R['layer_masks'])
  for a,b,c in it.product(masks,repeat=3):
   j=(a&b).bit_count();k=(b&c).bit_count();m=min(j,k);g[(a|b|c,j+k)].add(m);counts[str(m)]+=1
  ref={(sum(1<<(3*x+y) for x,y in z['union']),z['total_overlap']):z['min_values'] for z in R['classes']}
  self.assertEqual({k:sorted(v) for k,v in g.items()},ref);self.assertEqual(dict(counts),R['min_overlap_counts'])
 def test_class_counts(self):
  self.assertEqual(R['total'],R['layer_masks']**3);self.assertEqual(R['total'],sum(R['min_overlap_counts'].values()))
  self.assertEqual(R['mixed_zero_positive_classes'],sum(0 in z['min_values'] and len(z['min_values'])>1 for z in R['classes']))
 def test_witness(self):
  w=R['witness']
  for m,layers in w['by_min_overlap'].items():
   a,b,c=[set(map(tuple,x)) for x in layers];self.assertEqual(sorted(a|b|c),list(map(tuple,w['union'])))
   j=[len(a&b),len(b&c)];self.assertEqual(sum(j),w['total_overlap']);self.assertEqual(min(j),int(m))
if __name__=='__main__':unittest.main()
