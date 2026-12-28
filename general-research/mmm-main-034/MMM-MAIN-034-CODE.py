"""Synthetic document selection only; not a legal decision system."""
import itertools,json
# id, jurisdiction, accessible from, effective from, effective until, authority, asserted label
DOCS=(('a','A',0,0,4,2,'x'),('b','A',1,2,4,2,'y'),('c','B',2,2,4,2,'z'),('d','A',3,0,4,0,'y'),('e','A',1,1,4,1,'z'),('f','A',2,2,4,2,'z'))
def resolve(rows,j,t):
 available=[r for r in rows if r[2]<=t]
 naive=max(available,key=lambda r:(r[2],r[0]))[0] if available else None
 eligible=[r for r in available if r[1]==j and r[3]<=t<r[4] and r[5]>0]
 if not eligible:return naive,[],None
 best=max((r[5],r[3]) for r in eligible)
 top=[r for r in eligible if (r[5],r[3])==best]
 return naive,sorted(r[0] for r in top),top[0][6] if len({r[6] for r in top})==1 else None
def run():
 counts={k:0 for k in ('cases','naive_no_document','scoped_no_document','ambiguous','naive_not_top','naive_wrong_jurisdiction','naive_not_effective','naive_documentation_only','naive_lower_priority')}
 for flags in itertools.product((0,1),repeat=len(DOCS)):
  rows=[r for r,f in zip(DOCS,flags) if f]
  for j,t in itertools.product('AB',range(4)):
   n,top,label=resolve(rows,j,t);counts['cases']+=1
   if n is None:counts['naive_no_document']+=1
   if not top:counts['scoped_no_document']+=1
   if top and label is None:counts['ambiguous']+=1
   if n and n not in top:
    counts['naive_not_top']+=1
    r=next(r for r in rows if r[0]==n)
    if r[1]!=j:reason='wrong_jurisdiction'
    elif not r[3]<=t<r[4]:reason='not_effective'
    elif r[5]==0:reason='documentation_only'
    else:reason='lower_priority'
    counts['naive_'+reason]+=1
 return counts
if __name__=='__main__':print(json.dumps(run(),indent=2,sort_keys=True))
