import unittest,runpy,math,itertools,collections
m=runpy.run_path('MMM-MAT-025-CODE.py');r=m['calculate']()
class Oracle(unittest.TestCase):
 def test_survival_counts(self):
    # Number with all four ray blocker counts >=b.
    tail=[sum(math.comb(3,i) for i in range(b,4))**4 for b in range(5)]
    self.assertEqual(r['min_blocker_hist'],{str(b):tail[b]-tail[b+1] for b in range(4)})
 def test_joint_histogram(self):
    # All rays have at least b blockers; split immediate occupancy separately.
    def tail(n,b):
     near=sum(math.comb(2,j) for j in range(3) if j+1>=b)
     empty=sum(math.comb(2,j) for j in range(3) if j>=b)
     return math.comb(4,n)*near**n*empty**(4-n)
    h={f'{n},{b}':tail(n,b)-tail(n,b+1) for n in range(5) for b in range(4) if tail(n,b)>tail(n,b+1)}
    self.assertEqual(r['histogram'],h)
 def test_witness(self):
    self.assertEqual(r['near_occupancy_ranges']['4'],[1,2,3])
    self.assertEqual(r['min_blocker_hist']['3'],1)
if __name__=='__main__':unittest.main()
