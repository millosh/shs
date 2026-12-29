import importlib.util,itertools,unittest
from fractions import Fraction as F
s=importlib.util.spec_from_file_location('m','MMM-MAIN-058-CODE.py');m=importlib.util.module_from_spec(s);s.loader.exec_module(m)
class Checks(unittest.TestCase):
    def test_path_oracle(self):
        for p in itertools.product(range(3),repeat=3):
            for q in itertools.product(range(3),repeat=3):
                count=0
                for path in itertools.product(range(4),repeat=3):
                    for a,b,u in zip(p,q,path):
                        if u<a:count+=1;break
                        if u<a+b:break
                self.assertEqual(m.risks(p,q)[0],F(count,64))
    def test_no_competitor(self):
        for p in itertools.product(range(3),repeat=3):self.assertEqual(*m.risks(p,(0,0,0)))
    def test_mass(self):
        self.assertEqual(m.run()['cases'],729);self.assertEqual(m.risks((0,0,0),(2,2,2)),(0,0))
if __name__=='__main__':unittest.main()
