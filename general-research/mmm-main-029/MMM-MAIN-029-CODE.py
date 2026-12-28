"""Constructed semantic navigation, not real authorization or infrastructure."""
from itertools import product
import json
nodes=("S","D","T","E","F");goals=("T","E","F")
base=(("A","S"),("S","D"),("D","T"),("D","E"),("D","F"))
optional=base+(("S","T"),("S","E"),("S","F"))
def reach(edges,allowed):
    seen={"A"}
    while True:
        new=seen|{b for a,b in edges if a in seen and b in allowed}
        if new==seen:return seen
        seen=new
def run():
    c={"cases":0,"strict_goal_gain":0,"equal_goal_reach":0,"all_eligible_goals_mandatory":0,"all_eligible_goals_optional":0,"nonempty_eligible":0};w=None
    for present in product((0,1),repeat=5):
      for permit in product((0,1),repeat=4):
        eligible={v for v,p in zip(("D",)+goals,permit) if p};allowed=({"A"}|{v for v,p in zip(nodes,present) if p})&({"A","S"}|eligible)
        target=set(goals)&allowed
        a,b=reach(base,allowed)&target,reach(optional,allowed)&target
        assert a<=b;c["cases"]+=1;c["strict_goal_gain" if a<b else "equal_goal_reach"]+=1
        if target:
            c["nonempty_eligible"]+=1;c["all_eligible_goals_mandatory"]+=a==target;c["all_eligible_goals_optional"]+=b==target
        if a<b and w is None:w={"allowed":sorted(allowed),"eligible_goals":sorted(target),"mandatory":sorted(a),"optional":sorted(b)}
    return {"counts":c,"witness":w}
if __name__=="__main__":print(json.dumps(run(),indent=2,sort_keys=True))
