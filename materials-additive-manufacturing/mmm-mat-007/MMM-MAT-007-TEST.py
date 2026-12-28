import importlib.util,itertools as it,unittest,collections
s=importlib.util.spec_from_file_location('m','MMM-MAT-007-CODE.py');m=importlib.util.module_from_spec(s);s.loader.exec_module(m)
class Test(unittest.TestCase):
    def test_event_oracle(self):
        counts=collections.Counter()
        for r in m.run()['rows']:
            B,C,g,h=(r[z] for z in ('B','C','g','h'))
            full=[];parts=[B,g];vals=[]
            for k in range(9):
                full.extend((B,C));parts.extend((C,h));d=sum(full)-sum(parts);vals.append(d)
                self.assertEqual(m.volume(B,C,g,h,k),(sum(full),sum(parts)))
                counts['positive' if d>0 else 'zero' if d==0 else 'negative']+=1
            self.assertEqual(vals,r['saving_k0_to_8'])
        self.assertEqual(dict(counts),m.run()['counts'])
    def test_threshold(self):
        for B,g,h in it.product((20,40,80),(0,5,10),(0,5,20,40)):
            ks=[k for k in range(101) if k*B>g+(k+1)*h]
            self.assertEqual(min(ks) if ks else None,m.first(B,g,h))
    def test_example(self):
        self.assertEqual(m.volume(40,10,5,5,1),(100,75));self.assertEqual(m.first(40,5,5),1);self.assertIsNone(m.first(20,0,20))
if __name__=='__main__':unittest.main()
