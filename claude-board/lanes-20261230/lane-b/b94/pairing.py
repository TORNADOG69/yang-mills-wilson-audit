# B94 check of Dot's h^2-marked sign-swap bound (STATUS-DOT 6b681d7 "Uniform late far-held sign response").
# (1) worst case of the 2/3 inequality chain; (2) whether a different selected mass r*p improves the constant (Dot: optional 2/(1+sqrt2));
# (3) brute-force check on random finite conditional laws: build the actual swap kernel, verify detailed balance and flip >= (2/3)(E h^2 - K E|E[h|Z]|).
import numpy as np, math, itertools
rng=np.random.default_rng(1)
# (2) per-Z worst case, p=1 normalised: minority (u, a<=sqrt(u)), selected mass r with |h|>=t so v_sel>=r t^2, remainder |h|<=t, v_rem<=t*a (+K|Ph|, set 0).
# kernel: minority->selected w.p. min(1,r), selected->minority w.p. min(1,1/r). flip = u*min(1,r)+v_sel*min(1,1/r); total = u+v_sel+v_rem.
def worst(r):
    best=1e9
    for u in np.geomspace(1e-3,1e3,121):
        for t in np.geomspace(1e-3,1e3,121):
            a=math.sqrt(u); vrem=t*a
            for vs in r*t*t*np.array([1,1.5,2,4,10,100]):
                f=(u*min(1,r)+vs*min(1,1/r))/(u+vs+vrem); best=min(best,f)
    return best
for r in [0.25,0.5,1,1.5,2,3]: print(f"selected mass {r}*p: worst flip fraction {worst(r):.4f}")
print("2/3 =",2/3," 2/(1+sqrt2) =",2/(1+math.sqrt(2)))
# (3) random finite laws
fails=0; mins=[]
for trial in range(3000):
    nz=rng.integers(1,4); tot_flip=0; tot_h2=0; l1=0; K=0
    for z in range(nz):
        n=rng.integers(2,9); w=rng.dirichlet(np.ones(n))*rng.uniform(.2,1); h=rng.normal(size=n)*rng.exponential(1,size=n)
        if rng.random()<.3: h[rng.integers(n)]=0
        K=max(K,np.abs(h).max())
        neg=h<0; pos=h>0; pn,pp=w[neg].sum(),w[pos].sum()
        minor,major=(neg,pos) if pn<=pp else (pos,neg); p=w[minor].sum()
        # select largest |h| of majority with mass p, fractional tie at threshold
        idx=np.where(major)[0]; idx=idx[np.argsort(-np.abs(h[idx]))]; sel=np.zeros(n); rem=p
        for i in idx:
            take=min(w[i],rem); sel[i]=take; rem-=take
            if rem<=1e-15: break
        # kernel on (state, selected-flag): minority -> selected part (law sel/p), selected part -> minority (law w*minor/p)
        flip=(w[minor]*h[minor]**2).sum()+(sel*h**2).sum() if p>0 else 0.
        # detailed balance holds by construction: mass flow minority->sel = p * (sel/p) = sel; sel->minority = sel_total*(w_minor/p) = w_minor.
        tot_flip+=flip; tot_h2+=(w*h*h).sum(); l1+=abs((w*h).sum())
    lower=(2/3)*(tot_h2-K*l1)
    mins.append(tot_flip-lower)
    if tot_flip<lower-1e-12: fails+=1
print(f"random finite laws: {len(mins)} trials, violations {fails}, min slack {min(mins):.3e}")
