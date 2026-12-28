import importlib.util,itertools as it,unittest,collections
s=importlib.util.spec_from_file_location('m','MMM-MAIN-015-CODE.py');m=importlib.util.module_from_spec(s);s.loader.exec_module(m)
class Test(unittest.TestCase):
    def test_completion_oracle(self):
        c=collections.Counter();count=0
        for x in it.product((0,1,2),repeat=6):
            states=[]
            for a in it.product(*[(0,1) if v==2 else (v,) for v in x]):
                kinds=[{j for j in range(2) if a[i*2+j]} for i in range(3)]
                states.append((all(map(bool,kinds)),bool(set.intersection(*kinds))));count+=1
            expected=tuple('T' if all(y[i] for y in states) else 'F' if not any(y[i] for y in states) else 'U' for i in range(2))
            self.assertEqual(expected,m.classify(x));c[','.join(expected)]+=1
        self.assertEqual(count,4096);self.assertEqual(dict(c),m.run()['partial_including_complete'])
    def test_complete_formula(self):
        r=m.run()['complete'];self.assertEqual(r,{'F,F':37,'T,F':12,'T,T':15})
    def test_implication(self):
        for x in it.product((0,1,2),repeat=6):
            a,b=m.classify(x);self.assertFalse(b=='T' and a!='T');self.assertFalse(a=='F' and b!='F')
if __name__=='__main__':unittest.main()
