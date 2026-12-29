"""Six abstract slots with separate location exchange and local symbol relabeling."""
from itertools import product
import json
def swap(x,i,j):
 y=list(x);y[i],y[j]=y[j],y[i];return tuple(y)
def flip(x,k):
 y=list(x);y[k]=1-y[k];return tuple(y)
def solve():
 counts={'total':0,'noncommuting':0,'noncommuting_equal_global_count':0,'noncommuting_equal_global_different_zone':0}
 witness=None
 for x in product((0,1),repeat=6):
  for i,j,k in product(range(3),range(3,6),range(3)):
   a=swap(flip(x,k),i,j);b=flip(swap(x,i,j),k);counts['total']+=1
   if a==b:continue
   counts['noncommuting']+=1
   if sum(a)==sum(b):
    counts['noncommuting_equal_global_count']+=1
    if sum(a[:3])!=sum(b[:3]):
     counts['noncommuting_equal_global_different_zone']+=1
     if witness is None:witness={'initial':x,'swap':[i,j],'flip':k,'flip_then_swap':a,'swap_then_flip':b}
 return {'counts':counts,'witness':witness}
if __name__=='__main__':print(json.dumps(solve(),indent=2,sort_keys=True))
