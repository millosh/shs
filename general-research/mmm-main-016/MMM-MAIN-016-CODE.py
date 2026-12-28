"""Two-good, two-period artificial national-account index audit."""
import itertools as it, fractions as fr, collections,json
F=fr.Fraction
def dot(a,b):return sum(x*y for x,y in zip(a,b))
def sign(x):return (x>1)-(x<1)
def indexes(p,q,r,s):
    a,b,c,d=dot(p,q),dot(p,s),dot(r,q),dot(r,s)
    return F(d,a),F(b,a),F(d,c),F(b*d,a*c),F(c*d,a*b)
def run():
    vec=list(it.product(range(1,4),repeat=2));n=collections.Counter();ex={}
    for p,q,r,s in it.product(vec,repeat=4):
        v,l,h,Q2,P2=indexes(p,q,r,s);assert Q2*P2==v*v
        a,b=sign(v),sign(Q2)
        k=f'{a},{b}';n[k]+=1
        if k not in ex:ex[k]={'p0':p,'q0':q,'p1':r,'q1':s,'nominal_ratio':str(v),'Fisher_quantity_squared':str(Q2),'Fisher_price_squared':str(P2)}
        if sign(l)*sign(h)==-1:n['strict_quantity_index_disagreement']+=1
        if sign(l)!=sign(h):n['any_quantity_index_disagreement']+=1
    return {'cases':len(vec)**4,'nominal_vs_Fisher_quantity':{k:v for k,v in sorted(n.items()) if ',' in k},'strict_nominal_real_reversals':n['1,-1']+n['-1,1'],'strict_Laspeyres_Paasche_reversals':n['strict_quantity_index_disagreement'],'any_Laspeyres_Paasche_sign_disagreement':n['any_quantity_index_disagreement'],'examples':ex}
if __name__=='__main__':print(json.dumps(run(),indent=2))
