# M200: explicit mass from a Kotecky-Preiss solution with decay inflation, cube-tree sector at beta = 1 (rigorous animal bound e*60),
# plus the budget delta(x) left for the non-tree polymers: S_tree(x) + delta <= a with x = a + mu.
import numpy as np
from scipy.special import iv
u=iv(2,1.0)/iv(1,1.0); w=4*u**6; B=np.e*60
def S_tree(x):
    r=B*w*np.exp(12*x); return 12*w*np.exp(12*x)/(1-r) if r<1 else np.inf
best=None
print(" mu      a      S_tree(a+mu)   budget left for non-tree polymers at weight e^{(a+mu) links}")
for mu in [0.0,0.01,0.02,0.03,0.04,0.05]:
    cand=[(a, a-S_tree(a+mu)) for a in np.linspace(0.005,0.2,400)]
    a,room=max(cand,key=lambda t:t[1])
    print(f"{mu:.2f}  {a:.3f}   {S_tree(a+mu):.4f}        {room:.4f}")
