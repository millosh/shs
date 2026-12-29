import importlib.util,itertools,unittest
from fractions import Fraction as F
s=importlib.util.spec_from_file_location('m','MMM-MICRO-014-CODE.py');m=importlib.util.module_from_spec(s);s.loader.exec_module(m)
def oracle(a,b):
    x=a+b;k=sum(a);t=sum(x);sc=0
    for mask in range(64):
        if mask.bit_count()==3 and sum(v for i,v in enumerate(x) if mask>>i&1)>=k:sc+=1
    dp={(0,0):1}
    for bit in [1]*t+[0]*(24-t):
        nxt=dp.copy()
        for (n,j),v in dp.items():
            if n<12:nxt[n+1,j+bit]=nxt.get((n+1,j+bit),0)+v
        dp=nxt
    den=sum(v for (n,j),v in dp.items() if n==12)
    return F(sc,20),F(sum(v for (n,j),v in dp.items() if n==12 and j>=k),den)
class Checks(unittest.TestCase):
    def test_oracles(self):
        p=list(itertools.combinations_with_replacement(range(5),3))
        for a in p:
            for b in p:self.assertEqual(m.tails(a,b),oracle(a,b))
    def test_bounds(self):
        self.assertEqual(m.tails((0,0,0),(0,0,0)),(1,1))
        self.assertEqual(m.tails((4,4,4),(0,0,0))[0],F(1,20))
    def test_inventory(self):
        r=m.run();self.assertEqual(sum(r[k] for k in ('observation_tail_smaller','equal','observation_tail_larger')),1225)
if __name__=='__main__':unittest.main()
