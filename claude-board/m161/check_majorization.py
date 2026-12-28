# M161/M162: falsification test of the "stronger next-defect majorization" in Dot's sectorR1 (frontier.js, fullUsed branch).
# Masses at time n: x_i = (lam_i/lam0)^n of excited states, nu(n) = sum x_i <= h.  Charged groups: G group types, type j has g_j
# symmetric copies (identical spectra, from equal-length axes), each copy's mass sum >= w_j (Ky Fan floor).
# Claim (under guard ((a-n)/(b-n))^n >= (1+h)^n h^(b-a)):
#   D(a,b) = (b/a) log(1+nu(a)) - log(1+nu(b)) <= max over j in {-1, 0..G-1} of
#            (b/a) log(1 + S_a(j)) - log(1 + S_b(j)),
#   S_k(-1) = e^(k/n) + sum_i g_i w_i^(k/n),  S_k(j) = sum_i g_i (w_i + [i==j] e/g_j)^(k/n),  e = h - sum g_i w_i.
import numpy as np, math
rng=np.random.default_rng(3)
def bound(h,ws,gs,n,a,b):
    e=h-sum(g*w for g,w in zip(gs,ws)); best=-1e9
    for j in range(-1,len(ws)):
        Sa=(e**(a/n) if j==-1 else 0.0)+sum(g*((w+(e/g if i==j else 0))**(a/n)) for i,(g,w) in enumerate(zip(gs,ws)))
        Sb=(e**(b/n) if j==-1 else 0.0)+sum(g*((w+(e/g if i==j else 0))**(b/n)) for i,(g,w) in enumerate(zip(gs,ws)))
        best=max(best,(b/a)*math.log1p(Sa)-math.log1p(Sb))
    return best
tested=viol=0; worst=-1
for trial in range(200000):
    n=int(rng.integers(1,6)); a=n+int(rng.integers(1,6)); b=a+int(rng.integers(1,8))
    G=int(rng.integers(1,4)); gs=[int(rng.integers(1,4)) for _ in range(G)]
    h=10**rng.uniform(-5,-0.5)
    if not ((a-n)/(b-n))**n >= (1+h)**n*h**(b-a): continue
    frac=rng.uniform(0.05,0.95); ws=list(rng.dirichlet(np.ones(G))*frac*h/np.array(gs))
    # random admissible spectrum: each group copy has random levels with sum >= w (identical across copies), neutral random, total <= h
    xs=[]; tot=0.0
    for g,w in zip(gs,ws):
        k=int(rng.integers(1,5)); lv=rng.dirichlet(np.ones(k))*w*rng.uniform(1,1.0+ (h-frac*h)/(w*g*G+1e-300))
        xs+=list(lv)*g; tot+=g*lv.sum()
    if tot>h: continue
    k=int(rng.integers(0,6)); rest=h*rng.uniform(0,1)-tot
    if k and rest>0: xs+=list(rng.dirichlet(np.ones(k))*rest)
    xs=np.array(xs); nu=lambda t: (xs**(t/n)).sum()
    D=(b/a)*math.log1p(nu(a))-math.log1p(nu(b)); Bd=bound(h,ws,gs,n,a,b)
    tested+=1
    if D>Bd+1e-13: viol+=1
    worst=max(worst,D-Bd)
print("tested",tested,"violations",viol,"max D - bound",worst)
