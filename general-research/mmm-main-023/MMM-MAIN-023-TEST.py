import unittest,importlib.util,itertools,collections,math
s=importlib.util.spec_from_file_location("m","MMM-MAIN-023-CODE.py");m=importlib.util.module_from_spec(s);s.loader.exec_module(m)
class Oracle(unittest.TestCase):
 def test_set_oracle(self):
    pools=[{j for j in range(5) if (b>>j)&1} for b in m.PROBES]
    states=[set()]+[{j} for j in range(5)]+[set(t) for t in itertools.combinations(range(5),2)]
    for row in m.run()["rows"]:
        k=row["probes"];d=s=p=0;mx=0;n=0
        for idx in itertools.combinations(range(9),k):
            n+=1
            code=[sum(2**j for j,i in enumerate(idx) if pool&pools[i]) for pool in states]
            d+=all(code[1:]);s+=len(set(code[:6]))==6;p+=len(set(code))==16;mx=max(mx,len(set(code)))
        self.assertEqual((d,s,p,mx,n),(row["detect_all_nonzero"],row["identify_zero_and_single"],row["identify_zero_single_pairs"],row["max_distinct_signatures"],row["subsets"]))
 def test_detection_coverage(self):
    for k in range(10):
      cnt=sum(len(set().union(*[{j for j in range(5) if (m.PROBES[i]>>j)&1} for i in idx]))==5 for idx in itertools.combinations(range(9),k))
      self.assertEqual(cnt,m.run()["rows"][k]["detect_all_nonzero"])
 def test_information_bound(self):
    r=m.run();self.assertEqual(r["minimum_detect"],1);self.assertGreaterEqual(r["minimum_single"],math.ceil(math.log2(6)));self.assertGreaterEqual(r["minimum_pairs"],4)
if __name__=="__main__":unittest.main()
