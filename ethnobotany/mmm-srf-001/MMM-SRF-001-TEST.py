import importlib.util,pathlib,unittest
p=pathlib.Path(__file__).with_name("MMM-SRF-001-CODE.py")
s=importlib.util.spec_from_file_location("srf",p);m=importlib.util.module_from_spec(s);s.loader.exec_module(m)
class Checks(unittest.TestCase):
    @classmethod
    def setUpClass(cls): cls.r=m.results()
    def test_partition_count_independent(self):
        ways=[1]+[0]*33
        for part in range(1,34):
            for n in range(part,34):ways[n]+=ways[n-part]
        self.assertEqual(self.r["enumerated_unlabeled_family_size_profiles"],ways[33])
    def test_analytical_extrema(self):
        # balanced versus all 33 extra taxa in one family
        self.assertEqual(self.r["minimum"],{"largest_family":2,"singleton_families":3,"top3_taxa":6,"sum_squared_family_sizes":135})
        self.assertEqual(self.r["maximum"],{"largest_family":34,"singleton_families":35,"top3_taxa":36,"sum_squared_family_sizes":1191})
    def test_witnesses(self):
        measure={"largest_family":max,"singleton_families":lambda a:a.count(1),"top3_taxa":lambda a:sum(sorted(a,reverse=True)[:3]),"sum_squared_family_sizes":lambda a:sum(x*x for x in a)}
        for bound,which in [("minimum","minimum_witnesses"),("maximum","maximum_witnesses")]:
            for k,a in self.r[which].items():
                self.assertEqual(len(a),36);self.assertEqual(sum(a),69);self.assertGreaterEqual(min(a),1);self.assertEqual(measure[k](a),self.r[bound][k])
if __name__=="__main__":unittest.main()
