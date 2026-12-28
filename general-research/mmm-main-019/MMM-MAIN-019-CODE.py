"""Offline abstract status trace: threshold and hysteresis comparison."""
import itertools as it,collections,json
def outputs(xs):
    single=[];band=[];state=0
    for x in xs:
       single.append(int(x>80))
       if x>80:state=1
       elif x<65:state=0
       band.append(state)
    return single,band
def transitions(y):return sum(a!=b for a,b in zip([0]+y,y))
def run():
    c=collections.Counter();max_extra=0;witness=None
    for x in it.product((64,77,82),repeat=6):
       a,b=outputs(x);sa,sb=transitions(a),transitions(b)
       c['fewer_transitions' if sb<sa else 'equal_transitions' if sb==sa else 'more_transitions']+=1
       extra=sum(j>i for i,j in zip(a,b));miss=sum(j<i for i,j in zip(a,b))
       c['traces_with_extra_asserted_ticks']+=extra>0;c['extra_asserted_ticks']+=extra
       c['missed_high_ticks']+=miss
       if extra>max_extra:max_extra=extra;witness={'input':x,'single':a,'band':b,'extra_ticks':extra}
    x=[78,82,79,81,77,64];a,b=outputs(x)
    return {'traces':729,'counts':dict(sorted(c.items())),'max_extra_ticks':max_extra,'witness':witness,'baseline_fixture':{'input':x,'single':a,'band':b,'single_transitions':transitions(a),'band_transitions':transitions(b)}}
if __name__=='__main__':print(json.dumps(run(),indent=2))
