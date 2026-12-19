import numpy as np, math, functools, sys
rng = np.random.default_rng(int(sys.argv[1]))
def haar(n):
    q = rng.normal(size=(n, 4)); q /= np.linalg.norm(q, axis=1, keepdims=True)
    a = q[:, 0] + 1j * q[:, 3]; b = q[:, 2] + 1j * q[:, 1]
    M = np.empty((n, 2, 2), complex); M[:, 0, 0] = a; M[:, 0, 1] = -np.conj(b); M[:, 1, 0] = b; M[:, 1, 1] = np.conj(a)
    return M
inv = lambda M: np.conj(np.swapaxes(M, 1, 2)); mm = lambda *Ms: functools.reduce(lambda X, Y: X @ Y, Ms)
acc=[]
for rep in range(10):
    n=400000
    a_ = [haar(n) for _ in range(4)]; b_ = [haar(n) for _ in range(4)]; v_ = [haar(n) for _ in range(4)]
    faces = [mm(*a_)] + [mm(inv(a_[i]), v_[i], b_[i], inv(v_[(i + 1) % 4])) for i in range(4)] + [mm(*b_)]
    t=[np.trace(F,axis1=1,axis2=2).real for F in faces]
    acc.append(np.prod([x*x-1 for x in t],axis=0))
p=np.concatenate(acc); print(p.mean(), p.std()/math.sqrt(len(p)), 1/81)
