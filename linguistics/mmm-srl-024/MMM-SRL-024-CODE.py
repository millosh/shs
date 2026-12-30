from fractions import Fraction as F
import json
D={'NOUN':(3233,6422,23817),'ADJ':(2381,5125,11661),'VERB':(1268,3069,8413),'PROPN':(2123,2745,7412)}
def run():
 a={k:{'types_per_token':str(F(t,n)),'types_per_lemma':str(F(t,l)),'tokens_per_lemma':str(F(n,l))} for k,(l,t,n) in D.items()}
 ranks={q:sorted(D,key=lambda k:F(a[k][q]),reverse=True) for q in next(iter(a.values()))}
 return dict(counts=D,ratios=a,ranks=ranks)
if __name__=='__main__':print(json.dumps(run(),indent=2))
