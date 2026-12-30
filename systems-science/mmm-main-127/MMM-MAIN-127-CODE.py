import itertools,collections,json
pairs=[(0,1),(0,2),(1,2)];d=collections.Counter();hist=collections.Counter()
for bits in itertools.product((False,True),repeat=9):
 local,eligible,consent=bits[:3],bits[3:6],bits[6:]
 scoped=tuple(local)+tuple(e and consent[i] and consent[j] for e,(i,j) in zip(eligible,pairs))
 global_=scoped if all(consent) else (False,)*6
 localonly=scoped if all(consent) else tuple(local)+(False,)*3
 assert all(not x or y for z in (global_,localonly) for x,y in zip(z,scoped))
 a=sum(y and not x for x,y in zip(global_,scoped));b=sum(y and not x for x,y in zip(localonly,scoped))
 d['global_false_negatives']+=a;d['localonly_false_negatives']+=b
 d['global_local_false_negatives']+=sum(scoped[:3]) if not all(consent) else 0
 d['global_affected_states']+=a>0;d['localonly_affected_states']+=b>0
 hist[f'{a},{b}']+=1
print(json.dumps({'states':sum(hist.values()),'counts':dict(d),'joint_histogram':dict(sorted(hist.items())),'false_acceptances':0},indent=2))
