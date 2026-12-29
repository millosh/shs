import runpy,unittest,itertools
from collections import defaultdict,deque
m=runpy.run_path('MMM-MAT-028-CODE.py')
def run_count(bits):return sum(b and (i==0 or not bits[i-1]) for i,b in enumerate(bits))
class Check(unittest.TestCase):
 def test_full_grid_oracle(self):
  # independently enumerate by growing from singleton cells, no mask scan
  current={frozenset([p]) for p in itertools.product(range(4),repeat=2)}
  groups=defaultdict(set);n=0;unequal=0
  while current:
   nxt=set()
   for s in current:
    n+=1
    row=sum(run_count([(x,y) in s for x in range(4)]) for y in range(4))
    col=sum(run_count([(x,y) in s for y in range(4)]) for x in range(4))
    expected=(len(s),2*(row+col),row,col)
    self.assertEqual(m['stats'](s),expected)
    groups[expected[:2]].add(min(row,col));unequal+=row!=col
    for x,y in s:
     for dx,dy in ((1,0),(-1,0),(0,1),(0,-1)):
      a,b=x+dx,y+dy
      if 0<=a<4 and 0<=b<4 and (a,b) not in s:nxt.add(s|{(a,b)})
   current=nxt
  r=m['run']()
  self.assertEqual((n,len(groups),unequal,sum(len(v)>1 for v in groups.values()),max(max(v)-min(v) for v in groups.values())),(r['connected_masks'],r['area_perimeter_cells'],r['orientation_unequal_masks'],r['minimum_run_ambiguous_cells'],r['max_gap']))
 def test_transpose(self):
  s={(0,0),(1,0),(1,1)};a,p,r,c=m['stats'](s);self.assertEqual(m['stats']({(y,x) for x,y in s}),(a,p,c,r))
 def test_witness(self):
  r=m['run']()
  for w in (r['low'],r['high']):
   s={(x,y) for y,line in enumerate(w['grid']) for x,b in enumerate(line) if b=='#'}
   self.assertTrue(m['connected'](s));self.assertEqual(list(m['stats'](s)[:2]),list(r['witness_area_perimeter']))
if __name__=='__main__':unittest.main()
