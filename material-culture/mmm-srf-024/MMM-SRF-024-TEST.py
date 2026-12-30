from runpy import run_path
from pathlib import Path
m=run_path(str(Path(__file__).with_name('MMM-SRF-024-CODE.py')))
a=m['run']()
v=[n-4403 for n in range(4000,5001) if (n+50)//100==47]
g={x+y for x in v for y in range(101)}
assert a['net_range']==[min(v),max(v)] and a['gross_additions_if_losses_0_to_100']==[min(g),max(g)]
assert len(g)==200 and not a['compatible_same_count']
print('PASS exact rounding and stock-flow enumeration; scenario assumptions, not actual acquisition history')
