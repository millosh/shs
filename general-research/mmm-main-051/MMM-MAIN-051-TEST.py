import unittest,runpy,math
m=runpy.run_path('MMM-MAIN-051-CODE.py');r=m['calculate']()
class Oracle(unittest.TestCase):
 def test_combinatorial(self):
    d={}
    for a in range(7):
     for c in range(5):
      # u=unsupported answers, w=a-c-u wrong resolved answers.
      lo=max(0,a-4);hi=min(2,a-c)
      if not (0<=c<=a and lo<=hi):continue
      n=0
      for u in range(lo,hi+1):
       w=a-c-u
       n+=math.comb(4,c)*math.comb(4-c,w)*math.comb(2,u)
      d[a,c]=(n,lo,hi)
    self.assertEqual({(x['answered'],x['correct']):(x['profiles'],x['unsupported_min'],x['unsupported_max']) for x in r['rows']},d)
 def test_total(self):
    self.assertEqual(sum(x['profiles'] for x in r['rows']),3**4*2**2)
 def test_witness(self):
    x=next(x for x in r['rows'] if x['answered']==4 and x['correct']==2)
    self.assertEqual((x['unsupported_min'],x['unsupported_max']),(0,2))
if __name__=='__main__':unittest.main()
