from fractions import Fraction as F
from itertools import combinations
import json
# published national variety list, Table 1
rows={'cereals-maize':(12,839,403,7,1249),'industrial':(19,286,366,36,688),'forage':(43,100,34,39,173),'vegetables':(71,280,961,352,1593),'fruit-grape':(48,117,383,767,1267)}
def run():
    assert all(d+f+l==t for _,d,f,l,t in rows.values())
    totals=list(map(sum,zip(*rows.values())));assert totals==[193,1622,2147,1201,4970]
    share={k:F(l,t) for k,(_,d,f,l,t) in rows.items()}
    per_species={k:F(l,n) for k,(n,d,f,l,t) in rows.items()}
    rev=[(a,b) for a,b in combinations(rows,2) if (rows[a][3]-rows[b][3])*(share[a]-share[b])<0]
    return {'rows':rows,'totals':totals,'landrace_shares':{k:float(v) for k,v in share.items()},'landraces_per_listed_species':{k:float(v) for k,v in per_species.items()},'pooled':float(F(totals[3],totals[4])),'equal_group':float(sum(share.values())/5),'count_share_reversals':rev}
if __name__=='__main__':print(json.dumps(run(),indent=2))
