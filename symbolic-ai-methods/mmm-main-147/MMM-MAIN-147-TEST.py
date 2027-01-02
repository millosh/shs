import importlib.util,itertools
from pathlib import Path
from collections import Counter
s=importlib.util.spec_from_file_location('m',Path(__file__).with_name('MMM-MAIN-147-CODE.py'));m=importlib.util.module_from_spec(s);s.loader.exec_module(m)
sets=[frozenset(i for i in range(4) if mask&(1<<i)) for mask in range(1,16)]
h=Counter()
for ss in itertools.product(sets,repeat=3):
    costs={}
    for q in itertools.permutations(range(3)):
        tested=sum(1 for item in range(4) for step in range(3) if all(item in ss[j] for j in q[:step]))
        costs[q]=tested
    todo=list(range(3));o=[];live=set(range(4))
    while todo:
        j=min(todo,key=lambda j:(len(live.intersection(ss[j])),j));o.append(j);live.intersection_update(ss[j]);todo.remove(j)
    h[costs[tuple(o)]-min(costs.values())]+=1
assert dict(sorted(h.items()))==m.run()['greedy_minus_optimal_test_count_histogram']
print('PASS: per-candidate short-circuit counts for six orders over all 3375 families.')
