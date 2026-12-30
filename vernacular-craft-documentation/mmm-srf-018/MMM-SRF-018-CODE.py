import math,json
# Dimensionless ideal open cylinder, reference radius=height=1; pi cancels.
# V ratio=100. Surface (bottom + side) / pi = r^2+2rh.
models={'similar':(100**(1/3),100**(1/3)),'fixed_height':(10,1),'fixed_radius':(1,100)}
print(json.dumps({'source_capacity_litres':[1,100],'volume_ratio':100,'reference_surface_coefficient':3,'models':{k:{'radius_ratio':round(r,10),'height_ratio':round(h,10),'surface_ratio':round((r*r+2*r*h)/3,10),'surface_per_volume_ratio':round((r*r+2*r*h)/300,10)} for k,(r,h) in models.items()}},indent=2))
