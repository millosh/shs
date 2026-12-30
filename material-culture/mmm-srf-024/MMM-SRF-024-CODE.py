import json
def run():
 earlier=4403
 vals=[n-earlier for n in range(4650,4750)]
 # Conditional nearest hundred, half-up. Gross accession count equals net plus removals.
 return dict(announcement_count=earlier,undated_catalog_approx=4700,conditional_catalog_range=[4650,4749],net_range=[min(vals),max(vals)],gross_additions_if_losses_0_to_100=[min(vals),max(vals)+100],compatible_same_count=earlier in range(4650,4750))
if __name__=='__main__':print(json.dumps(run(),indent=2))
