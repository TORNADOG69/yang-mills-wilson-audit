# Toy: window share is not an upper bound for the innovation share |(P_J-P_D)h|^2/|h|^2.
# X = cut value inside box, Y = cut value on box boundary D (so h in L^2(C)), corr rho, D = {Y}, J = {X,Y}.
import numpy as np
for rho in (0.3, 0.6, 0.9):
    S = np.array([[1, rho], [rho, 1]]); hv = np.array([1, -rho])     # h = X - rho*Y  (orthogonal to Y)
    hh = hv @ S @ hv
    innov = hh - 0.0                                                  # P_J h = h, P_D h = Cov(h,Y)/Var Y * Y = 0
    win = (hv @ S[:, 0])**2 / S[0, 0]                                 # projection onto span{X}
    print(f"rho={rho}: innovation share {innov/hh:.3f}  window share {win/hh:.3f}")
