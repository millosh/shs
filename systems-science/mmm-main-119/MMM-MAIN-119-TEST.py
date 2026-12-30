import itertools,json,subprocess,sys,pathlib,collections,math
r=json.loads(subprocess.check_output([sys.executable,str(pathlib.Path(__file__).with_name('MMM-MAIN-119-CODE.py'))]))
d=collections.Counter(); seen=set()
for p in itertools.permutations(range(8)):
 e=tuple(sorted(tuple(sorted(p[i:i+2])) for i in range(0,8,2)))
 if e in seen:continue
 seen.add(e);d[sum(a//4==b//4 for a,b in e)]+=1
assert dict(sorted(d.items()))=={int(k):v for k,v in r['internal_conflict_edges'].items()}
assert sum(d.values())==math.prod(range(1,8,2))==r['matchings']
assert all(v==math.comb(4,4-k)*math.comb(4,4-k)*math.factorial(4-k)*(math.prod(range(1,k,2))**2) for k,v in d.items())
print('PASS: permutation pairing and combinatorial count agree.')
