
# Actual dyonic seam posterior bias-square criterion for the discrete-theta physical seed
2026-12-24. Exact same-row Wilson identities. No actual physical seam-randomization estimate, no continuum gap. Alternative to estimating full signed magnitude entropy: only ordinary untwisted-neutral cut affinity plus seven specific electric seam posterior losses in magnetic backgrounds. All distributions below are positive ordinary/neutral Wilson bridge laws; the auxiliary signed theta path measure is NOT treated as positive.

Fix one time direction i and one actual numeric coupling/transverse synthetic shape. For each magnetic b∈F₂³ define T_b as in discrete-theta seed; G_b=Tr(P_0 T_b^{2k}), short period 2k a. For t∈F₂³ temporal center flips g_t write K_t(x,z)=T_b^k(g_t x,z), strictly positive. M(x,z)=Σ_t K_t(x,z)/8=(P_0 T_b^k)(x,z), so H_b=Tr(P_{e}T_b^{2k}) for e=b^dual, and
  ν_b(dx dz)=M(x,z)^2 dx dz/G_b,
  p_b(t|x,z)=K_t(x,z)/(8M(x,z)),
  m_b(x,z)=Σ_t (-1)^{e·t} p_b(t|x,z).
The charge-projected half kernel is M m_b. Consequently
  H_b/G_b=||P_e T_b^k||_HS²/||P_0 T_b^k||_HS² = E_{ν_b} m_b².
No approximate transfer, no high-temperature expansion, no vacuum assumption. This is an actual conditional seam-bias square, equivalently correlation of two iid conditional seam parities in a doubly glued slab. ν_b is neutral and separately invariant under endpoint center flips; p_b(t|g_s x,z)=p_b(t+s|x,z), so each seam label's unconditional probability is exactly 1/8 and each selected nonzero charge parity has zero unconditional mean. The posterior squared bias is not its ordinary mean; center symmetry alone never bounds it.

Define x=Σ_{b≠0} H_b/G_0. Since G_b≤Z_b≤Z_0≤8G_0 (ordinary traces and center averaging, all twists path positive),
  x≤8 Σ_{b≠0} E_{ν_b} m_b².
For dθ=2log Zθ(2k)−log Zθ(4k) and ordinary neutral d_G (same row) we have exact
 dθ=d_G+2log(1+x_{2k})−log(1+x_{4k})≤d_G+2x_{2k}.
Consequently a finite short directional seed follows from
  d_G+16 Σ_{b≠0} E_{ν_b} m_b² ≤ .022.
The prior neutral cut mutual information I_G yields d_G≤2I_G, or the actual neutral cut Hellinger affinity A_G yields d_G≤−4log A_G. E.g. sufficient I_G≤.005 and Σ_{b≠0} E m_b²≤.00075 gives .022. Need this in every coordinate of the same physical seed shape; proof then uses single theta scalar across all axes, avoiding magnetic-neutral dominance and projected geometric mismatch. Unlike an estimate of total auxiliary magnitude entropy, the direct test does not require entropy control within potentially tiny charged sectors or separately resolving theta sign cycles. Short-period tests alone suffice. All actual estimates still open.

## Exact posterior information and paired Hellinger criterion
For e≠0 the bias m is posterior mean of the uniform binary parity χ_e. Thus mutual information I(χ_e(t);X,Z)=Eν D(Bern((1+m)/2)||Bern(1/2))≥ Eν m²/2 by the binary convexity inequality (second derivative 1/(1−m²)≥1, both value and derivative zero at 0). Conditioning only on projective endpoints drops this raw center character: ν_b is independently center-invariant and projecting to full center-orbit quotient averages m to zero. One cannot replace raw endpoint information by projective-only information; the squared bias can survive in hidden center lift.

Choose any r with χ_e(r)=−1. For each endpoint pair, partition seam labels into four pairs {t,t+r}. If p_t=a, p_{t+r}=b, the contribution to m has absolute value at most |a−b|. By Jensen with pair weights a+b (sum1),
  m²≤Σ_pairs (a−b)²/(a+b)
     ≤2 Σ_pairs (√a−√b)²
     =2[1−Σ_t√(p_t p_{t+r})].
Indeed (a−b)²/(a+b)=(√a−√b)²(√a+√b)²/(a+b)≤2(√a−√b)², and 1−Σ_t√p_t p_{t+r}=Σ_pairs(√a−√b)². Also
  m²≤Σ_pairs (a+b) tanh²[(log K_t−log K_{t+r})/2].
Define P_b on (x,z,t) with density ν_b p_b(t|x,z) and let P_b^{(r)} shift t by r. Their endpoint marginal is identical ν_b; hence
 Eν m²≤2[1−Aff(P_b,P_b^{(r)})].
The Hellinger affinity uses only positive actual path kernel terms and is insensitive to normalization. Explicitly it is the integral of M(x,z) Σ_t √[K_t(x,z)K_{t+r}(x,z)] divided by 8 G_b. Pairwise difference bound integrates a bounded loss, not absolute free-energy error. E.g. on good endpoint draws where |log K_t/K_{t+r}|≤δ for every pair, m²≤tanh²(δ/2); on bad endpoint set add at most actual ν_b probability ε. No uniform pointwise toron or source-free-energy assumption and no additional divergent volume factor on rare bad event. This narrower test requires actual seam overlap under the appropriate magnetic neutral doubled bridge. It is not implied by the raw-spin tail, gauge frame averaging, bare holonomy mixing, or the classical rank-four action floor.

## Exact thermal ratio squaring
At a fixed magnetic background and electric sector where G_b>0, H_b(4k)≤H_b(2k)^2 by positive spectrum. Since G_b(4k)=e^{-d_b(2k)} G_b(2k)^2,
  H_b(4k)/G_b(4k)≤ e^{d_b(2k)}[H_b(2k)/G_b(2k)]².
May help time extension if a small short dyonic ratio is already verified with controlled neutral defect; it cannot establish it by itself or extend across spatial sizes.

All derivations are finite-cutoff algebra. Need non-Abelian physical conditional seam overlap after removal of UV fluctuations; no actual fixed physical separation estimate. This is a targeted positive-law route to the exact discrete theta seed, not a theorem on closed Yang–Mills dynamics.

Independent audit PASS of conditional seam-bias, pairing, Hellinger, symmetry and thermal squaring, using actual ν_b. A separate fixed-lattice weak-coupling obstruction is being documented. No physical bound.

