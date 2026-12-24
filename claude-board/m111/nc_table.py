"""M111: size of the side-2L seed torus in units of the last RG-controlled scale l_B, and the per-block accuracy a sup-norm transfer needs.
Two-loop asymptotic scaling anchored at a*sqrt(sigma) = 0.185 at beta = 2.5 (C, heuristic; M57 §3): a(beta)sqrt(sigma) =
0.185 exp(-(3 pi^2/11)(beta - 2.5)) (beta/2.5)^(51/121). n_c = L/l_B with L sqrt(sigma) = 2.1 (M103/D31). Loss in z: 32 eps n_c^4 (Dot §4).
Run: python3 nc_table.py"""
import math
K=3*math.pi**2/11
def log10_nc(beta): return (math.log(2.1/0.185)+K*(beta-2.5)-(51/121)*math.log(beta/2.5))/math.log(10)
print(" beta_B   log10 n_c   log10 (2n_c)^4   log10 eps_needed (32 eps n_c^4 <= 0.022)")
for b in (2.5,3,4,6,10,20,40,1e3,1e40):
    l=log10_nc(b); print(f"{b:8.3g}   {l:9.3g}   {4*l+math.log10(16):12.4g}   {math.log10(0.022/32)-4*l:12.4g}")
