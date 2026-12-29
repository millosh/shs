import importlib.util, pathlib, unittest, itertools
P=pathlib.Path(__file__).with_name("MMM-SRL-001-CODE.py")
s=importlib.util.spec_from_file_location("srl",P); m=importlib.util.module_from_spec(s); s.loader.exec_module(m)
class Checks(unittest.TestCase):
    def test_alphabet(self):
        self.assertEqual(len(m.FWD),30)
        self.assertEqual(len(m.REV),30)
    def test_known_forms(self):
        for x,y in [("надживети","nadživeti"),("инјекција","injekcija"),("конјугација","konjugacija"),("људи","ljudi"),("џеп","džep")]:
            self.assertEqual(m.encode(x),y); self.assertIn(x,m.decodings(y))
    def test_independent_forward_enumeration(self):
        # Build inverse preimage sets by forward encoding, not parser recursion.
        alpha="джлнјљњџ"
        by={}
        for n in range(5):
            for chars in itertools.product(alpha,repeat=n):
                w="".join(chars); encoded=m.encode(w)
                if len(encoded)<=4: by.setdefault(encoded,set()).add(w)
        for encoded,words in by.items():
            self.assertEqual(set(m.decodings(encoded)),words)
    def test_bit_selection(self):
        for text in ["nj","dž","lj","ljnjdž","injekcija"]:
            k=len(m.ambiguous_positions(text))
            self.assertEqual(len(m.decodings(text)),2**k)
    def test_disjointness(self):
        self.assertFalse({x[-1] for x in m.DIGRAPHS}&{x[0] for x in m.DIGRAPHS})
if __name__=="__main__":unittest.main()
