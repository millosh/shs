"""Invented agreement-state ledger; research only, not law or permission enforcement."""
import itertools,json
E='SAPTC' # start, accrue, settle, terminate, close record
def evaluate(trace):
 started=False;active=False;owed=0;closure=False
 for e in trace:
  if e=='S' and not started:started=True;active=True
  elif e=='A' and active:owed+=1
  elif e=='P' and owed:owed-=1
  elif e=='T' and active:active=False;closure=True
  elif e=='C' and not active and closure:closure=False
 return started,active,owed,closure
def run():
 r={k:0 for k in ('traces','terminated','terminated_unsettled','terminated_closure','terminated_either','terminated_both','not_started','active')}
 for trace in itertools.product(E,repeat=6):
  s,a,o,c=evaluate(trace);r['traces']+=1
  if not s:r['not_started']+=1
  elif a:r['active']+=1
  else:
   r['terminated']+=1
   r['terminated_unsettled']+=o>0;r['terminated_closure']+=c
   r['terminated_either']+=bool(o or c);r['terminated_both']+=bool(o and c)
 return r
if __name__=='__main__':print(json.dumps(run(),sort_keys=True,indent=2))
