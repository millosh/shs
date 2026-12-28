import unittest,importlib.util
from itertools import product
from collections import Counter
s=importlib.util.spec_from_file_location("model","MMM-MAIN-026-CODE.py");m=importlib.util.module_from_spec(s);s.loader.exec_module(m)
class Check(unittest.TestCase):
 def test_partition_oracle(self):
    c=Counter();mx=0
    for a,b,c0,d,e,f in product((1,2,3),repeat=6):
        x=[a,c0,e];y=[b,d,f];p=list(zip(x,y))
        rows=[]
        for mask in range(8):
            A=sum(x[j] for j in range(3) if mask&(1<<j));B=sum(y[j] for j in range(3) if not mask&(1<<j))
            rows.append((A+B,max(A,B)));self.assertEqual(rows[-1],m.evaluate(p,tuple(0 if mask&(1<<j) else 1 for j in range(3))))
        S=min(v[0] for v in rows);M=min(v[1] for v in rows)
        self.assertEqual(S,sum(min(i,j) for i,j in p))
        c["joint_optimum" if (S,M) in rows else "disjoint_optima"]+=1;c["unique_total_min"]+=sum(z[0]==S for z in rows)==1
        mx=max(mx,min(z[0] for z in rows if z[1]==M)-S)
    self.assertEqual(dict(c),m.run()["counts"]);self.assertEqual(mx,m.run()["max_total_penalty_at_min_peak"])
 def test_symmetry(self):
    p=((1,2),(2,3),(1,1))
    for a in product((0,1),repeat=3):self.assertEqual(m.evaluate(p,a),m.evaluate(tuple((b,c) for c,b in p),tuple(1-i for i in a)))
 def test_bounds(self):
    self.assertEqual(m.run()["matrices"],729);w=m.run()["witness"];self.assertTrue(w);self.assertGreater(min(x[1] for x in w["peak_optima"]),w["min_total"])
if __name__=="__main__":unittest.main()
