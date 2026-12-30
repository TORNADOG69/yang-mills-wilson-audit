# F11: largest beta at which the certified box values close T = exp(f)-1 <= a for clusters whose pieces are degree-2 surfaces (weight <= 4u^n).
from math import *
def I(n,x): return sum((x/2)**(2*k+n)/(factorial(k)*factorial(k+n)) for k in range(40))
box={.25:.0040621,.26:.0057494,.27:.0084966,.28:.0128500,.29:.0195657,.30:.0305113}
mc={.28:.0022,.30:.00334,.32:.00515,.33:.006345,.34:.007872,.35:.00963,.36:.01186}
def ok(b,tab):
    u=I(2,b)/I(1,b);best=None
    for up,q in tab.items():
        e=up*(1-3*q)**2;rem=3*(q-4*up**6*(1-3*q)**12)
        for i in range(1,120):
            a=i/1000;r=u*exp(2*a)*(1+a)**2/e   # assume T<=a, check
            if r>=1: continue
            f=48*u**6*exp(12*a)*(1+a)**11+4*rem*r**10
            if exp(f)-1<=a and (best is None or a-f>best[0]): best=(a-f,up,a)
    return u,best
for name,t in(('box (exact finite sums, floating point)',box),('Monte Carlo q',mc)):
    b=max((k/100 for k in range(20,130) if ok(k/100,t)[1]),default=None);print(name,'beta up to',b,ok(b,t))
