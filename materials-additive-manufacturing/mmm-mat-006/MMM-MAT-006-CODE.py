"""Finite integer-grid nesting of padded rectangles, not manufacturing instructions."""
import json
from functools import lru_cache
BOARDS=[(5,4),(5,5),(6,5),(7,5),(6,6),(7,6)]
def solve(w,h):
    full=(1<<(w*h))-1
    @lru_cache(None)
    def rec(mask):
        if mask==full:return ()
        rem=full^mask; i=(rem&-rem).bit_length()-1; y,x=divmod(i,w)
        best=rec(mask|(1<<i))
        for a,b in [(3,2),(2,3)]:
            if x+a>w or y+b>h:continue
            tile=sum(1<<((y+j)*w+x+k) for j in range(b) for k in range(a))
            if mask&tile:continue
            trial=((x,y,a,b),)+rec(mask|tile)
            if len(trial)>len(best):best=trial
        return best
    place=rec(0);return place,rec.cache_info().currsize
def main():
    rows=[]
    for w,h in BOARDS:
        fixed=max((w//3)*(h//2),(w//2)*(h//3))
        p,count=solve(w,h)
        rows.append({'board':[w,h],'uniform_regular_grid_best':fixed,'mixed_optimum':len(p),'area_upper_bound':w*h//6,'placements':p,'enumerated_memo_states':count,'nominal_reserved_area_fraction':round(len(p)*6/(w*h),6)})
    return {'classification':'ideal padded 3x2 unit rectangles, allowed 90 degree in-plane rotation, integer coordinates only','rows':rows}
if __name__=='__main__':print(json.dumps(main(),indent=2))
