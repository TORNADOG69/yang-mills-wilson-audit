# D30: independent interval-arithmetic check of Dot's seed recurrence constants.
from mpmath import iv, mp, mpf
iv.dps = 60
def F(u):  # F(u) = -log(1 - (e^u - 1)^2 / 2), u interval
    w = (iv.exp(u) - 1)**2 / 2
    assert w.b < 1
    return -iv.log(1 - w)
def rec(x):
    a1 = F(x); a2 = F(2*x + a1); a3 = F(4*x + 2*a1 + a2); a4 = F(8*x + 4*a1 + 2*a2 + a3)
    args = [x, 2*x+a1, 4*x+2*a1+a2, 8*x+4*a1+2*a2+a3]
    H = 8*a1 + 4*a2 + 2*a3 + a4
    return (a1,a2,a3,a4), args, H
log1s2 = iv.log(1+iv.sqrt(2))
for e_str, Cz_str, CH_str in [('0.022','43','74'), ('0.023','869/20','75')]:
    e = iv.mpf(e_str) if '/' not in e_str else None
    from fractions import Fraction
    ef = Fraction(e_str); e = iv.mpf(ef.numerator)/ef.denominator
    Cz = Fraction(Cz_str); CH = Fraction(CH_str)
    a, args, H = rec(e)
    print(f"e = {e_str}")
    for i,(ai,ar) in enumerate(zip(a,args)): print(f"  a{i+1} in [{mp.nstr(ai.a,12)}, {mp.nstr(ai.b,12)}]  argument upper {mp.nstr(ar.b,10)} (< log(1+sqrt2) = {mp.nstr(log1s2.a,8)}: {ar.b < log1s2.a})")
    D4 = a[3]
    print(f"  D4(e) <= {mp.nstr(D4.b,15)}   Cz e^2 = {mp.nstr((iv.mpf(Cz.numerator)/Cz.denominator*e*e).a,15)}   D4 <= Cz e^2: {D4.b <= (iv.mpf(Cz.numerator)/Cz.denominator*e*e).a}")
    print(f"  H4(e) <= {mp.nstr(H.b,15)}   CH e^2 = {mp.nstr((iv.mpf(CH.numerator)/CH.denominator*e*e).a,15)}   H4 <= CH e^2: {H.b <= (iv.mpf(CH.numerator)/CH.denominator*e*e).a}")
    q = Fraction(Cz)*ef; print(f"  q = Cz*e = {q} = {float(q):.6f} < 1: {q<1};  2 CH / Cz^2 = {float(2*CH/Cz**2):.5f} < 1: {2*CH/Cz**2 < 1};  log(1/q) = {mp.nstr(-iv.log(iv.mpf(q.numerator)/q.denominator).a,10)}")
    # Dot's printed outward a_i bounds
print("Dot's printed outward bounds for e=0.022: a_i <= (248,1025,4405,20695)e-6; H4 <= 35589e-6")
