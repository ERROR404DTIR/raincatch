import argparse
p=argparse.ArgumentParser(description="Rainwater yield estimator");p.add_argument("--roof-m2",type=float,required=True);p.add_argument("--rain-mm",type=float,required=True);p.add_argument("--efficiency",type=float,default=80);a=p.parse_args()
if a.roof_m2<=0 or a.rain_mm<0 or not 0<=a.efficiency<=100:p.error("Roof must be positive; rainfall and efficiency must be within valid ranges")
litres=a.roof_m2*a.rain_mm*a.efficiency/100
print(f"Potential collected water: {litres:.1f} litres\\nEquivalent volume: {litres/1000:.3f} m³")
