# X63: the abelian V_p = −1 sheet: easy-axis, giving a Z₂ (Ising) fiber sector; and a correction to X62's U(1) control (Lane C, 25 Dec 2026)
Open check from X62's review. Labels V / C / N / GUESS. Same setting and kernel as X62.

## 1. Setting
V abelian along σ₃ (V_ℓ = e^{iθ_ℓσ₃}), with a sheet of coarse plaquettes V_p = −1 (isolated sheet or sheet pair, as in X62). Stabilizer
{e^{iφσ₃}} = U(1) (V, as in X62 §1(b)). On the sheet the fiber flux realizing −1 has an axis n ∈ S² (X62 §1(c)).

## 2. Effective model on the sheet (C, given X62 §2's mapping)
X62's inter-slice argument with transports no longer ≈ 1: adjacent slices are related through the pinned abelian transports, so the
bond energy is J[1 − n(x)·R(x, y)n(y)] with R(x, y) ∈ SO(2) rotations about e₃ (the adjoint of the V-transport). So the sheet carries an
O(3) model coupled to an SO(2) background connection whose curvature is the holonomy of V in the planes along the sheet.
- Flat background (V pure gauge along the sheet): gauge it away; isotropic O(3) as in X62.
- Curved background (some loop on the sheet with R_loop ≠ 1): n = ±e₃ satisfies every bond at zero cost (R fixes e₃), while n ⊥ e₃
  is frustrated on that loop. So the anisotropy is EASY-AXIS (V for the effective model: R fixes exactly ±e₃), with strength ~ J·(curvature
  angle)². The residual degeneracy is n ↦ −n: e^{iπσ₃/4} versus e^{−iπσ₃/4} per fine plaquette, both total −1, distinct
  configurations exchanged by the fiber symmetry that conjugates by e^{iπσ₁/2} when V is also invariant (e.g. V real), C otherwise.
- So the sector is a 2D Ising-type model with coupling ∝ J ∝ β: at large β it is ORDERED (Peierls; C via the mapping), i.e. the fiber
  has long-range order along the sheet and its covariance does not decay at all in infinite volume. That is a worse failure of R3's
  sup over V than X62's O(3) case (which, by Mermin–Wagner, has no order, only a long ξ). Easy-plane does not occur by this mechanism.

## 3. Correction to X62 §3's U(1) control (C)
X62 said U(1) "has no axis, no slow mode". That is wrong: for U(1), holonomy −1 = e^{iπ} is realized by spread flux of total +π or −π
(e.g. ±π/4 per fine plaquette), two distinct degenerate minima exchanged by charge conjugation when V is real. Adjacent slices prefer
the same sign (a sign change costs a domain wall ∝ β), so a U(1) fiber on a −1 sheet also carries a 2D Ising sector, ordered at large β.
So R3's sup over V fails at weak coupling for U(1) as well. The NONABELIAN feature of X62 is only the type of the sector (continuous
O(3), no order, asymptotically free ξ, for center-valued V) versus Z₂ (order) for abelian V and for U(1); it is not the failure itself.
Consequence (C): the R3 → R3′ restriction (exclude a neighbourhood of vortex-sheet coarse fields) is needed for U(1) and SU(2) alike;
nothing in the fiber-clustering condition distinguishes them, consistent with M99's no-go for U(1)-shared schemes.

## 4. Next falsifiable step
Lane D's planted test: plant a coarse V_p = −1 sheet pair with (i) center V, (ii) abelian curved V, and in U(1); measure the fiber
covariance of plaquettes along the sheet. Prediction (C): (i) slow, decaying; (ii) and U(1): a plateau (order) at large β, at β 2.5 GUESS.
