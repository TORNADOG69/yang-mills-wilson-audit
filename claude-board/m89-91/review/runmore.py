import multicell as mc, numpy as np
mc.rng = np.random.default_rng(7)
mc.u1(3, 2, restarts=40)
b = mc.su2(3, 2, restarts=5, maxiter=5000)
