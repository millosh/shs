import unittest,runpy,itertools,collections
m=runpy.run_path('MMM-MAIN-053-CODE.py');r=m['calculate']()
class Oracle(unittest.TestCase):
 def test_partition_oracle(self):
    cells=collections.defaultdict(list)
    for e,a,c in itertools.product(range(8),repeat=3):
     p=[{i} for i in range(3)]
     for j,(u,v) in enumerate(((0,1),(0,2),(1,2))):
      if not(e>>j&1):continue
      x=next(s for s in p if u in s);y=next(s for s in p if v in s)
      if x is not y:p.remove(x);p.remove(y);p.append(x|y)
     value=sum(sum(a>>i&1 for i in s) for s in p if any(c>>i&1 for i in s))
     self.assertEqual(value,m['elig'](e,a,c))
     cells[tuple(z.bit_count() for z in (e,a,c))].append(value)
    self.assertEqual(r['ambiguous_cells'],sum(len(set(x))>1 for x in cells.values()))
    self.assertEqual(r['histogram'],{str(n):sum(v.count(n) for v in cells.values()) for n in range(4)})
 def test_complete_network(self):
    for a,c in itertools.product(range(8),repeat=2):
     self.assertEqual(m['elig'](7,a,c),a.bit_count() if c else 0)
 def test_zero_evidence_or_authority(self):
    for e,a in itertools.product(range(8),repeat=2):
     self.assertEqual(m['elig'](e,a,0),0);self.assertEqual(m['elig'](e,0,a),0)
if __name__=='__main__':unittest.main()
