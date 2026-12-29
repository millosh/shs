import unittest,runpy,collections
m=runpy.run_path('MMM-MAT-024-CODE.py');r=m['calculate']()
def component(s):
 # Union all adjacent pairs by set merging.
 parts=[{p} for p in s]
 for p in s:
  for q in s:
   if sum(abs(a-b) for a,b in zip(p,q))==1:
    a=next(a for a in parts if p in a);b=next(a for a in parts if q in a)
    if a is not b:parts.remove(a);parts.remove(b);parts.append(a|b)
 return len(parts)==1
def run_count(s,axis,sgn):
 values=[(p[1-axis],sgn*p[axis]) for p in s];bottom=min(y for x,y in values);ans=0
 for x in {x for x,y in values}:
    col=sorted(y for xx,y in values if xx==x)
    ans+=int(col[0]>bottom)+sum(b-a>1 for a,b in zip(col,col[1:]))
 return ans
class Oracle(unittest.TestCase):
 def test_histogram(self):
    hist=collections.Counter()
    for mask in range(1,512):
     s={(i%3,i//3) for i in range(9) if mask>>i&1}
     self.assertEqual(m['connected'](s),component(s))
     if component(s):
      vals=[run_count(s,1,1),run_count(s,0,1),run_count(s,1,-1),run_count(s,0,-1)]
      hist[f'{min(vals)},{max(vals)}']+=1
    self.assertEqual(dict(hist),r['histogram'])
 def test_witness(self):
    s=set(map(tuple,r['witness']['points']))
    vals=[run_count(s,1,1),run_count(s,0,1),run_count(s,1,-1),run_count(s,0,-1)]
    self.assertEqual(sorted(vals),sorted(r['witness']['scores']))
 def test_solid(self):
    self.assertEqual(m['risk']({(x,y) for x in range(3) for y in range(3)}),0)
if __name__=='__main__':unittest.main()
