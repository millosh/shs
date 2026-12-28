import unittest,importlib.util,collections,math,itertools
spec=importlib.util.spec_from_file_location("m","MMM-MICRO-005-CODE.py");m=importlib.util.module_from_spec(spec);spec.loader.exec_module(m)
class Oracle(unittest.TestCase):
 def test_counts(self):
    # Stars and bars: select separator positions, aggregate by support and
    # count of same-category ordered pairs with replacement.
    hist=collections.Counter()
    for bars in itertools.combinations(range(15),3):
        a,b,c=bars;x=(a,b-a-1,c-b-1,14-c)
        labels=tuple(i for i,n in enumerate(x) for _ in range(n))
        hist[len(set(labels)),sum(i==j for i in labels for j in labels)]+=1
    d=collections.Counter()
    for (r,a),n in hist.items():
     for (s,b),k in hist.items():
        z=(r-s)*(b-a)
        label="strict_reversal" if z<0 else "strict_agreement" if z>0 else "same_richness_different_N2" if r==s and a!=b else "same_N2_different_richness" if r!=s and a==b else "both_tied"
        d[label]+=n*k
    d["pairs"]=sum(hist.values())**2
    self.assertEqual(m.run()["counts"],dict(d))
    self.assertEqual(sum(hist.values()),math.comb(15,3))
 def test_witness(self):
    w=m.run()["witness"];x,y=w
    self.assertLess((x["N0"]-y["N0"])*(sum(n*n for n in y["counts"])-sum(n*n for n in x["counts"])),0)
 def test_partition(self):
    r=m.run();self.assertEqual(r["vectors"],455);self.assertEqual(sum(v for k,v in r["counts"].items() if k!="pairs"),455**2)
if __name__=="__main__":unittest.main()
