import runpy,unittest,math
from pathlib import Path
m=runpy.run_path(str(Path(__file__).with_name("MMM-MAT-003-CODE.py")))
def independently(r,n):
 a=(r,0);b=(r*math.cos(2*math.pi/n),r*math.sin(2*math.pi/n))
 return r- math.hypot((a[0]+b[0])/2,(a[1]+b[1])/2)
class QC(unittest.TestCase):
 def test_geometry_midpoint_oracle(self):
  for x in m["result"]()["rows"]:
   r,e,n=x["radius_mm"],x["stipulated_radial_budget_mm"],x["min_sides"]
   self.assertLessEqual(independently(r,n),e)
   if n>3:self.assertGreater(independently(r,n-1),e)
   self.assertAlmostEqual(independently(r,n),x["actual_sagitta_mm"],8)
 def test_scaling(self):
  self.assertAlmostEqual(m["sagitta"](10,32),10*m["sagitta"](1,32))
 def test_bound_monotonic(self):
  for t in (1,2.5,5,10):
   self.assertGreaterEqual(m["minimum_n"](t,.01),m["minimum_n"](t,.05))
if __name__=="__main__":unittest.main()
