import unittest,runpy,itertools,collections
m=runpy.run_path('MMM-MAIN-050-CODE.py');r=m['calculate']()
class Oracle(unittest.TestCase):
 def test_integer_histogram(self):
    # Enumerate multiplicity vectors independently; scaled canonical weights integer.
    v=[x for x in itertools.product(range(4),repeat=5) if sum(x)==3]
    for row,k in zip(r['rows'],(2,3)):
     counts=collections.Counter()
     for a,b in itertools.product(v,repeat=2):
      amin=next(i for i,n in enumerate(a) if n);bmin=next(i for i,n in enumerate(b) if n)
      wa=sum(n*k**(4-i) for i,n in enumerate(a));wb=sum(n*k**(4-i) for i,n in enumerate(b))
      lo=bmin-amin;w=wa-wb
      counts['equal_min']+=lo==0;counts['strict_min']+=lo!=0
      counts['reversal']+=lo*w<0;counts['weight_tie_with_strict_min']+=lo!=0 and w==0
      counts['equal_min_unequal_weight']+=lo==0 and w!=0
     self.assertEqual({key:row[key] for key in counts},dict(counts))
 def test_bound(self):
    # For k>=3, 3 higher-min weights cannot exceed one lower-min weight.
    self.assertEqual(r['rows'][1]['reversal'],0)
 def test_witness(self):
    self.assertEqual(r['ordered_pairs'],1225)
    self.assertGreater(r['rows'][0]['reversal'],0)
if __name__=='__main__':unittest.main()
