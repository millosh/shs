import unittest,importlib.util
from itertools import product
from collections import Counter,deque
s=importlib.util.spec_from_file_location("model","MMM-MAIN-029-CODE.py");m=importlib.util.module_from_spec(s);s.loader.exec_module(m)
def bfs(edges,allowed):
    q=deque(["A"]);done={"A"}
    while q:
        a=q.popleft()
        for x,y in edges:
            if x==a and y in allowed and y not in done:done.add(y);q.append(y)
    return done
class Check(unittest.TestCase):
 def test_boolean_oracle(self):
    c=Counter()
    for S,D,T,E,F in product((0,1),repeat=5):
      for d,t,e,f in product((0,1),repeat=4):
        G={v for v,x,y in zip(m.goals,(T,E,F),(t,e,f)) if x and y};allowed={"A"}|({"S"} if S else set())|({"D"} if D and d else set())|G
        a=G if S and D and d else set();b=G if S else set()
        self.assertEqual(bfs(m.base,allowed)&G,a);self.assertEqual(bfs(m.optional,allowed)&G,b)
        c["cases"]+=1;c["strict_goal_gain" if a<b else "equal_goal_reach"]+=1
        if G:c["nonempty_eligible"]+=1;c["all_eligible_goals_mandatory"]+=a==G;c["all_eligible_goals_optional"]+=b==G
    self.assertEqual(dict(c),m.run()["counts"])
 def test_denied_nodes(self):
    self.assertEqual(m.reach(m.optional,{"A","S","T"}),{"A","S","T"});self.assertEqual(m.reach(m.base,{"A","S","T"}),{"A","S"})
 def test_inventory(self):
    self.assertEqual(m.run()["counts"]["cases"],512);self.assertIsNotNone(m.run()["witness"])
if __name__=="__main__":unittest.main()
