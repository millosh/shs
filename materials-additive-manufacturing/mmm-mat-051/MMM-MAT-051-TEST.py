import itertools,json,collections
d=json.load(open('MMM-MAT-051-RESULTS.json'));hist=collections.Counter();classes=collections.defaultdict(set);n=b=0
def adj(i,j):return abs(i//4-j//4)+abs(i%4-j%4)==1
for m in range(1<<16):
 if m.bit_count()!=8:continue
 vs=[i for i in range(16) if m>>i&1];S=set(vs);seen={vs[0]};q=list(seen)
 while q:
    x=q.pop()
    for y in S-seen:
     if adj(x,y):seen.add(y);q.append(y)
 if seen!=S:continue
 n+=1
 X=[i for i in vs if (i//4+i%4)%2==0];Y=S-set(X)
 if len(X)!=4:continue
 b+=1
 # Hall condition for perfect matching, not recursive tiler
 ok=all(len({y for y in Y if any(adj(x,y) for x in subset)})>=k for k in range(1,5) for subset in itertools.combinations(X,k))
 p=sum(4-sum(adj(x,y) for y in S) for x in S)
 spans=(max(i//4 for i in S)-min(i//4 for i in S)+1,max(i%4 for i in S)-min(i%4 for i in S)+1)
 hist[str(ok)]+=1;classes[(p,*spans)].add(ok)
assert n==d['connected'] and b==d['checkerboard_balanced'] and dict(hist)==d['tileability_histogram'] and len(classes)==d['summary_classes'] and sum(len(v)==2 for v in classes.values())==d['mixed_summary_classes']
print('PASS: bitmask connectivity and exhaustive Hall condition, all 12,870 input masks')
