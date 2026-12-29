import json,unittest,math
from pathlib import Path
R=json.loads(Path(__file__).with_name('MMM-MAIN-064-RESULTS.json').read_text())
class QC(unittest.TestCase):
 def test_total(self):
  self.assertEqual(R['total_tables'],math.comb(15,7))
 def test_interval_oracle(self):
  found={}
  for a in range(9):
   for b in range(9):
    for c in range(9):
     for ab in range(min(a,b)+1):
      for ac in range(min(a,c)+1):
       for bc in range(min(b,c)+1):
        lo=max(0,ab+ac-a,ab+bc-b,ac+bc-c);hi=min(ab,ac,bc,8-a-b-c+ab+ac+bc)
        if lo<=hi:found[(a,b,c,ab,ac,bc)]=list(range(lo,hi+1))
  self.assertEqual(found,{tuple(g['summary']):g['triples'] for g in R['classes']})
 def test_max(self):
  self.assertEqual(max(g['triples'][-1]-g['triples'][0] for g in R['classes']),R['max_gap'])
  self.assertEqual(sum(len(g['triples'])>1 for g in R['classes']),R['ambiguous'])
  w=R['witness'];self.assertEqual(sum(w['low']),8);self.assertEqual(sum(w['high']),8);self.assertEqual(w['high'][-1]-w['low'][-1],R['max_gap'])
if __name__=='__main__':unittest.main()
