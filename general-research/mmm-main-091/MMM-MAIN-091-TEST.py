import importlib.util,collections
s=importlib.util.spec_from_file_location('m','MMM-MAIN-091-CODE.py');m=importlib.util.module_from_spec(s);s.loader.exec_module(m)
def reverse(f,target):
    b={target:0}
    for i in range(1,6):
        new={x:i for x in range(6) if x not in b and f[x] in b}
        b.update(new)
    return b
h=collections.Counter();other=0
for ix in range(216):
    f=(0,0,ix//36,(ix//6)%6,ix%6,5)
    a,b=reverse(f,0),reverse(f,5)
    assert not set(a)&set(b)
    for x in range(6):assert m.outcome(f,x)==((0,a[x]) if x in a else (5,b[x]) if x in b else ('cycle',None))
    if len(a)+len(b)==6:h[len(a)]+=1
    else:other+=1
r=m.census();assert dict(h)==r['basin_histogram'] and other==r['excluded_other_cycles']
print('PASS: all 216 maps and hitting times independently checked by reverse reachability.')
