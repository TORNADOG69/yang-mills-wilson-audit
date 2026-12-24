# X34: one-loop anomalous dimensions of twist-2 gluon operators in pure SU(N) YM (n_f = 0), normalization gamma = (alpha_s/4pi) gamma0(n),
# gamma0_gg(n) = 2 C_A [4 S1(n) - 11/3 - 4/(n(n-1)) - 4/((n+1)(n+2))]  (standard LO DGLAP moments; C, literature).
# n = 2 is the gluon stress tensor: gamma0 must vanish (Ward identity / momentum conservation).
from fractions import Fraction as Fr
import math
CA=2
def S1(n): return sum(Fr(1,k) for k in range(1,n+1))
def g0(n): return 2*CA*(4*S1(n)-Fr(11,3)-Fr(4,n*(n-1))-Fr(4,(n+1)*(n+2)))
for n in [2,4,6]:
    print("n=%d gamma0_gg = %s = %.4f"%(n,g0(n),float(g0(n))))
# per-step coherent factor over a binary blocking chain from g0^2 to g_k^2 with one-loop running 1/g^2(j) = 1/g0^2 - 2 b0 ln2 j,
# b0 = 11 C_A/(48 pi^2). Operator with gamma = c g^2: ln prod = sum_j c g_j^2 ln 2; with gamma = c' g^4 (stress tensor via Z_T = 1 + z1 g^2): sum c' g_j^4 ln2.
b0=11*CA/(48*math.pi**2)
def chain(g0sq,gksq):
    js=[]; j=0
    while True:
        inv=1/g0sq-2*b0*math.log(2)*j
        if inv<=1/gksq: break
        js.append(1/inv); j+=1
    return js
for g0sq in [0.5,0.1,0.01,0.001]:
    gs=chain(g0sq,1.0)
    s2=sum(gs)*math.log(2); s4=sum(g*g for g in gs)*math.log(2)
    print("g0^2=%g: steps=%d, sum g^2 ln2 = %.3f (grows like ln(1/g0^2)/(2b0)), sum g^4 ln2 = %.4f (converges)"%(g0sq,len(gs),s2,s4))
print("gamma for twist-2 n=4 per unit ln mu: gamma0/(16 pi^2) g^2 = %.4f g^2"%(float(g0(4))/(16*math.pi**2)))
