import importlib.util,itertools as it,unittest,collections
s=importlib.util.spec_from_file_location('m','MMM-MAIN-019-CODE.py');m=importlib.util.module_from_spec(s);s.loader.exec_module(m)
def oracle(x):
    a=[int(v>80) for v in x];b=[]
    for i in range(len(x)):
      decisive=[v for v in x[:i+1] if v>80 or v<65]
      b.append(int(bool(decisive) and decisive[-1]>80))
    return a,b
def tr(y):return sum(y[i]!=(y[i-1] if i else 0) for i in range(len(y)))
class Test(unittest.TestCase):
 def test_oracle(self):
    c=collections.Counter();maxextra=0
    for x in it.product((64,77,82),repeat=6):
      a,b=oracle(x);self.assertEqual((a,b),m.outputs(x))
      z=tr(a)-tr(b);c['fewer_transitions' if z>0 else 'equal_transitions' if z==0 else 'more_transitions']+=1
      extra=sum(v==1 and u==0 for u,v in zip(a,b));c['traces_with_extra_asserted_ticks']+=extra>0;c['extra_asserted_ticks']+=extra;c['missed_high_ticks']+=sum(u>v for u,v in zip(a,b))
      maxextra=max(maxextra,extra)
    r=m.run()
    for k in r['counts']:self.assertEqual(c[k],r['counts'][k])
    self.assertEqual(maxextra,r['max_extra_ticks'])
 def test_baseline(self):
    r=m.run()['baseline_fixture'];self.assertEqual((r['single'],r['band']),([0,1,0,1,0,0],[0,1,1,1,1,0]));self.assertEqual((r['single_transitions'],r['band_transitions']),(4,2))
 def test_equality_and_memory(self):
    self.assertEqual(m.outputs([80,81,80,65,64]),([0,1,0,0,0],[0,1,1,1,0]))
if __name__=='__main__':unittest.main()
