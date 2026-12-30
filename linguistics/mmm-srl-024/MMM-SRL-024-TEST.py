from itertools import combinations
from runpy import run_path
from pathlib import Path
m=run_path(str(Path(__file__).with_name('MMM-SRL-024-CODE.py')))
d=m['D'];a=m['run']
for q,i,j in [('types_per_token',1,2),('types_per_lemma',1,0),('tokens_per_lemma',2,0)]:
 r=a()['ranks'][q]
 for x,y in combinations(r,2):assert d[x][i]*d[y][j]>d[y][i]*d[x][j]
assert a()['ranks']['types_per_token'].index('ADJ') < a()['ranks']['types_per_token'].index('VERB')
assert a()['ranks']['types_per_lemma'].index('VERB') < a()['ranks']['types_per_lemma'].index('ADJ')
print('PASS all rank comparisons by exact integer cross-products')
