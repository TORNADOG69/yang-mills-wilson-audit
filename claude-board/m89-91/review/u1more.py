import multicell as mc, numpy as np
mc.rng=np.random.default_rng(11)
mc.u1(4,2,restarts=30)
mc.u1(3,2,restarts=150)
