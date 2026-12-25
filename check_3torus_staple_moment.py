from fractions import Fraction as F
import itertools,math
L=3;V=list(itertools.product(range(L),repeat=3));ix={v:i for i,v in enumerate(V)}
def step(v,a,d=1):return tuple((x+(d if j==a else 0))%L for j,x in enumerate(v))
def edge(v,a,d=1):return 3*ix[v if d==1 else step(v,a,-1)]+a
plaq=[(edge(v,a),edge(step(v,a),b),edge(step(v,b),a),edge(v,b)) for v in V for a,b in itertools.combinations(range(3),2)]
conf={tuple(sorted(x)) for p in plaq for x in itertools.combinations(p,2)}
rho=F(658048,10**6)
# Four oriented staples joining origin to its +x neighbor, with central x-link removed.
v=(0,0,0);a=0;st=[]
for b in (1,2):
 for d in (-1,1):
  u=step(v,b,d);w=step(u,a)
  st.append({edge(v,b,d),edge(u,a),edge(w,b,-d)})
def maxind(S):
 S=list(S)
 return max(len(t) for k in range(len(S)+1) for t in itertools.combinations(S,k) if all(tuple(sorted(x)) not in conf for x in itertools.combinations(t,2)))
ks=[]
for A,B in itertools.combinations(st,2):
 s=A^B;assert len(s)==6;ks.append(maxind(s))
E2=4+2*sum(rho**k for k in ks)
print('staple private masks',ks,'E kappa^2 <=',float(E2),E2)
# I_j(x) series using exact positive remainder; r2=I3/I1.
def bessel(n,x,N=36):
 t=(x/2)**n/F(math.factorial(n));s=t
 for k in range(N):
  t*=x*x/F(4*(k+1)*(n+k+1));s+=t
 ratio=x*x/F(4*(N+1)*(n+N+1))
 return s,s+t*ratio/(1-ratio)
# monotonicity of I3/I1: r2=r_1*r_{adjacent}; both adjacent Bessel ratios increase on x≥0 (standard known Bessel ratio monotonicity, or prove using positive vMF radial moment).
# For independent interval proof without monotonicity bound numerator at upper x, denominator at lower x.
coef=F(252,100000)
# near zero r2<=x²/24 from comparing positive I3/I1 coefficients; at x<=1 ratio cubed/x²<=1/24³
assert F(1,24**3)<coef
for i in range(1000,4000):
 lo=F(i,1000);hi=F(i+1,1000)
 u=bessel(3,hi)[1]/bessel(1,lo)[0]
 assert u**3<=coef*lo**2,(i,float(u**3/lo**2))
Er23=coef*E2;Vraw=1+3*Er23
rlo=F(24019372,10**8);rhi=F(1201,5000)
diag=27*rhi**6*Vraw**2
print('E r2^3 <=',float(Er23),'winding raw second',float(Vraw),'D3 diagonal HS² upper',float(diag),'normalized L >=',float(1+324*rlo**6))
print('3torus conditional staple + Bessel exact PASS')
