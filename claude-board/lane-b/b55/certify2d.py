# Interval certificate for the 2D seed constants at e = 0.2 (mpmath iv, outward rounding)
from mpmath import iv, mpf
iv.dps=40
def F(u): return -iv.log(1-(iv.exp(u)-1)**2/2)
e=iv.mpf('0.2')
a1=F(e); arg=2*e+a1; a2=F(arg); D=a2; H=2*a1+a2
c=iv.mpf('3.78'); cH=iv.mpf('5.02')
print("a1",a1,"a2=D2",a2,"H2",H,"F-arg",arg)
assert D.b < (c*e*e).a, "D2 <= c e^2"
assert H.b < (cH*e*e).a, "H2 <= cH e^2"
assert (c*e).b < 1, "q<1"
assert (2*cH/c**2).b < 1, "2cH/c^2<1"
assert arg.b < iv.log(1+iv.sqrt(2)).a
print("PASS: z(n0)<=0.2 => D2<=3.78x^2, H2<=5.02x^2, q=0.756, gap >= log(1/0.756)/n0 =",iv.log(1/(c*e)))
