from itertools import product
from collections import Counter
import json
def run():
 c=Counter((a+b+c+d,a+b) for a,b,c,d in product(range(1,5),repeat=4) if 7<=a+b+c+d<=10)
 return {'all_allocations':256,'eligible':sum(c.values()),'by_elapsed':{t:{'allocations':sum(v for (e,a),v in c.items() if e==t),'active_range':[min(a for e,a in c if e==t),max(a for e,a in c if e==t)]} for t in range(7,11)}}
if __name__=='__main__':print(json.dumps(run(),indent=2,sort_keys=True))
