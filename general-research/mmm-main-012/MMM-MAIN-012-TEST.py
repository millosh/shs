import importlib.util,pathlib,itertools,unittest
s=importlib.util.spec_from_file_location('m',pathlib.Path(__file__).with_name('MMM-MAIN-012-CODE.py'));m=importlib.util.module_from_spec(s);s.loader.exec_module(m)
# Tick-by-tick simulation with independent stage state and queue.
def tick(order,setup):
    jobs=m.JOBS; source=list(order); ready=[]; first=None; second=None;prev=None;t=0
    while source or ready or first or second:
        if first is None and source:
            k=source.pop(0);first=[k,jobs[k][0]]
        if second is None and ready:
            k=ready.pop(0);f=jobs[k][2];d=setup if prev is not None and prev!=f else 0;second=[k,jobs[k][1]+d];prev=f
        if first:
            first[1]-=1
            if first[1]==0:ready.append(first[0]);first=None
        if second:
            second[1]-=1
            if second[1]==0:second=None
        t+=1
        assert t<200
    return t
class Test(unittest.TestCase):
    def test_all_schedules(self):
        for setup in range(7):
            for order in itertools.permutations(m.JOBS):
                self.assertEqual(tick(order,setup),m.makespan(order,setup)[0])
    def test_optimum_and_baseline(self):
        for row in m.main()['rows']:
            scores=[tick(o,row['setup']) for o in itertools.permutations(m.JOBS)]
            self.assertEqual(row['optimal_makespan'],min(scores));self.assertEqual(row['optimal_order_count'],scores.count(min(scores)))
        self.assertEqual(m.main()['rows'][0]['gap'],0)
    def test_reversal_and_lower_bound(self):
        rows=m.main()['rows'];self.assertTrue(any(r['gap']>0 for r in rows[1:]))
        for r in rows:self.assertGreaterEqual(r['optimal_makespan'],max(sum(j[i] for j in m.JOBS.values()) for i in [0,1]))
if __name__=='__main__':unittest.main()
