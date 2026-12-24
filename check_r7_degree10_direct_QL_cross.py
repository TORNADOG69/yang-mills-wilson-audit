"""Exact cross of all-pair centered quadratic residual with linear means.
No scalar union or whole-tail closure asserted.
"""
from fractions import Fraction as Q
r=Q(".2402"); lo=Q(".24019372")
eta4n=Q("1.563"); eta4c=Q("4.43")
eta6n=Q("188.76");eta6c=Q("31.25")
assert eta4c**2 > Q(".000652")/3/lo**8
assert eta6n**2 > Q(".0013138")/lo**12
assert eta6c**2 > Q(".000036")/lo**12
M4=Q("70.66");M6=Q("27108")
assert M4>eta4n*192*Q(".485208")**2
assert M6>eta6n*(384*Q(".214")**2+768*Q(".367")**2+256*Q(".297")**2)
# Note rounding eta6n to 188.76 raises M6 above 27107 marginally; if necessary increase.
N4=192*(2+Q(".485208"))**2
N6=384*(2+Q(".214"))**2+768*(2+Q(".367"))**2+256*(2+Q(".297"))**2
for n4,n6,e4,e6,ca,cb in [(N4,N6,eta4n,eta6n,Q(".004533"),Q(".006411")),(64,1536,eta4c,eta6c,Q(".001774"),Q(".001179"))]:
    assert ca**2 > r**20*e4*n4*M6
    assert cb**2 > r**20*e6*n6*M4
    print("cross caps",float(ca),float(cb))
