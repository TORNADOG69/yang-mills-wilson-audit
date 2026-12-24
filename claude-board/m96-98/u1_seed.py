"""M98: Dot's purity defect d(n) for free lattice Maxwell (2 transverse polarizations, k != 0).
Shape: time extent n, spatial torus (2n)^3. Transfer energies from the exact Gaussian lattice dispersion
sinh(w/2)^2 = sum_i sin^2(k_i/2). d = 2 log Tr T^n - log Tr T^{2n} (vacuum energy cancels).
Each mode contributes 2*(-log(1-e^{-n w})) - (-log(1-e^{-2 n w})) >= 0. Holonomy/flux sectors of compact U(1)
only add nonnegative terms (more low states), so this is a lower bound for compact Villain at weak coupling (C).
Seed threshold: 0.022. Run: python3 u1_seed.py"""
import math
def d_lat(n):
    L=2*n; s=0.0
    for a in range(L):
        for b in range(L):
            for c in range(L):
                if a==b==c==0: continue
                q=sum(math.sin(math.pi*m/L)**2 for m in (a,b,c))
                x=n*2*math.asinh(math.sqrt(q))
                s+=2*(-2*math.log1p(-math.exp(-x))+math.log1p(-math.exp(-2*x)))
    return s
def d_cont(R=12):
    s=0.0
    for a in range(-R,R+1):
        for b in range(-R,R+1):
            for c in range(-R,R+1):
                if a==b==c==0: continue
                x=math.pi*math.sqrt(a*a+b*b+c*c)
                s+=2*(-2*math.log1p(-math.exp(-x))+math.log1p(-math.exp(-2*x)))
    return s
if __name__=="__main__":
    for n in (2,4,8,12,16): print("n=%2d  d=%.4f"%(n,d_lat(n)))
    print("continuum limit d_inf=%.4f  (threshold 0.022)"%d_cont())
    assert d_cont()>1.9 and all(d_lat(n)>1.9 for n in (2,4,8,12,16))
    print("PASS: free Maxwell fails the seed at every n")
