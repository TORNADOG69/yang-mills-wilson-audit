"""Rational operator/third Schatten tradeoff: conditional finite seed."""
from fractions import Fraction as Q
def sq(x):return x*x
def rt_check(x,y):assert y>=0 and y*y>x
r=Q(".2402")
l=Q(".005203"); assert r**4*Q("1.563")<l
o=Q(".037987");rt_check(Q(".001443"),o)
q=Q(".002579");rt_check(Q(".00000665"),q)
a,b,d=Q(".039076"),Q(".050785"),Q(".022289")
rt_check(Q(".293469")*l,a);rt_check(q,b);rt_check(Q(".013076")*o,d)
pp=Q(".01258");assert (a+b+d)**2<pp
f,w,x=Q(".004071"),Q(".000932"),Q(".012458")
rt_check(Q(".000016571"),f);rt_check(Q(".000000867"),w);rt_check(Q(".000155196914"),x)
eta=Q(".074");assert l+o+pp+f+w+x<eta
# single/double-sector sample HS triangle (all share exact charge block)
assert Q(".025")**2>Q(".000618167")
assert Q(".00721")**2>Q(".000155792897")/3
assert Q(".002")**2>Q(".000003189")
assert Q(".00114")**2>Q(".000003838606")/3
assert Q(".025")+Q(".00721")<eta and Q(".002")+Q(".00114")<eta
known=Q(".013463704");k=Q(".09988");assert k**3>eta*known
L=Q("1.156195");lim=Q(".0047")*3/4
cap=Q(".17596");assert cap**3<L**3*lim
# norm omission <=sqrt HS2 OR, stronger, cuberoot(eta_H * E_H)
tail=Q(".07608");assert k+tail<=cap
assert Q(".00578")<tail**2
assert Q(".000440")<tail**3
print("known op .074, Schatten3 <.09988; residual Schatten3 <=.07608; HS² .00578 or η_H E_H .000440 sufficient")
# Stronger trace-cube PSD expansion (noncommuting terms combined by trace cyclicity).
EH=Q(".00730")
rAE=Q(".009913882");rH=Q(".085440038")
rt_check(known*EH,rAE);rt_check(EH,rH)
U=eta*known+EH*rH+3*eta*rAE+3*eta*EH
assert U<L**3*lim
print("direct trace-cube: generic HS² .00730 sufficient; upper",float(U),"target",float(L**3*lim))
