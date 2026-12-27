import runpy, unittest, itertools
from pathlib import Path
m=runpy.run_path(str(Path(__file__).with_name("MMM-MAIN-006-CODE.py")))
class QC(unittest.TestCase):
 def test_independent_floyd_pair_oracle(self):
  n=m["N"]
  for k,edges in m["GRAPHS"].items():
   d=[[0 if i==j else 99 for j in range(n)] for i in range(n)]
   for i,j in edges:d[i][j]=d[j][i]=1
   for w in range(n):
    for i in range(n):
     for j in range(n):d[i][j]=min(d[i][j],d[i][w]+d[w][j])
   for loss in (False,True):
    valid=[]
    for mask in range(1,1<<n):
     s=[v for v in range(n) if mask>>v&1]
     if all(sum(d[i][v]!=d[j][v] for v in s)>=1+loss for i,j in itertools.combinations(range(n),2)):valid.append(s)
    kmin=min(map(len,valid));r=m["optimal"](m["distances"](edges),loss)
    self.assertEqual(kmin,r["minimum"]);self.assertEqual(sum(len(s)==kmin for s in valid),r["number_optimal"])
 def test_known_small_cases(self):
  self.assertEqual({k:(v["ordinary"]["minimum"],v["one_landmark_loss"]["minimum"]) for k,v in m["result"]().items()},{"path":(1,2),"cycle":(2,3),"star":(4,5)})
 def test_landmark_loss(self):
  d=m["distances"](m["GRAPHS"]["star"]);self.assertFalse(m["resolves"](d,(1,2,3)))
if __name__=="__main__":unittest.main()
