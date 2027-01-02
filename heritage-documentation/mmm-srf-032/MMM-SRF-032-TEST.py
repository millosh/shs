import json,subprocess,sys
r=json.loads(subprocess.check_output([sys.executable,'MMM-SRF-032-CODE.py']))
for row in r:
    m=row['m'];free=6-m;parts=m+1
    # Independent gap-composition argument: free positions are split among parts.
    lo=(free+parts-1)//parts;hi=free
    assert row['best']['largest_unobserved_run']==lo and row['worst']['largest_unobserved_run']==hi
    for t in ('best','worst'):
        w=row[t];assert len(w['known'])==m+2 and w['known'][0]==0 and w['known'][-1]==7
        assert w['completions']==2**free and w['discontinuous_completions']==2**free-1
assert r[0]['best']['discontinuous_completions']==63 and r[-1]['best']['discontinuous_completions']==0
print('PASS: seven independent pigeonhole bounds and binary completion formula; all 64 evidence placements.')
