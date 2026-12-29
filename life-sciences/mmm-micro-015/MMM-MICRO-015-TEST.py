import importlib.util,itertools,unittest
from collections import Counter
s=importlib.util.spec_from_file_location('m','MMM-MICRO-015-CODE.py');m=importlib.util.module_from_spec(s);s.loader.exec_module(m)
class Checks(unittest.TestCase):
    def test_matrix_oracle(self):
        c=Counter()
        for bits in itertools.product((0,1),repeat=16):
            if any(sum(bits[4*i+j] for j in range(4))!=2 for i in range(4)):continue
            if any(sum(bits[4*i+j] for i in range(4))!=2 for j in range(4)):continue
            adj=[[i==j or any(bits[4*k+i] and bits[4*k+j] for k in range(4)) for j in range(4)] for i in range(4)]
            e=sum(adj[i][j] for i in range(4) for j in range(i))
            for k in range(4):
                for i in range(4):
                    for j in range(4):adj[i][j]=adj[i][j] or (adj[i][k] and adj[k][j])
            n=sum(not any(adj[i][j] for j in range(i)) for i in range(4));c[f'{e} edges, {n} components']+=1
        self.assertEqual(dict(c),m.run()['classes'])
    def test_witnesses(self):
        self.assertEqual(m.graph(((0,1),(0,1),(2,3),(2,3))),(2,2));self.assertEqual(m.graph(((0,1),(1,2),(2,3),(0,3))),(4,1))
    def test_invariance(self):
        for rows in m.run()['witnesses'].values():self.assertEqual(m.graph(rows),m.graph(rows[::-1]))
if __name__=='__main__':unittest.main()
