"""Independent integer-mask rotations and exhaustive observation-set intersection."""
import json
from itertools import combinations
from collections import Counter
j=json.load(open('MMM-MAT-038-RESULTS.json'))
hist=Counter();n=0;robust=0
for p in combinations(range(16),4):
 grid=[[int(4*i+k in p) for k in range(4)] for i in range(4)];m=[]
 for a in range(4):
  word=sum(grid[i][k]<<(4*i+k) for i in range(4) for k in range(4));m.append(word)
  grid=[list(row) for row in zip(*grid[::-1])]
 hist[str(min((m[0]^z).bit_count() for z in m[1:]))]+=1
 n+=len(set(m))==4
 options=[{z}|{z^(1<<i) for i in range(16) if z&(1<<i)} for z in m]
 robust+=all(not(a&b) for a,b in combinations(options,2))
assert hist==j['minimum_self_rotation_hamming_histogram'] and n==j['unique_orientation_nominal'] and robust==j['unique_orientation_up_to_one_erasure']
assert sum(hist.values())==j['masks']==1820
print('PASS: independent rotation-mask histogram; all one-cell deletion observation sets; count')
