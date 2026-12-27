import unittest
from fractions import Fraction
import mmm_micro_001 as m
class QC(unittest.TestCase):
 def test_source_scope(self):
    out=m.compare(*m.CLAIMS)
    self.assertEqual(out["disposition"],"hold-comparison")
    self.assertEqual(out["mismatched_fields"],list(m.FIELDS))
 def test_same_metadata_not_proof(self):
    self.assertEqual(m.compare(m.CLAIMS[0],m.CLAIMS[0])["disposition"],"metadata-match-only")
 def test_absent_field(self):
    a=dict(m.CLAIMS[0]);del a["endpoint"]
    with self.assertRaises(ValueError):m.compare(a,m.CLAIMS[1])
 def test_blank_or_invalid_field(self):
    for value in ("", "   ", None, 42):
       with self.subTest(value=value):
          a=dict(m.CLAIMS[0]);a["endpoint"]=value
          with self.assertRaises(ValueError):m.compare(a,m.CLAIMS[1])
 def test_hand_calculation(self):
    r=m.run()["synthetic"]
    self.assertEqual(r["within_stratum_risk_difference"],["1/10","1/10"])
    self.assertEqual(r["pooled_risk_difference"],"-19/50")
    self.assertEqual(r["equal_stratum_standardized_rd"],"1/10")
    # Independent observation expansion and mean differences: no reuse of main estimator.
    v=[]
    for row in m.STRATA:
       groups=[[1]*row[f"x{i}_events"]+[0]*(row[f"x{i}_total"]-row[f"x{i}_events"]) for i in (1,0)]
       v.append(groups)
    self.assertEqual([Fraction(sum(a),len(a))-Fraction(sum(b),len(b)) for a,b in v],[Fraction(1,10)]*2)
    a=v[0][0]+v[1][0]; b=v[0][1]+v[1][1]
    self.assertEqual(Fraction(sum(a),len(a))-Fraction(sum(b),len(b)),Fraction(-19,50))
 def test_invalid_counts(self):
    with self.assertRaises(ValueError):m.risk_difference({"x1_events":3,"x1_total":2,"x0_events":0,"x0_total":2})
 def test_replay(self):self.assertEqual(m.run(),m.run())
if __name__=="__main__":unittest.main(verbosity=2)
