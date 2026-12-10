# Matched block energy on the exact SU(2) ladder

10 December 2026. Follows [Wilson-Electric-Sum-Rule-Ladder-2026-12-10.md](Wilson-Electric-Sum-Rule-Ladder-2026-12-10.md) and the open pull request #1 (branch `research/block-response-obstruction`, note `Yang-Mills-Block-Response.md`). Conventions as there: $H=D-\tau V$, window quotient $\mathcal R_E(A)$ of the vacuum-centered insertion.

## Where the coupling-normalized kinetic target stands (dead route)

The earlier note asked for a bound on $g^2A_B$, the coupling-normalized block kinetic insertion $A_B=\sum_{e\in B}(D_e-b_e)$. That route is dead, for a reason independent of normalization. The gap lemma of [Wilson-Centered-Response-Gap-Link-2026-12-10.md](Wilson-Centered-Response-Gap-Link-2026-12-10.md) uses only the ratio of quotient to visibility, and a scalar factor such as $g^2$ cancels in that ratio. PR #1 proves, in the disjoint-faces model and at first order on the homogeneous rotor, that a coherent transition between excitation-number sectors makes $\mathcal R_E(A_B/M)$ decay only like $M^{-1/2}$ for $M$ faces, so $\mathcal R_E(A_B)$ grows like $\sqrt M$ while a single-face visibility stays of order one. I reran its two check scripts; both pass with the stated values (log slope −1.5, coefficients $1/(48b^3)$ per trial state, shared-link amplitude 0.0880605397).

This also qualifies my ladder table. There, block kinetic quotients stopped growing at about two rungs, but a ladder of four faces holds at most two disjoint faces, so it cannot show the $\sqrt M$ channel. The saturation is a small-size fact, not a scaling statement.

## The matched insertion (checked numerically)

PR #1's candidate that cancels the coherent channel is the matched block energy $H_B=D_B-\tau V_B$, with $D_B$ the kinetic sum over the block's links and $V_B$ the faces lying wholly inside. Its proved cut estimate is $|\langle f,(H_B-\langle H_B\rangle)f\rangle|\le\langle f,Gf\rangle+2w\|f\|^2$ with $w=|\tau|$ times the number of crossing faces, hence

$$\mathcal R_E(H_B-\langle H_B\rangle)\le 1+2w/\Delta .$$

On the exact ladder (blocks of consecutive faces, so the two neighbouring faces cross), the actual quotient stays within about 3% of 1 while the cut bound grows with $\tau$:

| N, cutoff, window | τ | blocks (faces) | R(D_B) | R(τV_B) | R(H_B) | 1+2w/Δ |
|---|---|---|---|---|---|---|
| 4, M=4, E=13 | 1 | 1, 2, 3 | 0.98, 1.03, 1.08 | 0.06, 0.07, 0.11 | 0.999, 1.000, 1.003 | 1.66, 1.66, 1.33 |
| 4, M=4, E=13 | 4 | 1, 2, 3 | 0.76, 0.92, 1.03 | 0.23, 0.32, 0.37 | 0.994, 1.000, 1.009 | 3.44, 3.44, 2.22 |
| 4, M=4, E=13 | 8 | 1, 2, 3 | 0.49, 0.68, 0.89 | 0.51, 0.55, 0.56 | 0.989, 0.995, 1.000 | 4.99, 4.99, 3.00 |
| 3, M=5, E=20 | 4 | 1, 2 | 1.04, 1.17 | 0.36, 0.55 | 1.011, 1.026 | 3.44, 2.22 |
| 3, M=5, E=20 | 8 | 1, 2 | 0.91, 1.06 | 0.71, 0.89 | 1.016, 1.033 | 5.06, 3.03 |
| 3, M=5, E=13 | 16 | 1, 2 | 0.41, 0.79 | 0.56, 0.57 | 0.872, 0.956 | 9.53, 5.26 |

At τ=8 the cutoffs M=4 and M=5 agree to $10^{-3}$. At τ=16 they differ by about 1%. Separately, the kinetic and magnetic pieces move by tens of percent with τ and block size. Their matched combination does not. The quotient is always near 1 because the window holds an excitation localized in the block, for which $H_B-\langle H_B\rangle$ acts like $G$.

So on this model $|\mathcal R_E(H_B)-1|\le0.033$ in every case where the window has more than five levels, while the cut bound's excess $2w/\Delta$ is 0.33 to 4. The signed crossing-face effect, which PR #1 names as the missing estimate, is smaller than the unsigned bound by a factor of more than 40 at every point in the table.

## What this does and does not give

If $\mathcal R_E(H_B-\langle H_B\rangle)\le C$ held uniformly in block size, coupling and volume, then dividing by $|B|$ would give the inverse-volume dilution $O(1/|B|)$ that the kinetic insertion cannot have. Combined with uniform visibility, the gap lemma would then give a gap. The ladder supports such a bound only in a quasi-one-dimensional model at strong-to-intermediate coupling. That is far from four dimensions and from the scaling regime. No proof of the signed boundary estimate is given here. The diagonal Hellmann–Feynman form ($d\Delta_n/d\lambda$ for $H+\lambda H_B$) reproduces only the cut bound $1+2w/\Delta$.

Run `python3 check_matched_block_ladder_20261210.py` (NumPy and SciPy, about three minutes). It checks the E=13 rows at τ=1, 4, 8 and the cutoff agreement at τ=8. The E=20 and τ=16 rows come from scratch runs of the same code. It imports the ladder solver from `check_electric_sum_rule_ladder_20261210.py`.

## Strong coupling adds nothing new

At small $\tau$ the cut bound is already uniform once a gap is known. A fixed block has a fixed number $c_B$ of crossing faces, independent of the volume, so $\mathcal R_E(H_B)\le1+2|\tau|c_B/\Delta(\tau)$. If $\Delta(\tau)\ge\Delta_0>0$ uniformly in volume for $|\tau|<\tau_0$, the matched quotient is uniformly bounded there.

A volume-uniform gap at strong coupling is the expected output of a strong-coupling cluster expansion (Osterwalder–Seiler 1978 for the Euclidean Wilson action at large $g$). The Hamiltonian version would go through local perturbation theory around the gapped $\tau=0$ point (gap 6 here), in the style of Yarotsky's small-perturbation gap theorems. I have not checked that those theorems cover the gauge constraint and the unbounded rotor fibres, so this paragraph is a remark, not a lemma.

Either way the logic runs from the gap to the matched bound, not the other way. Together with the gapless no-go (Wilson-Matched-Energy-Gapless-NoGo-2026-12-10.md), this closes the matched block energy route: it is equivalent in strength to the gap at every coupling studied.
