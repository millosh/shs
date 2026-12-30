import json
def bounds(n,f,v):
 return {'total':n,'forward':f,'verb_verb':v,'conditional_count_bounds':[max(0,f+v-n),min(f,v)],'conditional_percent_bounds':[100*max(0,f+v-n)/v,100*min(f,v)/v]}
print(json.dumps({'SET':bounds(750,535,414),'ParCoLab':bounds(1165,786,660)},indent=2))
