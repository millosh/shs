"""Anonymous three-lemma, three-slot morphology annotation fixture."""
import itertools,json
def solve():
    classes={};n=0
    for seq in itertools.product(range(3),repeat=9):
        if tuple(seq.count(i) for i in range(3))!=(3,3,3):continue
        n+=1;rows=[set(seq[i:i+3]) for i in range(0,9,3)]
        distinct=sum(map(len,rows))
        ambigu=sum(sum(i in r for r in rows)>1 for i in range(3))
        classes.setdefault(distinct,{}).setdefault(ambigu,seq)
    return {'assignments':n,'classes':{str(k):{'ambiguous_forms':sorted(v),'min_witness':v[min(v)],'max_witness':v[max(v)]} for k,v in sorted(classes.items())},'ambiguous_summary_classes':sum(len(v)>1 for v in classes.values())}
if __name__=='__main__':print(json.dumps(solve(),sort_keys=True,indent=2))
