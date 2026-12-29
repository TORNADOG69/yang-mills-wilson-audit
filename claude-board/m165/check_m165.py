# M165: R <= r* is, to 1e-4, the same condition as h2 <= .013 (h2 = excited trace of G^2 relative to lambda0^2 on the 3^3 box).
import math
r=1.026101513275
lo,hi=0,0.1
for _ in range(200):
    x=(lo+hi)/2
    if (1+x)**2/(1+x*x)<=r: lo=x
    else: hi=x
print("R<=r*  =>  h2 <=",round(lo,9),"(h4 <= h2^2)")
rlo=.24019372; B=1.2736
h4lo=27*rlo**12/B**2
print("h2 <= .012967 with h4 >= 27 r^12/B^2 =",h4lo," gives R <=",(1+.012967)**2/(1+h4lo))
# MC (Dot, RB17, research 18e28d4): R ~ 1.0122 and 1.0176: implied h2 ranges
for R in (1.0122,1.0176):
    print("R =",R," -> h2 ~",round(math.sqrt(R)-1,5))
