"""MMM-MICRO-001: observational contrast comparability gate + synthetic reversal.
All numerical event counts are invented; no participant-level data or interventions.
"""
import json
from fractions import Fraction
FIELDS=("feature_definition","measure","contrast","population","endpoint","estimand")
# Abstract-derived evidence descriptors, not harmonized effect estimates.
CLAIMS=(
 {"id":"W21","source":"https://doi.org/10.1038/s42255-021-00348-0",
  "feature_definition":"high Bacteroides dominance","measure":"dominance measure; exact definition requires full methods",
  "contrast":"high versus lower dominance in older participants","population":"older participants; mortality analysis cohort",
  "endpoint":"survival over four years","estimand":"reported observational association; effect estimate not extracted","direction":"lower survival"},
 {"id":"P23","source":"https://doi.org/10.1038/s43587-023-00389-y",
  "feature_definition":"Bacteroides-dominated enterotype","measure":"enterotype classification",
  "contrast":"centenarians versus older adult comparison group","population":"Guangxi China cross-sectional age groups",
  "endpoint":"enterotype over-representation","estimand":"reported cross-sectional group difference; effect estimate not extracted","direction":"higher representation"})
def compare(a,b):
    if not all(isinstance(record.get(k), str) and record[k].strip()
               for record in (a, b) for k in FIELDS):
        raise ValueError("required context missing or blank")
    differences=[k for k in FIELDS if a[k]!=b[k]]
    return {"left":a["id"],"right":b["id"],"mismatched_fields":differences,
            "disposition":"hold-comparison" if differences else "metadata-match-only",
            "limitation":"Exact metadata equality is necessary for this fixture gate, never sufficient for pooling or causality."}
# Toy counts: unrelated to W21, P23 and to any real microbes or patients.
STRATA=({"id":"A","x1_events":18,"x1_total":90,"x0_events":1,"x0_total":10},
        {"id":"B","x1_events":8,"x1_total":10,"x0_events":63,"x0_total":90})
def risk_difference(r):
    for c,n in ((r["x1_events"],r["x1_total"]),(r["x0_events"],r["x0_total"])):
        if type(c) is not int or type(n) is not int or not 0<=c<=n or n<=0:raise ValueError("bad count")
    return Fraction(r["x1_events"],r["x1_total"])-Fraction(r["x0_events"],r["x0_total"])
def run():
    separate=[risk_difference(r) for r in STRATA]
    pooled={k:sum(r[k] for r in STRATA) for k in STRATA[0] if k!="id"}
    equal_standardized=sum(separate,Fraction(0))/len(separate)
    return {"status":"abstract-context audit and synthetic nonclinical methods fixture",
      "claims":CLAIMS,"comparability":compare(*CLAIMS),
      "synthetic":{"invented_counts":STRATA,"within_stratum_risk_difference":[str(x) for x in separate],
                  "pooled_risk_difference":str(risk_difference(pooled)),"equal_stratum_standardized_rd":str(equal_standardized)},
      "limitations":"No raw study data, actual effect estimate, meta-analysis, clinical, biological or causal inference. Toy reversal is a possibility, not an explanation of W21/P23."}
if __name__=="__main__":print(json.dumps(run(),indent=2))
