# Heat-bath Monte Carlo for SU(2) Wilson LGT on the periodic 2^D torus, weight exp(beta * a0(U_p)) = exp((beta/2) Re Tr U_p).
# Measures <P> = mean a0(U_p) over all plaquettes, for thermodynamic integration:
#   d/dbeta log z_D = Nplaq * (<P>_beta - r1(beta)),  r1 = I2/I1.
import numpy as np, sys, json, time

def qmul(a, b):
    a0, a1, a2, a3 = a[..., 0], a[..., 1], a[..., 2], a[..., 3]
    b0, b1, b2, b3 = b[..., 0], b[..., 1], b[..., 2], b[..., 3]
    return np.stack([a0*b0 - a1*b1 - a2*b2 - a3*b3,
                     a0*b1 + a1*b0 + a2*b3 - a3*b2,
                     a0*b2 - a1*b3 + a2*b0 + a3*b1,
                     a0*b3 + a1*b2 - a2*b1 + a3*b0], axis=-1)

def qconj(a):
    return a * np.array([1., -1., -1., -1.])

class Lat:
    def __init__(self, D, L=2):
        self.D, self.L = D, L
        self.sites = [tuple(s) for s in np.ndindex(*([L]*D))]
        self.sid = {s: i for i, s in enumerate(self.sites)}
        self.nl = len(self.sites)*D
    def shift(self, s, mu, k=1):
        s = list(s); s[mu] = (s[mu]+k) % self.L; return tuple(s)
    def lid(self, s, mu):
        return self.sid[s]*self.D + mu
    def plaqs(self):
        out = []
        for s in self.sites:
            for mu in range(self.D):
                for nu in range(mu+1, self.D):
                    out.append((self.lid(s, mu), self.lid(self.shift(s, mu), nu), self.lid(self.shift(s, nu), mu), self.lid(s, nu)))
        return out
    def staples(self):
        # for each link, list of (l1,c1,l2,c2,l3,c3): staple = U[l1]^c1 U[l2]^c2 U[l3]^c3 so that Re tr(U_link * staple) = Re tr U_p
        st = []
        for s in self.sites:
            for mu in range(self.D):
                lst = []
                for nu in range(self.D):
                    if nu == mu: continue
                    lst.append((self.lid(self.shift(s, mu), nu), 0, self.lid(self.shift(s, nu), mu), 1, self.lid(s, nu), 1))
                    sm = self.shift(s, nu, -1)
                    lst.append((self.lid(self.shift(sm, mu), nu), 1, self.lid(sm, mu), 1, self.lid(sm, nu), 0))
                st.append(lst)
        return st

def run(D, beta, R, nsweep, ntherm, seed):
    rng = np.random.default_rng(seed)
    lat = Lat(D)
    P = lat.plaqs(); ST = lat.staples(); nl = lat.nl
    U = np.zeros((nl, R, 4)); U[..., 0] = 1.0   # cold start
    def get(l, c):
        return qconj(U[l]) if c else U[l]
    def sample_x0(a):
        # density prop. to sqrt(1-x^2) exp(a x) on [-1,1]
        n = a.shape[0]; out = np.empty(n); todo = np.arange(n)
        while todo.size:
            aa = a[todo]; u = rng.random(todo.size)
            # inverse CDF of exp(a x) on [-1,1]
            x = 1.0 + np.log(u + (1-u)*np.exp(-2*aa))/aa
            acc = rng.random(todo.size) < np.sqrt(np.clip(1-x*x, 0, None))
            out[todo[acc]] = x[acc]; todo = todo[~acc]
        return out
    def update():
        for l in range(nl):
            S = np.zeros((R, 4))
            for (l1, c1, l2, c2, l3, c3) in ST[l]:
                S += qmul(qmul(get(l1, c1), get(l2, c2)), get(l3, c3))
            k = np.sqrt((S*S).sum(-1)); V = S/k[:, None]
            x0 = sample_x0(beta*k)
            # random direction for vector part
            v = rng.normal(size=(R, 3)); v /= np.linalg.norm(v, axis=1)[:, None]
            X = np.concatenate([x0[:, None], np.sqrt(1-x0*x0)[:, None]*v], axis=1)
            U[l] = qmul(X, qconj(V))
    def meas():
        tot = np.zeros(R)
        for (a, b, c, d) in P:
            up = qmul(qmul(U[a], U[b]), qmul(qconj(U[c]), qconj(U[d])))
            tot += up[:, 0]
        return tot/len(P)
    for _ in range(ntherm): update()
    vals = np.empty((nsweep, R))
    for i in range(nsweep):
        update(); vals[i] = meas()
    # error via blocking over sweeps and replicas: replicas are independent; use per-replica means
    rep = vals.mean(0)
    return float(rep.mean()), float(rep.std(ddof=1)/np.sqrt(R)), len(P)

if __name__ == "__main__":
    D = int(sys.argv[1]); beta = float(sys.argv[2]); R = int(sys.argv[3]); ns = int(sys.argv[4]); nt = int(sys.argv[5]); seed = int(sys.argv[6])
    t = time.time()
    m, e, npl = run(D, beta, R, ns, nt, seed)
    print(json.dumps(dict(D=D, beta=beta, R=R, nsweep=ns, ntherm=nt, seed=seed, P=m, err=e, nplaq=npl, sec=time.time()-t)))
