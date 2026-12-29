import runpy,unittest
m=runpy.run_path('MMM-MAIN-057-CODE.py')
class Check(unittest.TestCase):
 def test_schema(self):
  for r in m['RECORDS'].values():
   self.assertEqual(set(r['metadata']),set(m['FIELDS']))
   self.assertTrue(all(x is None or isinstance(x,str) and x.strip() for x in r['metadata'].values()))
 def test_independent_sets(self):
  sets=[{k for k,v in r['metadata'].items() if v is not None} for r in m['RECORDS'].values()]
  a,b=sets;result=m['run']()
  self.assertEqual({k for k,v in result['comparison'].items() if v=='both-described'},a&b)
  self.assertEqual({k for k,v in result['comparison'].items() if v=='one-described'},a^b)
  self.assertEqual({k for k,v in result['comparison'].items() if v=='neither-described'},set(m['FIELDS'])-(a|b))
 def test_unknown_and_scope(self):
  r=m['run'](); self.assertEqual(r['counts'],{'both-described':5,'one-described':2,'neither-described':1})
  self.assertIsNone(r['records']['iraqi_maqam']['metadata']['tuning_rules'])
  self.assertTrue(all(x['metadata']['meter_numeric'] is None for x in r['records'].values()))
if __name__=='__main__':unittest.main()
