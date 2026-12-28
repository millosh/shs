"""Finite anonymous preference profiles and abstract agenda sensitivity."""
import itertools as it,collections,json
orders=list(it.permutations(range(3)))
def wins(profile,a,b):return sum(x.index(a)<x.index(b) for x in profile)>=2
def choose(profile,agenda):
    a,b,c=agenda;w=a if wins(profile,a,b) else b
    return w if wins(profile,w,c) else c
def run():
    counts=collections.Counter();example=None
    for p in it.product(orders,repeat=3):
        cw=[a for a in range(3) if all(a==b or wins(p,a,b) for b in range(3))]
        w=[choose(p,a) for a in orders];k=len(set(w))
        counts[f'outcomes_{k}']+=1;counts['condorcet_winner' if cw else 'cycle']+=1
        if not cw and example is None:example={'profile':p,'agendas':orders,'winners':w}
    return {'profiles':216,'agenda_evaluations':216*6,'counts':dict(sorted(counts.items())),'example':example}
if __name__=='__main__':print(json.dumps(run(),indent=2))
