from fractions import Fraction as F
import json
rows={'ADJ':[229,10538,200,694],'ADV':[242,2772,28,282],'DET':[33,115,1,None]}
out={}
for k,(cmp,pos,sup,empty) in rows.items():
 n=cmp+pos+sup
 out[k]={'nonempty':n,'comparative_share':str(F(cmp,n)),'superlative_share':str(F(sup,n)),'comparative_given_nonpositive':str(F(cmp,cmp+sup)),'comparative_to_superlative':str(F(cmp,sup))}
print(json.dumps({'rows':out,'comparative_count_order':sorted(rows,key=lambda k:rows[k][0],reverse=True),'comparative_share_order':sorted(rows,key=lambda k:F(rows[k][0],sum(rows[k][:3])),reverse=True),'nonpositive_comparative_share_order':sorted(rows,key=lambda k:F(rows[k][0],rows[k][0]+rows[k][2]),reverse=True),'total_nonempty':sum(sum(v[:3]) for v in rows.values())},sort_keys=True,indent=2))
