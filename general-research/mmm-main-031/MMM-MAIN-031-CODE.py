"""Exact recipient, revision and milestone evidence in a finite synthetic ledger."""
import itertools,json
RECIPIENTS=('A','B'); STAGES=('delivery','reading-attestation','adoption-decision')
CELLS=tuple(itertools.product(STAGES,RECIPIENTS))
def events(states):
    return tuple((f'e{i}',r,s,n) for i,((s,r),n) in enumerate(zip(CELLS,states)) if n)
def disposition(records):
    # Evidence already qualified upstream; this code does not authenticate.
    return tuple(all(any((r0,s0,v)==(r,s,2) for _,r0,s0,v in set(records)) for r in RECIPIENTS) for s in STAGES)
def blind(records):
    return tuple(all(any((r0,s0)==(r,s) for _,r0,s0,_ in records) for r in RECIPIENTS) for s in STAGES)
def run():
    out={'fixtures':0,'exact_verified':[0]*3,'revision_blind_false_verified':[0]*3,'delivery_verified_reading_unestablished':0,'delivery_verified_adoption_unestablished':0,'delivery_verified_either_unestablished':0,'delivery_verified_both_unestablished':0,'exact_profiles':{}}
    for st in itertools.product(range(3),repeat=6):
        r=events(st); e=disposition(r); b=blind(r);out['fixtures']+=1
        k=''.join('V' if x else 'U' for x in e);out['exact_profiles'][k]=out['exact_profiles'].get(k,0)+1
        for i in range(3):
            out['exact_verified'][i]+=e[i];out['revision_blind_false_verified'][i]+=b[i] and not e[i]
        d,x,y=e
        out['delivery_verified_reading_unestablished']+=d and not x
        out['delivery_verified_adoption_unestablished']+=d and not y
        out['delivery_verified_either_unestablished']+=d and not (x and y)
        out['delivery_verified_both_unestablished']+=d and not x and not y
    return out
if __name__=='__main__':print(json.dumps(run(),sort_keys=True,indent=2))
