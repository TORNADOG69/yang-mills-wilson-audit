# M180 (C): cost of a time-tapered rotation in Separation-KL's curvature C, for a smooth rotation of physical amplitude omega on a box of
# physical side Lam = W a, W = 4L, taper over T = eps*L slices. ||u||^2 = W^3 a^2 w^2, ||grad u||^2 ~ W a^2 w^2 (unit profile constant).
import sympy as sp
beta,Lam,w,eps,a=sp.symbols('beta Lambda omega epsilon a',positive=True)
W=Lam/a; L=W/4; T=eps*L
temporal=beta*W**3*a**2*w**2/T; spatial=beta*W*a**2*w**2*T
C=sp.simplify(temporal+spatial); d=36*eps            # d: block budget ~ T * (36/L) from M178's comparator rate
print("C(eps)        =",sp.factor(C))
print("C*d           =",sp.expand(sp.simplify(C*d)), "  -> min over eps is 144*beta*Lambda^2*omega^2 (eps -> 0)")
print("untapered C   =",sp.simplify(beta*W**3*a**2*w**2), "  (diverges like beta/a)")
