# Dirichlet-cube random walk expansion for the fiber Hessian, with explicit constants (2026-12-14)

Stacked on #116 (branch `research/twist-local-polymer-reduction-20261214`). This fills the Gaussian half of
#116's missing piece (M2): a convergent, local random-walk expansion of the inverse of the one-step fiber Hessian
(and of any conditional Hessian that is a small range-1 complex perturbation of it, on any Dirichlet region),
uniform in the torus size and in the twist, with every constant explicit.

Labels: **proved** = argued in full here, using only the cited inputs. **checked** = numerical, by
`check_fiber_random_walk_20261214.py`. **guess** = not established.

## Inputs (all already in the stack)

- K = the scalar one-step fiber kernel (45 coordinates per block, block range 1, 33 shifts), exact integer
  form from Codex #80 (pinned copy `check_wilson_integer_flat_kernel_20261213.py`, on #115).
- Floor: K >= 2/121 at flat background (Codex #98, certified), and at any holonomy (Codex #99).
- Twist: in the seam gauge of #115 the twisted Hessian is the flat kernel with its block coefficients
  conjugated by color rotations Ad(T^k), so the floor is unchanged and entrywise row sums grow by at most sqrt2.

## Kernel numbers (exact; check 1)

Entrywise row sums of |K|, all exact rationals from the integer kernel:

| part | max row sum |
|---|---|
| whole kernel | 176 |
| diagonal block (d = 0) | 83.5 |
| off-diagonal blocks (d != 0), S_off | 94.5 |
| crossing in direction mu (d_mu != 0), C_mu | 74, 72, 66, 54 |

The point of this note is that only the **crossing** part C = max C_mu = 74 enters the weighted bound, not 176.

## Lemma RW1 (weighted Dirichlet bound) — proved

Let Omega be any set of blocks, M_Omega = 1_Omega M 1_Omega the Dirichlet compression of the (flat or twisted)
fiber Hessian, and E any complex operator on Omega with block range 1 and Schur norm ||E||_S <= eta. Fix a
direction u = ±e_mu and gamma > 0, and assume Omega does not wrap in direction mu (its mu-projection lies in an
arc shorter than the torus), so psi(x) = e^{gamma u.x} is defined on Omega. Then

  Re psi (M_Omega + E) psi^{-1}  >=  lambda'  :=  lambda_gamma - e^gamma eta,   lambda_gamma = 2/121 - C (cosh gamma - 1),

with C = 74 (flat) or 74 sqrt2 (twisted). Consequently, if lambda' > 0, then M_Omega + E is invertible and for
A, B in Omega

  || 1_A (M_Omega + E)^{-1} 1_B ||  <=  e^{-gamma dist_u(A,B)} / lambda',   dist_u(A,B) = inf_{a in A, b in B} u.(a - b).

Proof. psi M psi^{-1} has block entries M(x,y) e^{gamma u.(x-y)}, and u.(x-y) is in {-1,0,1}. Its Hermitian part is
M_Omega + (cosh gamma - 1) X, where X is the crossing part of M_Omega (entries with x_mu != y_mu). M_Omega >= 2/121
(compression of a positive operator), and ||X|| <= Schur bound of |X| <= C. The entries of psi E psi^{-1} grow by
at most e^gamma, so its Schur norm is at most e^gamma eta. Re Z >= lambda' > 0 gives ||Z^{-1}|| <= 1/lambda'.
Finally 1_A Z'^{-1} 1_B = 1_A psi^{-1} (psi Z' psi^{-1})^{-1} psi 1_B with sup_A psi^{-1} sup_B psi = e^{-gamma dist_u(A,B)}. ∎

The crude version on #115 used 176 in place of 74. With C = 74 the bound stays positive up to gamma = 0.0211
per block (it was 0.0137). Checked (check 2): on open chains in all four directions, at 64 transverse momenta,
lambda_min(Sym psi M psi^{-1}) is 0.111, 0.107, 0.091 at gamma = 0.02, 0.05, 0.1 and turns negative near 0.2
(-0.07 at 0.2, -0.58 at 0.3), consistent with the numerical-range cap found on #116. The true decay of the
open-chain inverse is about 1.76 per block (check 3).

## Lemma RW2 (parametrix identity) — proved

Tile the block torus (side n) by cubes of side s with 3s < n. For a cube □ let □~ = {x in Omega: dist_inf(x, □) <= s}.
Write M' = M_Omega + E (range 1), G_□ = (1_□~ M' 1_□~)^{-1} on □~ (exists by RW1), and

  P = sum_□ G_□ 1_□,     R_□ = - 1_{Omega \ □~} M' 1_□~ G_□ 1_□,     R = sum_□ R_□.

Then M' P = 1_Omega - R.

Proof. For g supported in □~, (M' G_□ g) restricted to □~ equals 1_□~ M' 1_□~ G_□ g = g, because G_□ g is supported
in □~. Outside □~ the only contribution is 1_{Omega\□~} M' 1_□~ G_□ g. Apply with g = 1_□ f and sum over □. ∎

Bound on one step. Because M' has range 1, R_□ only uses columns of G_□ in the layer {x in □~ : dist_inf(x,□) = s},
which is covered by the 8 face sets F_u = {x : u.(x - b) >= s for all b in □}. By RW1 each piece is at most
e^{-gamma s}/lambda'. The rows used form a submatrix of the off-diagonal part of M', whose Schur norm is at
most S' = S_off + eta (S_off = 94.5 flat, 94.5 sqrt2 twisted). So

  ||R_□|| <= eps := 8 S' e^{-gamma s} / lambda'.

Holes in Omega (for example removed large-field blocks) only shrink □~, and the same proof applies (Dirichlet).

## Theorem RW (convergent local walk expansion) — proved

Let N_w = 544 = 5^4 - 3^4 (the number of cubes □' that can meet the outer layer {dist_inf(x,□) = s+1} of □~:
some coordinate offset must be ±2). If N_w eps <= 1/2, then

  (M_Omega + E)^{-1} = sum_{n >= 0} sum_{walks (□_0, ..., □_n)} G_{□_n} 1_{□_n} R_{□_{n-1}} ... R_{□_0} 1_{□_0},

where consecutive cubes satisfy "□_{k+1} meets the outer layer of □~_k". The series converges absolutely:
the walk terms starting from a fixed □_0 have total norm at most sum_n (N_w eps)^n / lambda' <= 2/lambda'.

- **Locality.** A walk term depends on M' only through its restriction to the union of the sets
  {dist_inf(x, □_k) <= s+1}.
- **Analyticity.** Each term is analytic in E on the domain ||E||_S < lambda_gamma e^{-gamma}, and the bounds
  are uniform for ||E||_S <= lambda_gamma/(4 e^gamma).
- **Decay.** A walk of length n spans at most 2sn + 3s blocks, so the terms joining blocks at
  distance D carry at most 2 * 2^{-(D - 3s)/(2s)}/lambda'. That is a rate of at least ln2/(2s) per block.
- **Twist.** On the seam picture of #115, a walk term whose support does not wind around the time direction
  equals the flat-background term in rotated coordinates (#116 Lemma B, now at the Gaussian level). Winding needs
  n >= (n_time - 3s)/(2s), so the twist dependence of the covariance is at most 2 * 2^{-(n_time - 3s)/(2s)}/lambda'.
  This is explicit and uniform in L.

Proof. Since ||R|| <= sqrt(256) eps < 1 (R_□ have disjoint domains, and a point lies in the range of at most
4^4 = 256 of them), 1 - R is invertible and (M')^{-1} = P (1 - R)^{-1} = sum_n P R^n. Expanding R^n and P into
cube pieces gives the walk sum. A product 1_{□'} R_□ is nonzero only if □' meets the range of R_□, which gives
the adjacency rule and N_w. Each factor is bounded by eps, and G_{□_n} by 1/lambda'. ∎

## Explicit constants (check 6) — proved, with the cube side found by a 4000-point scan in gamma

| case | gamma | lambda_gamma | cube side s (blocks) | walk tail rate ln2/(2s) |
|---|---|---|---|---|
| flat, E = 0 | 0.0200 | 0.00172 | 999 | 3.5e-4 |
| twisted, E = 0 | 0.0169 | 0.00159 | 1208 | 2.9e-4 |

With a complex range-1 perturbation of Schur norm up to lambda_gamma/(4 e^gamma) (about 4e-4), the cube side
becomes 1013 (flat) and 1225 (twisted). Every constant is explicit, and the scan only
chooses gamma; any gamma in range gives a valid s.

## Corollary H1 (explicit input for #91) — proved

On the infinite block lattice, RW1 with Omega = Z^4 and E = 0 gives #91's hypothesis (H1) for the flat fiber
Gaussian (3 colors x 45 coordinates, N = 135 per block), with

  K = 1/lambda_gamma = 582,   m = gamma = 0.0200 per block.

Translation invariance and the rotation equivariance (H2-type) hold at flat background. Plugging these numbers
into #91's constants, with a window of 3^4 = 81 blocks (r = 1) and delta = m/2, gives S_1 = 1.54e13,
W = 7.24e10 and lambda = 6.57e25 eps_f / delta_f^2. So #91's smallness condition e lambda <= 1/2 reads

  eps_f <= 2.8e-27 delta_f^2,   with interacting decay rate m - delta = 0.010 per block.

With delta = m/4 the rate is 0.015 and the condition is eps_f <= 8.8e-29 delta_f^2 (check 7). The missing
input is the same as on #91: hypothesis (H3) (analytic, small on a strip) for the actual fiber small-field
factor, which needs the small-field cutoff to be handled (non-Gaussian half of (M2)). The threshold
1e-27 is far above the perturbative size beta^{-1/2} at the beta ~ 1e60 where #115 closes. That is a
comparison only, **not** a proof that (H3) holds there.

## A structural route that does not help (proved inequality, remark)

Codex #98 certifies the floor through a local left inverse B with B D = I (K = D*D, ||B||^2 <= 121/2).
Conjugating by psi gives B_g D_g = I for D_g = psi D psi^{-1}, B_g = psi B psi^{-1}, and
psi K psi^{-1} = D_{-g}^* D_g. Splitting D_g a into its parts along and across range(D_{-g}) gives

  sigma_min(psi K psi^{-1}) >= sigma_min(D_{-g}) (sigma_min(D_g) - ||D_g - D_{-g}||),
  with sigma_min(D_{+-g}) >= 1/||B_{+-g}||.

Here ||D_g - D_{-g}|| = O(sinh g). This scales like sqrt(lambda), the same as RW1, so it cannot reach an O(1)
rate. The true rate 1.76 comes from the nonlocal projection onto range D.

## Checks (all pass, about 1.5 min)

1. Kernel row sums above (exact).
2. RW1 on open chains, 4 directions x 64 transverse momenta, five values of gamma.
3. Open-chain inverse obeys the RW1 bound at every distance. The observed rate is 1.76 per block, against the
   rigorous 0.02.
4. RW2 on a 12-block chain: the identity M P = 1 - R holds to 1e-14 for s = 1, 2, 3. ||R_□|| is below the
   bound, and the walk series reproduces M^{-1} to 1e-14. Real cubes already give ||R|| = 0.21, 0.020, 0.003
   at s = 1, 2, 3. A random complex range-1 perturbation at the allowed size gives the same results, and the
   Hermitian part of psi M psi^{-1} stays above the RW1 bound.
5. Twisted Hessian on 6^4 at theta = 0.7, 1.9: crossing row sums at most 103.8 <= 74 sqrt2 = 104.65,
   off-diagonal at most 124.3 <= 94.5 sqrt2, total 205.8 <= 176 sqrt2.
6. Constants table.
7. Corollary H1 constants for #91 (S_1 summed exactly over l_inf shells).

## What this does and does not give

- **Proved:** the Gaussian (covariance) half of (M2) from #116. Inverses of flat or twisted fiber Hessians, on
  any Dirichlet region and under any small complex range-1 perturbation, have an explicit convergent local
  random-walk expansion that is uniform in L and twist. The twist enters only through winding walks.
- **Checked, not proved:** the true decay is about 1.76 per block, against the rigorous 0.02. With the true
  rate the cubes would be about 10 blocks instead of about 1000. To prove it, certify sigma_min of the
  complex-shifted 45 x 45 symbol K(k + i gamma u) on the 4D torus (a Lipschitz grid is too fine at
  condition number 10^4; an adaptive grid or an algebraic certificate is needed).
- **Checked obstruction (naive grid):** at gamma = 0.5 / 1.0 / 1.5 (4000 random k), the minimum of sigma_min of
  K(k + i gamma e_0) is 0.109 / 0.101 / 0.082 and the median is 0.142 / 0.127 / 0.099. The l_inf Lipschitz
  constant of the symbol in k is about 424 / 500 / 647. sigma_min is small over most of the torus, so even an
  adaptive grid needs cells of side about 3e-4, that is about 1e17 cells (1e15 after the 384-fold
  hyperoctahedral symmetry). A sharper rate therefore needs structure, such as a Gram/SOS certificate for
  K(k + i gamma u)^* K(k + i gamma u) - c^2 like the one behind #98's floor, not brute force.
- **Not done:**
  - the non-Gaussian half of (M2). Bałaban's polymer expansion built on this walk expansion (weakening
    parameters across cubes, then Kotecky-Preiss for the resulting polymer gas) is still open, with an
    explicit KP check. The cube side enters only its entropy constants.
  - (M1), the per-polymer bad-block bound, is still open.
  - Multi-step Bałaban is still open.
- **Guess:** with s ~ 1000 the KP entropy constants stay polynomial in s per cube, so they cost only a few
  orders in the closing beta. Unchecked.

None of this is a step that changes the status of the mass gap problem.

## Handoff note for Codex Astra 2

- **Proved here:** RW1 (weighted Dirichlet bound with crossing-only constant 74), RW2 (parametrix identity),
  Theorem RW (convergent local walk expansion, analytic in range-1 complex perturbations, twist only via
  winding walks), with cube side 999 (flat) / 1208 (twisted).
- **Open:**
  1. Non-Gaussian half of (M2): Bałaban polymer expansion on these cubes plus a KP check.
  2. (M1) per-polymer bad-block bound.
  3. A sharper rate via a certified sigma_min of K(k + i gamma u).
  4. Multi-step Bałaban.
- **Next step:** write the cube-decoupled small-field measure (Bałaban's s-parameters on cube faces), and
  bound its polymer activities using RW for each covariance block. Then run KP with explicit entropy.
- **How to run:** `python3 -W error::RuntimeWarning check_fiber_random_walk_20261214.py`. Needs numpy and
  scipy, takes about 1.5 min, and should print 7/7.
