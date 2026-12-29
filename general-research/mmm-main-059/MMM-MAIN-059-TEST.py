import importlib.util,itertools,unittest,math
s=importlib.util.spec_from_file_location('m','MMM-MAIN-059-CODE.py');m=importlib.util.module_from_spec(s);s.loader.exec_module(m)
class Checks(unittest.TestCase):
    def test_multinomial(self):
        groups={}
        for x in itertools.product(range(6),repeat=4):groups.setdefault(m.aggregate(x),set()).add(x)
        for a,x in groups.items():self.assertEqual(len(x),math.factorial(4)//math.prod(math.factorial(v) for v in a))
        self.assertEqual(len(groups),math.comb(9,5))
    def test_all_orderings(self):
        for x in itertools.product(range(6),repeat=4):
            for rows in itertools.permutations(tuple(enumerate(x))):self.assertEqual(m.decode(m.encode(rows)),x)
    def test_counterexample(self):
        self.assertEqual(m.aggregate((0,5,2,3)),m.aggregate((5,0,2,3)))
        self.assertNotEqual(m.encode(enumerate((0,5,2,3))),m.encode(enumerate((5,0,2,3))))
if __name__=='__main__':unittest.main()
