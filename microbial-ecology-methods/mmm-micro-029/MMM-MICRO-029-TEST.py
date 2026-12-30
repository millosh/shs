import itertools,collections,json,subprocess,sys,pathlib,math
r=json.loads(subprocess.check_output([sys.executable,str(pathlib.Path(__file__).with_name('MMM-MICRO-029-CODE.py'))]))
d=collections.defaultdict(set); n=0
for a in itertools.product((1,4,9,16),repeat=4):
 if len(set(a))<4:continue
 for b in itertools.product((1,4,9,16),repeat=4):
  if len(set(b))<4 or not a<b:continue
  n+=1
  bc=60-2*sum(min(x,y) for x,y in zip(a,b))
  h=60-2*sum(math.isqrt(x*y) for x,y in zip(a,b));d[bc].add(h)
assert n==r['unordered_pairs'] and {int(k):set(v['h_numerators']) for k,v in r['classes'].items()}==d
assert sum(len(v)>1 for v in d.values())==r['ambiguous_classes']
print('PASS: overlap and square-product dot-product identities on independently generated vectors.')
