from runpy import run_path
from pathlib import Path
from collections import Counter
from fractions import Fraction
m=run_path(str(Path(__file__).with_name('MMM-SRL-023-CODE.py')))
tokens=[frozenset(k.split(',')) for r in m['rows'].values() for k,v in r.items() for _ in range(v)]
assert [sum(x.values()) for x in m['rows'].values()]==[3572,2405,609]
a=sum(x=={'Int','Rel'} for x in tokens);p=sum(x=={'Prs'} for x in tokens)
n=len(tokens);i=sum(map(len,tokens));res=m['run']()
assert (a,p,n,i)==(1752,2852,6586,8338)
assert res['combined_token_share']==str(Fraction(a,n))
assert res['combined_incidence_share']==str(Fraction(2*a,i))
assert res['personal_token_share']==str(Fraction(p,n)) and res['personal_incidence_share']==str(Fraction(p,i))
assert a<p<2*a
print('PASS expanded token-set inventory and exact dual-denominator shares')
