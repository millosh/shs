import itertools,collections,json
vectors=sorted(set(itertools.permutations((1,4,9,16))))
roots={1:1,4:2,9:3,16:4}
groups=collections.defaultdict(dict)
for a,b in itertools.combinations(vectors,2):
 l1=sum(abs(x-y) for x,y in zip(a,b))
 h=sum((roots[x]-roots[y])**2 for x,y in zip(a,b))
 groups[l1].setdefault(h,(a,b))
print(json.dumps({'vectors':len(vectors),'unordered_pairs':len(vectors)*(len(vectors)-1)//2,'classes':{k:{'h_numerators':sorted(d),'min_witness':d[min(d)],'max_witness':d[max(d)]} for k,d in sorted(groups.items())},'ambiguous_classes':sum(len(d)>1 for d in groups.values()),'bray_curtis_denominator':60,'hellinger_squared_denominator':60},indent=2))
