import importlib.util,itertools as it,unittest,collections, fractions
s=importlib.util.spec_from_file_location('m','MMM-BIO-005-CODE.py');m=importlib.util.module_from_spec(s);s.loader.exec_module(m)
class Test(unittest.TestCase):
    def test_independent_counts(self):
        triplets=sorted(set(tuple(sorted(x)) for x in it.product(range(1,5),repeat=3)));c=collections.Counter()
        for a in triplets:
            for b in triplets:
                ratio=fractions.Fraction(a[0],b[0])*fractions.Fraction(a[1],b[1])*fractions.Fraction(a[2],b[2])
                mean=fractions.Fraction(a[0]+a[1]+a[2],3)-fractions.Fraction(b[0]+b[1]+b[2],3)
                c[str((mean>0)-(mean<0))+','+str((ratio>1)-(ratio<1))]+=1
        self.assertEqual(dict(c),m.run()['counts'])
    def test_symmetry(self):
        c=m.run()['counts'];self.assertEqual(sum(c.values()),400)
        for k,v in c.items():
            a,b=map(int,k.split(','));self.assertEqual(v,c[f'{-a},{-b}'])
    def test_estimand(self):
        self.assertEqual(m.sign(sum((1,1,4))-sum((2,2,2))),0)
        self.assertLess(1*1*4,2*2*2)
        self.assertGreater(m.run()['strict_reversals'],0)
if __name__=='__main__':unittest.main()
