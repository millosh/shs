import importlib.util,pathlib,itertools,collections
p=pathlib.Path(__file__).parent;s=importlib.util.spec_from_file_location('study',p/'MMM-MAT-035-CODE.py');m=importlib.util.module_from_spec(s);s.loader.exec_module(m);r=m.run()
# Derive every connected subset by growth, separate perimeter from internal adjacency count
sets={frozenset([p]) for p in itertools.product(range(4),repeat=2)}
for _ in range(5):
 sets={s|{v} for s in sets for a in s for v in itertools.product(range(4),repeat=2) if v not in s and sum(abs(x-y) for x,y in zip(a,v))==1}
g=collections.defaultdict(list)
for s in sets:
 xs,ys=zip(*s);pairs=list(itertools.combinations(s,2));per=24-2*sum(sum(abs(x-y) for x,y in zip(a,b))==1 for a,b in pairs)
 k=(per,max(xs)-min(xs)+1,max(ys)-min(ys)+1)
 moments=tuple(sum((a[i]-b[i])**2 for a,b in pairs) for i in (0,1));g[k].append(moments)
assert len(sets)==r['n_connected'] and len(g)==r['classes']
assert {tuple(x['summary']):(x['count'],x['distinct_moments']) for x in r['class_table']}=={k:(len(v),len(set(v))) for k,v in g.items()}
assert r['max_x_moment_gap_scaled']==max(max(x[0] for x in v)-min(x[0] for x in v) for v in g.values())
print('PASS: growth enumeration; adjacency perimeter and pairwise moment oracle; maximal gap')
