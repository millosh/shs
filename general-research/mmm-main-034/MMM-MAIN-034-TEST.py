import unittest,runpy,itertools
m=runpy.run_path('MMM-MAIN-034-CODE.py'); D=m['DOCS']; resolve=m['resolve']
class Tests(unittest.TestCase):
 def test_pairwise_oracle(self):
  for k in range(7):
   for rows in itertools.combinations(D,k):
    for j,t in itertools.product('AB',range(4)):
     usable={r for r in rows if r[1]==j and r[2]<=t and r[3]<=t<r[4] and r[5]}
     winners=[r for r in usable if not any(s[5]>r[5] or (s[5]==r[5] and s[3]>r[3]) for s in usable)]
     expected={r[6] for r in winners}
     n,top,label=resolve(rows,j,t)
     self.assertEqual(set(top),{r[0] for r in winners});self.assertEqual(label,next(iter(expected)) if len(expected)==1 else None)
 def test_examples(self):
  self.assertEqual(resolve(D,'A',1),('e',['a'],'x'))
  self.assertEqual(resolve(D,'A',3),('d',['b','f'],None))
  self.assertEqual(resolve(D,'B',3),('d',['c'],'z'))
 def test_partition(self):
  c=m['run']();self.assertEqual(c['cases'],512);self.assertEqual(c['naive_not_top'],sum(c['naive_'+k] for k in ('wrong_jurisdiction','not_effective','documentation_only','lower_priority')))
if __name__=='__main__':unittest.main()
