import itertools,collections,json,subprocess,sys,pathlib
r=json.loads(subprocess.check_output([sys.executable,str(pathlib.Path(__file__).with_name('MMM-MAIN-118-CODE.py'))]))
n=6; pairs=tuple(itertools.combinations(range(n),2)); D=collections.defaultdict(set)
for bits in itertools.product((0,1),repeat=len(pairs)):
 e={p for p,b in zip(pairs,bits) if b}
 if any((a,b) in e and (b,c) in e and (a,c) not in e for a,b,c in itertools.combinations(range(n),3)):continue
 orders=[]
 def rec(prefix,left):
  if not left: orders.append(prefix);return
  for v in sorted(left):
   if all((w,v) not in e for w in left):rec(prefix+(v,),left-{v})
 rec((),set(range(n)))
 bounds=tuple((min(p.index(v) for p in orders)+1,max(p.index(v) for p in orders)+1) for v in range(n))
 D[bounds].add(len(orders))
assert len(D)==r['classes'] and sum(len(v)>1 for v in D.values())==r['ambiguous_classes']
assert {tuple(map(tuple,a['rank_bounds'])):set(a['extension_counts']) for a in r['witnesses']}=={k:v for k,v in D.items() if len(v)>1}
print('PASS: closed-relation filter and minimal-element recursion agree with independent permutation count.')
