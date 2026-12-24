# Board N1: what a "cutoff-uniform P^-2 loss at fixed period" can and cannot rest on (Lane B, Dec 23)

How it touches beta ~ 1: the identities hold at every beta. The obstruction is coupling-free, so it holds at the wall.

## 1. Exact form of the late watchpoint loss (V)
On the ring, #209/#210's filtered reading is F(t) = sum_{i,j} w_ij 2(cosh(b(E_i - E_j)) - 1) e^{-(n-t)E_i - tE_j}, with
w_ij >= 0. Pair the (i,j) and (j,i) terms. With s = n/2 - t (distance to the midpoint),
   F = int cosh(s eps) dnu(eps),  nu >= 0 on eps = E_i - E_j,  nu carrying the factor 2(cosh(b eps) - 1) e^{-(n/2)(E_i + E_j)}.
The last pre-midpoint step is the worst one (log-convexity), and
   loss_last = 1 - F(n/2)/F(n/2 - b) = 1 - int dnu / int cosh(b eps) dnu  >=  (b^2/2) int eps^2 dnu / int cosh(b eps) dnu.
So N1 ("loss >= c (b/P)^2") is equivalent, up to constants, to
   (NS)  int eps^2 dnu >= (c/P)^2 int cosh(b eps) dnu   (cutoff-uniform):
the source-coupled, thermally relevant pair splittings are not concentrated below 1/P.

## 2. Reflection positivity, log-convexity and finitely many readings cannot give N1 (V, exact example)
Take a 3-level positive transfer T = diag(1, e^{-aE}, e^{-a(E + eps)}) and a Hermitian source coupling only levels 2
and 3. All RP and positivity inputs hold, F is log-convex and symmetric, and every Hankel/five-width inequality holds
(they hold for every positive nu). But nu = (mass) delta_{+-eps}, so loss_last = 1 - 1/cosh(b eps) -> 0 as eps -> 0 at
fixed P. So any proof of N1 must use a SPECTRAL input of the form (NS). The only place P can enter is the finite spatial
torus (the #210 torus is isotropic, spatial side = P), i.e. finite-volume level spacing.

## 3. Free field saturates P^-2 (V, exact sum)
Massless free scalar, spatial torus side P, ring period P, zero-momentum phi^2 source (connected, Wick), b = 1:
P^2 * loss_last = 42.7, 71.5, 85.7, 90.2 at P = 8, 16, 32, 64. It converges to about (2 * 2pi)^2/2 ~ 79-90, set by the
lowest two-particle splitting 2 w_min = 4pi/P. This matches the board's GUESS (N1 = finite-size level spacing) and N1x.

## 4. What N1 means for SU(2)
- In a gapped theory nu is dominated by (vacuum, lowest e=0 state) with eps = Delta_0 >> 1/P. Then the loss is O(1), and
  N1 is never the bottleneck. N1 is the worst case for a gapless, Maxwell-like spectrum.
- A cutoff-uniform proof of N1 for Wilson must exclude sub-1/P near-degeneracies of source-coupled thermal pairs
  uniformly as a -> 0 at fixed physical P. That is a finite-volume continuum spectral statement. It is weaker than the gap
  but not given by RP. Possible sources of such near-degeneracy are tunnelling-split pairs. Center flux sectors are
  excluded, because a center-neutral source does not couple different e (FLUX-SECTOR-WEIGHTS F1).
- Verdict: N1 as a handoff claim stays C. The proof can't be RP-only (section 2), so the handoff's reflection-cycle
  argument must contain a hidden spectral or locality input. Next falsifiable assignment: find the input in the
  user's artifact when it surfaces. Otherwise test (NS) on the actual Wilson ring at fixed physical P on a cutoff ladder
  (beta 2.3, 2.5, 2.7 at P_phys fixed), using Lane D's MC: measure int eps^2 dnu / int dnu via F(n/2)/F(n/2 - b) and F(n/2 - 2b).
