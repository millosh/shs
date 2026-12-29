from collections import defaultdict
import json
G={(i,j) for i in range(4) for j in range(4)}
D4=((0,1),(0,-1),(1,0),(-1,0));D8=tuple((i,j) for i in (-1,0,1) for j in (-1,0,1) if i or j)
def components(cells,d):
    remaining=set(cells);cc=[]
    while remaining:
        todo=[min(remaining)];remaining.remove(todo[0]);component=set(todo)
        while todo:
            i,j=todo.pop()
            for a,b in d:
                q=(i+a,j+b)
                if q in remaining:remaining.remove(q);todo.append(q);component.add(q)
        cc.append(component)
    return cc
def classify(mask):
    f={(i,j) for i,j in G if mask>>(4*i+j)&1}
    if len(components(f,D4))!=1:return None
    perimeter=sum((i+a,j+b) not in f for i,j in f for a,b in D4)
    # padded background, unique exterior connected component
    bg={(i,j) for i in range(-1,5) for j in range(-1,5)}-f
    holes=len(components(bg,D8))-1
    return len(f),perimeter,holes
def run():
    cells=defaultdict(dict);n=0
    for mask in range(1,1<<16):
        v=classify(mask)
        if v is None:continue
        a,p,h=v;n+=1;cells[a,p].setdefault(h,mask)
    ambiguous=[(k,v) for k,v in sorted(cells.items()) if len(v)>1]
    k,v=ambiguous[0]
    return dict(connected_masks=n,area_perimeter_cells=len(cells),ambiguous_hole_cells=len(ambiguous),maximum_hole_gap=max(max(v)-min(v) for v in cells.values()),witness_area=k[0],witness_perimeter=k[1],witness_masks_by_hole_count=v)
if __name__=='__main__':print(json.dumps(run(),indent=2))
