"""Independent finite eight-state construction and conditional counts."""
from collections import Counter
from fractions import Fraction as F
import importlib.util,pathlib
p=pathlib.Path(__file__).with_name('MMM-MAIN-161-CODE.py')
s=importlib.util.spec_from_file_location('m',p);m=importlib.util.module_from_spec(s);s.loader.exec_module(m)
for reverse in [False,True]:
    states=[(root,root^(u==0)) for root in (0,1) for u in range(4)]
    if reverse:states=[(a,p) for p,a in states]
    obs={str(k):str(F(v,8)) for k,v in Counter(states).items()}
    assert obs==m.law(reverse)
    for p in (0,1):
        out=[root if reverse else p^(u==0) for root in (0,1) for u in range(4)]
        assert F(sum(out),8)==m.do_p(reverse,p)
assert m.law()==m.law(True)
assert m.do_p(False,1)-m.do_p(False,0)==F(1,2)
assert m.do_p(True,1)-m.do_p(True,0)==0
print('PASS: independent eight-state observation and replacement oracle; exact effect contrast.')
