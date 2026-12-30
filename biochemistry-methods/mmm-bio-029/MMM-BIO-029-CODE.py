from fractions import Fraction as F
from collections import defaultdict
import json
def q(x):return (x*100+F(1,2))//1
def run():
 h=defaultdict(list)
 for k in range(1,9):
  v=lambda x:2*k*x/(k+x)
  h[tuple(q(v(x)) for x in (F(1,20),F(1,10)))].append(k)
 return {'classes':[{'quantized_hundredths':list(a),'k':b,'unit_input_values':[str(F(2*k,k+1)) for k in b]} for a,b in sorted(h.items())],'parameter_pairs':8}
if __name__=='__main__':print(json.dumps(run(),sort_keys=True,indent=2))
