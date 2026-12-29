import math,collections as co,json,unittest
from pathlib import Path
R=json.loads(Path(__file__).with_name('MMM-MAIN-069-RESULTS.json').read_text())
def obs(p,phase,offset):
 # Solve modular congruence using gcd, inverse on reduced residue ring.
 d=math.gcd(p,4)
 if (phase-offset)%d:return (0,)*10
 q=p//d
 j=((phase-offset)//d*pow(4//d,-1,q))%q if q>1 else 0
 return tuple(int(k%q==j) for k in range(10))
class QC(unittest.TestCase):
 def test_modular_oracle(self):
  g=co.defaultdict(set);h=co.defaultdict(set);gc=co.Counter();hc=co.Counter()
  for p in range(2,11):
   for phase in range(p):
    k=obs(p,phase,0);j=(k,obs(p,phase,1));g[k].add(p);h[j].add(p);gc[k]+=1;hc[j]+=1
  self.assertEqual({k:sorted(v) for k,v in g.items()},{tuple(x['observations']):x['periods'] for x in R['cadence4']['map']})
  self.assertEqual({k:sorted(v) for k,v in h.items()},{tuple(map(tuple,x['observations'])):x['periods'] for x in R['dual_phase']['map']})
  self.assertEqual(sum(gc[k] for k,v in g.items() if len(v)>1),R['cadence4']['ambiguous_profiles'])
  self.assertEqual(sum(hc[k] for k,v in h.items() if len(v)>1),R['dual_phase']['ambiguous_profiles'])
 def test_counts(self):
  self.assertEqual(R['total'],54)
  for field in ('cadence4','dual_phase'):
   self.assertEqual(R[field]['ambiguous'],sum(len(x['periods'])>1 for x in R[field]['map']))
 def test_witness(self):
  k=tuple(R['witness']['observations']);self.assertTrue(any(k))
  for p in R['witness']['periods']:self.assertTrue(any(obs(p,phase,0)==k for phase in range(p)))
if __name__=='__main__':unittest.main()
