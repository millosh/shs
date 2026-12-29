"""Independent support-of-permutation argument."""
import json
j=json.load(open('MMM-MAIN-077-RESULTS.json'))
# Disjoint support commutes. Overlap means different flipped slot; always differs.
# Global count unchanged between orders iff the swapped initial symbols agree.
total=2**6*3*3*3;noncomm=2**6*3*3;equal=2**5*3*3
assert j['counts']=={'total':total,'noncommuting':noncomm,'noncommuting_equal_global_count':equal,'noncommuting_equal_global_different_zone':equal}
w=j['witness'];x=w['initial'];i,k=w['swap'][0],w['flip'];z=w['swap'][1];assert i==k and x[i]==x[z]
a,b=w['flip_then_swap'],w['swap_then_flip'];assert sum(a)==sum(b) and sum(a[:3])!=sum(b[:3]) and sum(u!=v for u,v in zip(a,b))==2
# Direct symbolic transfer: a flip at the swapped slot is carried to the other zone.
assert a[z]==1-x[i] and b[i]==1-x[z]
print('PASS: support count; same global inventory count; explicit regional witness')
