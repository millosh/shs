import importlib.util,itertools as it,unittest
s=importlib.util.spec_from_file_location('m','MMM-MAIN-014-CODE.py');m=importlib.util.module_from_spec(s);s.loader.exec_module(m)
class Test(unittest.TestCase):
    def test_oracle(self):
        for a in m.PROFILES:
            for b in it.product(m.P,repeat=3):
                d=m.deferred(a,b)
                for p in m.P:
                    conflicts=set()
                    inv={v:k for k,v in enumerate(p)}
                    for x,l in enumerate(a):
                        for y in l[:l.index(p[x])]:
                            if x in b[y][:b[y].index(inv[y])]:conflicts.add((x,y))
                    self.assertEqual(m.stable(p,a,b),not conflicts)
                    if not conflicts:
                        self.assertTrue(all(a[x].index(d[x])<=a[x].index(p[x]) for x in range(3)))
                self.assertEqual(len(set(d)),3)
    def test_counts(self):
        r=m.run();self.assertEqual(r['instances'],648)
        self.assertTrue(all(x['instances']==216 for x in r['rows']))
        self.assertEqual(r['rows'][0]['multiple_stable'],0)
    def test_bounds(self):
        for a in m.PROFILES:
            for b in it.product(m.P,repeat=3):
                costs=[m.cost(p,a,b) for p in m.P];self.assertTrue(all(6<=c<=18 for c in costs))
if __name__=='__main__':unittest.main()
