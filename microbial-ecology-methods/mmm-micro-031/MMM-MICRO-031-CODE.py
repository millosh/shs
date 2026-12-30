import itertools,collections,json
profiles=list(itertools.permutations((3,1,0)))
def results(n):
 d=collections.defaultdict(list)
 for rows in itertools.product(profiles,repeat=n):
  p=tuple(map(sum,zip(*rows)))
  d[p].append(max(sum((x-y)**2 for x,y in zip(p,row)) for row in rows))
 return {'profiles':sum(map(len,d.values())),'pooled_classes':len(d),'ambiguous':sum(len(set(v))>1 for v in d.values()),'examples':{','.join(map(str,k)):[len(v),min(v),max(v)] for k,v in sorted(d.items()) if min(v)<max(v)}}
print(json.dumps({str(n):results(n) for n in (3,4)},indent=2))
