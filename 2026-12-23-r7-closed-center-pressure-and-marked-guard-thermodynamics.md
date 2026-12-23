# Exact closed-center absolute pressure refinement and loss-marked guard thermodynamic comparison

## Scope
Finite actual SU(2) Wilson lattice, gauge-neutral raw character expansion, and the actual nested forecast loss geometry of prior notes where specified. Claude D14 is a finite simulation/free-energy rate, not a local polymer cancellation theorem. The statements below sharpen the exact global bound and show how the same bulk rate transfers to positive near/loss marks through an unchanged thick guard. Neither proves a local sign bound, support summability, or continuum mass gap.

## 1. Closed-support absolute bound is smaller than full magnitude pressure

Put c_p=Re U_p (normalized fundamental trace), β≥0. Wilson weight e^{β c}=cosh(βc)+sinh(βc). Let Z_e=∫∏ cosh(βc_p) dHaar and t_p=tanh(βc_p), μ_e even positive measure. Then
Z_W=Z_e Σ_{O closed mod2} E_{μ_e} ∏_{p∈O} t_p.
This is exact on the full finite lattice: independent center multiplication of any raw link flips signs of its incident plaquettes, preserves μ_e, and annihilates nonclosed O. Let A_un=Z_e Σ_closed |E_{μ_e}∏ t_p| be the UNNORMALIZED absolute support sum (if one calls the normalized sum A, then A_un=Z_e A). By triangle inside each support,
Z_W ≤ A_un ≤ C_abs := ∫ ∏cosh(βc_p) Σ_closed ∏_{p∈O}|t_p| dHaar.
There is an exact center-gauge identity for this sharper positive quantity. With σ_e independent uniform ±1 on raw links,
C_abs = ∫ E_σ exp[β Σ_p |c_p| (∂σ)_p] dHaar,
where (∂σ)_p=∏_{e∈∂p}σ_e. Expand the sign exponential into cosh and σ_p sinh; center expectations retain precisely closed mod2 O. The magnitudes are gauge-center invariant. Thus C_abs is a positive unfrustrated center-gauge model on random magnitudes, and
A_un ≤ C_abs ≤ Z_mag := ∫ e^{βΣ|c_p|}.
D14 used Z_mag as its upper bound; C_abs additionally enforces the closed-support constraint on the absolute sum. No equality A_un=C_abs is claimed; moving absolute inside each integral can lose within-support cancellations.

On a nondegenerate even periodic 4D torus, choose the plaquettes of one fixed orientation μν with base coordinate parity x_μ+x_ν even. They are raw-link-disjoint (diagonal squares may share vertices) and form exactly V/2=N_p/12 of all plaquettes. Distinct chosen plaquettes' center signs are independent fair ± under uniform σ because their raw links disjoint. For fixed U,
E_σ exp[β Σ_p |c_p|((∂σ)_p−1)]
≤ ∏_{p chosen} (1+e^{-2β|c_p|})/2,
by dropping all other nonpositive terms in the exponent and using this center independence. Integrate under positive magnitude law μ_mag ∝ e^{βΣ|c_p|}. Select one private raw link on each chosen plaquette; no chosen plaquette involves another chosen private link. Given all other links, conditional μ_mag density oscillation is at most 6β (each of six incident absolute plaquette traces lies in [0,1]). Conditional Haar isometry of selected link to holonomy yields
Pr_{mag}(|c_p|≥1/2 | other links) ≥ e^{-6β} p_H,
where p_H=(4/π)∫_{1/2}^1√(1−t²) dt>0.
Consequently each chosen factor f_p=(1+e^{-2β|c_p|})/2, in [0,1], has conditional mean at most 1−δ_β with
δ_β = e^{-6β} p_H (1−e^{-β})/2.
Since factors of all other chosen plaquettes are independent of this selected link, iterative conditional integration bounds the product even under interacting μ_mag (no independence assertion for its raw links). Therefore exact
C_abs/Z_mag ≤ (1−δ_β)^{N_p/12},
(1/N_p) log(A_un/Z_W) ≤ (1/N_p) log(Z_mag/Z_W) + (1/12) log(1−δ_β).
The strict positive improvement at β>0 is very conservative at β≈2 and not numerically enough to bridge the crossover. It shows only that D14's magnitude model counts even some center-forbidden absolute supports; it does not localize cancellation between particular realized supports or imply a per-face contraction factor for each polymer.

For context D14 reports numerical thermodynamic-integration f=log(Z_mag/Z_W)/N_p ≈.499,.517,.513 at β=1.9,2.2,2.5 on 6^4 finite lattices with quadrature/MC uncertainty. This estimates an UPPER bound on total absolute-support cancellation pressure log(A_un/Z_W)/N_p. The distinction from a connected support rate is essential. Dividing 0.9992 per-face majorants by e^f is not a valid pointwise or connected-polymer inference, and f does not disprove a more refined cancellation theorem. The structured D14 board itself describes such a polymer reading as a guess.

## 2. Actual positive near/loss marks share the same thick-guard bulk thermodynamic rate

Take the nested near/far source-forecast geometry: strict source arc support inside near cuts, far cuts outside near, unchanged guard(s) between far cuts and cap core. h_N,h_F are conditional forecasts, W_N=E[h_N²|O_F], V=W_N−h_F²≥0. Both functions on far cuts are computed in source arc and unchanged under arbitrary action modifications confined to an exterior guard. They may be extremely small in norm. If V>0 somewhere, loss ℓ=E V/E W_N>0. Fix one guard slab of m temporal transitions, N spatial links per slice, with both endpoint configurations x,y. Interior includes its temporal links and interior spatial slices; omit endpoint-only spatial factors, assigned outside and unchanged. Let `G_λ(x,y)` be the exact conditional partition over the free guard links with exponent
β Σ_{guard plaquettes} [(1−λ)c_p+λ|c_p|], 0≤λ≤1.
No interpolation on source arc or its marks. At λ=0 this is the original Wilson guard, at λ=1 magnitude guard. Finite positive partition. For any fixed nonnegative integrable exterior mark including positive near/loss weights, arbitrary cap factors outside this guard, and all other exterior action weights, denote resulting partition Z_λ^M. Its integral over guard endpoints/exterior is ∫ M_out G_λ. Differentiation under finite bounded integrals proves
d log Z_λ^M/dλ = β Σ_{guard p} E_{λ,M} (|c_p|−c_p).
No division by a small loss in the derivative beyond its definition as normalized positive marked law. Exact same mark M_out for all λ. The prior two-replica loss augmentation supplies such a positive mark even for arbitrarily tiny original loss.

For arbitrary pairs (x,y),(x',y'), changing frozen endpoint spatial configurations in guard action affects only the two boundary layers of temporal plaquettes, each N plaquettes, or at most 2N distinct plaquettes (thin guard can reduce). All wholly interior terms same under comparison of same free-link integration variables. For each λ∈[0,1], function (1−λ)c+λ|c| has range length≤2. Consequently pointwise ratio of integrands, and of G_λ, between e^{-4βN},e^{4βN}. In particular osc_{x,y} log G_λ≤4βN. It follows that
osc log(G_1/G_0)≤8βN.
For ANY positive exterior mark M with nonzero partition, ratio Z_1^M/Z_0^M is the average of G_1/G_0 under the corresponding normalized λ=0 exterior endpoint law. Thus the log ratios for any two such marks differ by at most 8βN. Relative to an arbitrary deterministic endpoint reference, the same bound applies. Dividing by guard plaquette count P_guard=Θ(mN) for thick ordinary slab geometry yields an O(β/m) discrepancy uniformly in transverse width, choice of mark, and how small its normalization is. Therefore the marked near/loss bulk guard cancellation *rate* converges to the same reference guard rate as thickness grows, if that thermodynamic reference limit exists. No extrapolation of finite-volume numerical D14 values into a proved limit.

In particular the nested loss under interpolation satisfies ℓ_λ=Z_λ^{V}/Z_λ^{W_N}, since common full partition cancels. Exact
| log(ℓ_1/ℓ_0) | ≤ 8βN.
For λ-dependent perturbations other than magnitude interpolation, replacing only a guard interior by any positive factor whose boundary interaction log oscillations are bounded gives the analogous surface-order statement. The crucial conclusion is that **bulk pressure rates cancel between the near and loss marks**, leaving possibly a transverse boundary-order cost. This is count-independent in guard thickness and may be useful when comparing a global free-energy computation to a source-normalized ratio. But e^{-8βN} can vanish as transverse width grows; per-plaquette rate agreement is not bounded relative loss and cannot prove a physical gap.

The closed-center expansion also applies inside a guard with frozen endpoints, retaining supports with even incidence on its free raw links only; boundary incidences on frozen cut links may be odd. A corresponding C_abs,guard using iid center signs only on free links is a valid absolute bound. One can choose raw-link-disjoint test plaquettes entirely interior (each with a free private link) to get a strict extensive closed-constraint improvement as in §1, uniformly in positive exterior marks. This remains a total conditional-guard partition estimate, not a local connected sign bound.

## Precise remaining test
D14's global rate and this marked uniform bulk-rate comparison cannot alone control the boundary-order relative source loss. One needs local sign cancellations after normalization, or the earlier source-specific endpoint score path criterion with bounded loss-marked cost, or another width-uniform actual nested loss estimate. The exact two-replica loss augmentation, near-link loss-relative polynomial tail certificate, and thick-guard roughness controls are available, but no implication from a thermodynamic pressure difference to a normalized local connected correlation has been proved.
