# NON-RIGOROUS sanity check (M137/z3) of the three exact 2D inputs on the 2x2 periodic torus at beta = 1:
# P = E[chi_1/2(U_p)], e = E[chi_1(h)], c = E[chi_1/2(h_0) chi_1/2(h_1)].  Exact: .48652107, .00331980, .11518001.
# Independent sampling: tree gauge + plaquette variables is avoided; plain Metropolis on the 8 links.
import numpy as np
rng = np.random.default_rng(7)
NCH, NSW = 20000, 400
def qm(a, b):
    a0,a1,a2,a3 = np.moveaxis(a,-1,0); b0,b1,b2,b3 = np.moveaxis(b,-1,0)
    return np.stack([a0*b0-a1*b1-a2*b2-a3*b3, a0*b1+a1*b0+a2*b3-a3*b2, a0*b2-a1*b3+a2*b0+a3*b1, a0*b3+a1*b2-a2*b1+a3*b0], -1)
cj = lambda a: a*np.array([1,-1,-1,-1])
# links: A[x,y] dir-1 from (x,y), B[x,y] dir-2 from (x,y); plaquette at (x,y): A[x,y] B[x+1,y] A[x,y+1]^-1 B[x,y]^-1
U = rng.normal(size=(NCH,2,2,2,4)); U /= np.linalg.norm(U,axis=-1)[...,None]
def plaqs(U):
    A, B = U[:,0], U[:,1]; out = []
    for x in range(2):
        for y in range(2):
            out.append(qm(qm(qm(A[:,x,y], B[:,(x+1)%2,y]), cj(A[:,x,(y+1)%2])), cj(B[:,x,y]))[:,0])
    return np.array(out)  # cos theta_p
def action(U): return plaqs(U).sum(0)
def rand_near(eps, n):
    v = rng.normal(size=(n,3))*eps; q = np.concatenate([np.ones((n,1)), v], 1); return q/np.linalg.norm(q,axis=1)[:,None]
acc_tot=0; meas=[]
for sw in range(NSW+100):
    for d in range(2):
        for x in range(2):
            for y in range(2):
                old = U[:,d,x,y].copy(); S0 = action(U)
                U[:,d,x,y] = qm(rand_near(0.9,NCH), old); S1 = action(U)
                rej = rng.random(NCH) >= np.exp(np.minimum(0, S1-S0))
                U[rej,d,x,y] = old[rej]
    if sw >= 100:
        p = plaqs(U); A = U[:,0]
        h0 = qm(A[:,0,0], A[:,1,0])[:,0]; h1 = qm(A[:,0,1], A[:,1,1])[:,0]
        meas.append([(2*p).mean(0).mean(), (4*h0**2-1).mean(), (4*h0*h1).mean()])
m = np.array(meas); print("MC  P, e, c =", m.mean(0), " (rough s.e.", m.std(0)/np.sqrt(len(m)), ", autocorrelated)")
print("exact          ", [0.4865210690721, 0.003319795249471, 0.1151800084799])
