"""Synthetic knowledge-handoff DAG: exact progress-state ambiguity."""
import itertools,collections,json,math
DEPS={'A':(), 'B':('A',), 'C':('A',), 'D':('B',), 'E':('C',), 'F':('D','E')}
def states():
    keys=tuple(DEPS)
    for bits in itertools.product([0,1],repeat=len(keys)):
        done=frozenset(k for k,b in zip(keys,bits) if b)
        if all(set(DEPS[k])<=done for k in done):
            eligible=tuple(k for k in keys if k not in done and set(DEPS[k])<=done)
            yield done,eligible

def main():
    grouped=collections.defaultdict(list)
    for d,e in states(): grouped[len(d)].append({'completed':''.join(sorted(d)),'eligible':''.join(e)})
    summaries=[{'completed_count':k,'states':sorted(v,key=lambda x:x['completed']),'distinct_eligible_sets':len({row['eligible'] for row in v})} for k,v in sorted(grouped.items())]
    return {'classification':'synthetic dependency graph; no participant usability data','dependencies':DEPS,'valid_states':sum(len(v) for v in grouped.values()),'ambiguous_progress_counts':sum(r['distinct_eligible_sets']>1 for r in summaries),'states_in_ambiguous_counts':sum(len(r['states']) for r in summaries if r['distinct_eligible_sets']>1),'summaries':summaries}
if __name__=='__main__':print(json.dumps(main(),indent=2))
