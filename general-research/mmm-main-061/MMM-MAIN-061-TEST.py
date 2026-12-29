import importlib.util,unittest
from math import comb
from itertools import product
s=importlib.util.spec_from_file_location('m','MMM-MAIN-061-CODE.py');m=importlib.util.module_from_spec(s);s.loader.exec_module(m)
class Checks(unittest.TestCase):
    def test_combinatorial_oracle(self):
        r=m.run();self.assertEqual(r['binary_contract_valid'],comb(4,2)**3)
        for n,(total,valid) in r['edge_count_cells'].items():
            self.assertEqual(total,comb(12,n));self.assertEqual(valid,comb(4,2)**3 if n==6 else 0)
    def test_independent_degree_distribution(self):
        r=m.run();count=[0]*13
        for a,b,c in product(range(5),repeat=3):count[a+b+c]+=comb(4,a)*comb(4,b)*comb(4,c)
        self.assertEqual(count,[v[0] for v in r['edge_count_cells'].values()])
    def test_witness(self):
        w=m.run()['witness_degrees'];self.assertEqual(sum(w['valid']),sum(w['invalid']));self.assertEqual(w['valid'],(2,2,2));self.assertNotEqual(w['invalid'],(2,2,2))
if __name__=='__main__':unittest.main()
