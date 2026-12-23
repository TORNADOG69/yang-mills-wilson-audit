# RG → actual #210 registered source ratio: exact relative thermal interface (M37/M40)

Public-safe conditional handoff for research coordination. No assertion RG inputs proved or full continuum gap. Read Claude branch research/claude-board-20261223/claude-board/BOARD.md sections M37.1 Lemma O, M38.2 complex fine sources, M40 Lemma R9′. Combines with actual #64/#210 two-cut certificate 2026-12-23-r7-actual-registered-filtered-two-cut-polynomial-control-certificate.md and actual slab low-window formula 2026-12-23-r7-signed-stencil-radial-smear-uniform-temporal-gram.md.

## 1. Fixed spatial box, actual source slabs and normalization

Fix spatial physical side P, mesh a and coupling of actual accepted family at that box. Use same spatial Wilson transfer T normalized Perron eigenvalue to 1, T=e^{-aH}, H≥0, vacuum Ω. All lengths below PHYSICAL and compatible mesh steps. Auxiliary temporal lengths vary holding SAME spatial lattice/coupling/source evaluator fixed; do not identify with another accepted period p whose coupling/spatial side may differ. Time-local positive transfer on physical e=0 sector as applicable.

A=actual real Hermitian time-even registered bare shear smeared slab kernel of duration w (radial mass-one spacetime profile and positive padding), same source as #64, not arbitrary clover. Any terminal/mesh scalar normalization multiplies all A by common factor and all following quadratic source quantities by its square. If using λ0-normalized T, include corresponding unmarked slab-duration normalization of A; this remains common for all temporal lengths at fixed spatial kernel. D=[e^{-bH},A] anti-Hermitian duration w+b, actual difference of two shifted source smears. For actual temporal period L, center separation t with positive guards, define short blank s=t−w−b≥0, long blank ℓ=L−t−w−b≥0. Then L=ℓ+s+2(w+b). Exact #209/#210 numerator
 U_ℓ(s)=Tr[e^{-ℓH} D e^{-sH} D*],
 F_L(t)=U_ℓ(s)/Z_L
with common bare source normalization, Z_L=Tr e^{-LH} (λ0 normalized). Reflection sign handled by D,D*. Same-period ratio F_L(t+b)/F_L(t)=U_{ℓ−b}(s+b)/U_ℓ(s). No partition prefactor or terminal map survives that ratio. Source polynomial may be spatio-temporal fixed stencil; exact two-cut norm formula is available for even physical b=2 and compatible parity, but the trace derivation here doesn't require nested forecasts.

Vacuum term V_s=⟨Ω,D e^{-sH}D*Ω⟩=||e^{-sH/2}(I−e^{-bH})AΩ||². D*Ω=(I−e^{-bH})AΩ, exact. It is the filtered vacuum source weight; no vacuum constant. All excited terms of U_ℓ(s) nonnegative.

## 2. Exact source-relative M40 refinement (no bound by raw operator norm)

Assume finite spatial e=0 sector full vacuum gap Δ(P)>0 uniform in a (M40 condition G at fixed P). For fixed ℓ0>0 with valid buffers, expand long-arm trace in eigenstates:
 U_ℓ(s)−V_s=Σ_{j>0} e^{-ℓE_j} ||e^{-sH/2}D*|j⟩||².
Therefore for ℓ≥ℓ0
 **0≤U_ℓ(s)−V_s ≤ e^{−(ℓ−ℓ0)Δ(P)} [U_ℓ0(s)−V_s] ≤ e^{−(ℓ−ℓ0)Δ(P)} U_ℓ0(s).**
Exact same-source thermal comparison, no global ||A||² or trace volume factor. Using V_{s+b}≤exp(−bΔ) V_s from vacuum spectral support and U_ℓ≥V_s, obtain
 **F_L(t+b)/F_L(t) ≤ e^{−bΔ} + e^{−(ℓ−b−ℓ0)Δ} U_ℓ0(s+b)/V_s**
for ℓ−b≥ℓ0, V_s>0. If only odd vacuum threshold m known, it bounds V ratio for R-odd A but does NOT bound all long-arm excited tail (which may include even modes below m); full Δ or separate actual marked thermal-tail bound still needed.

Thus sufficient RG handoff on a common positive source scale S_{a,P}:
  (U) U_ℓ0(s+b) ≤ C_U(P,s) S, uniform fine cutoff.
  (V) V_s ≥ c_V(P,s) S, c_V>0 uniform fine cutoff.
Then actual same-period ratio ≤exp(−bΔ)+(C_U/c_V) exp(−(ℓ−b−ℓ0)Δ). For fixed P with Δ>0, choose long blank ℓ≥b+ℓ0+Δ^-1 ln[2 C_U/(c_V(1−exp(−bΔ)))] (or max with necessary positive guard), giving q≤(1+exp(−bΔ))/2. This converts fixed-P source estimates without ever bounding an absolute discrepancy relative to a potentially vanishing bare source norm. Need additionally physical period L=P eventually provide this long guard and uniform q as spatial P grows; fixed small-box Δ(P)∼1/P plainly not enough. Could use stronger source-specific high-energy-difference proof instead of full gap.

## 3. What M37 Lemma O must supply for (U)

Lemma O converts bounded local source pair into complex perturbations by Cauchy of log Z bidisc. For actual filtered source difference polynomials in two slabs (same reflected sign as #210, finite union supports, R odd so one-point zero), the mixed derivative equals actual normalized filtered covariance U_ℓ0(s+b)/Z_{L0}, with L0=ℓ0+(s+b)+2(w+b). Need a bound of the form
 |∂λ∂μ log Z| ≤ [r_F(a,P) r_G(a,P)]^-1 E_mix(a,P,s) ≤ C_mix(P,s) S_{a,P},
where E_mix is total absolute convergent connected mixed part (or certified cancellation), not merely one polymer's pointwise bound without entropy sum. Source radius r may shrink with cutoff/poly size. M38.2's allowance of r(F,a) as small as needed suffices to infer a vacuum spectral threshold at each fixed a by t→∞ (finite prefactor can be huge), but gives NO automatic source-relative uniform upper. Must control the divided mixed norm r_F^-1 r_G^-1 E_mix on actual common S (or choose S accordingly AND prove lower (V) on same scale). Source support physically smeared contains many anchors, so this cannot be silently replaced by fixed number of microscopic insertions.

M40 condition (Tr) Tr e^{-T0 H}≤C0(P,T0) uniformly a at fixed P implies Z_{L0}≤C0 for L0≥T0. Combined with normalized M37 upper gives (U) with C_U=C0 C_mix. If M37 provides unnormalized source trace upper directly, no separate partition factor needed. The two-sided UV stability derivation in M40 (marked B-pub, not fully re-read) gives possible C0(P)~C_free(T0)e^{2cP³ T0}, not uniform growing P; twist and actual full periodic source sector must match. A uniform fixed-P trace bound is valuable for thermal-to-vacuum order, but in accepted isotropic L=P→∞ it may give no small error without P-dependent constants and gap control. Also free zero/valley modes must be handled in the applicable physical sector before using free trace bound.

## 4. What actual source lower (V) requires

Let A0 actual local Hermitian slab insertion duration w0 from concrete P_q, ψ=A0Ω. Radial smear A is sum of exact translated A0 kernels padded on each side, positive weights b0(u,x), total sum W_h, durations nonnegative with max left padding ≤w. Spatial translations commute T, vacuum invariant; joint spectral multiplier on ψ is Σ b0(u,x) exp(−τ_u E) exp(i p·x). On low PHYSICAL momentum ball |p|≤p* with radius(R_b)p*≤1/2, every cos≥cos(1/2), so for E≤Λ multiplier modulus≥cos(1/2) W_h exp(−wΛ) (actual discrete spacetime weights, no separability). Select source spectral window
 Π_win =1_{|p|≤p_*, δ≤E≤Λ}, δ>0, Λ finite in physical units.
Then
 V_s ≥ cos²(1/2) W_h² e^{−(2w+s)Λ}(1−e^{-bδ})² ||Π_win ψ||².
If coefficient basis A0,λ actual raw section supplied, low-window Gram G_win,λκ=⟨Π_win A0,λΩ,Π_win A0,κΩ⟩. Need actual fixed c (shear q evaluation coefficients) satisfy W_h² c*G_win c ≥c0(P) S uniformly a. Then (V) follows with explicit physical constants. Lower check by positive transfer moment, e.g. on low p projector can subtract high E tail from <ψ,P_low e^{-uH}ψ>, but for positive lower cutoff δ also subtract zero/low energy contribution or use established vacuum source gap (R-odd A0 implies no even vacuum and if gap Δ then choose δ≤Δ). More explicitly if Δ on full positive Hilbert and A0 odd, E≥Δ for ψ, so Π_win with δ≤Δ; then ||Π_win ψ||²≥⟨ψ,P_low e^{-uH}ψ⟩−e^{-uΛ}||ψ||². Alternatively direct finite polynomial spectral window witness. These are falsifiable ordinary actual vacuum Gram requirements, not generic source-sup estimates.

#55 radial continuum multiplier is nonvanishing on forward cone and selected shear weight nonzero by Ward/structure; this does not imply uniform FINITE-cutoff vacuum low-window Gram under fixed P or actual isotropic periods. #64 SectionData.stencil/evalC concrete coefficients not supplied, Taylor Sound only smooth radial jets, not ultraviolet source projection. Need actual evaluator and relative low spectral proof or independently controlled convergence with appropriate source normalization. See Taylor-null obstruction note for concrete local Sound freedom. R9′ with bounded norm source controls absolute thermal error only; no division by vanishing S/V permitted. If registered source normalization has bounded physical operator norm AND reference window mass bounded below after that normalization, M40 applies; those are extra source conditions, not automatic from complex local source existence.

## 5. Exact interface checklist (open)

For an RG result intended to close actual ordered #210 via vacuum/source cooling, deliver:
1. Exact actual P_q stencil/coefficients or a certified source-transport representation for them including nonseparable radial spacetime smear, signed temporal filter and common source scalar, not an arbitrary curvature discretization.
2. Actual source-relative mixed derivative upper at auxiliary same-kernel period ℓ0+s+b+2(w+b) and thermal trace factor (or direct U upper), with Cauchy radius explicitly charged to source scale S.
3. Actual vacuum low-(p,E) window lower on SAME S, or direct V_s lower, surviving cutoff. Can use exact low-window Gram and vacuum transfer moment test above.
4. Uniform spatial-P vacuum/source spectral threshold and adequate thermal long-arm bound; M40 fixed-box G,Tr useful but not large-P transfer. Demonstrate accepted isotropic temporal period provides guard relative to C_U/c_V and Δ. No use of changed accepted coupling in auxiliary time comparison.
5. Or avoid vacuum thermal comparison entirely by supplying actual same-period polynomial-control two-cut residual ratio certificate from previous note; this tests full finite-period source directly and doesn't assume #64 near covariance cap surrogate.

These conditions distinguish M37's legitimate finite-a spectral extraction from the required cutoff/period-uniform relative source ratio. No one of M37/M40 alone closes R7 or the continuum mass gap. No repo writes.

## 6. Sector matching caution

M40 explicitly states (G),(Tr) on e=0 physical sector at fixed box (possibly twisted CT setting). The ordinary periodic raw Wilson trace in #64/#210 may include additional global electric-flux sectors even though local contractible gauge-invariant source preserves each sector. Sector preservation does not erase their thermal contributions in an unprojected trace. Apply the exact tail inequality only to the SAME trace space: either prove actual intended observable uses e=0 projected trace, or supply gap/trace/source-weighted suppression of additional sectors (including how source ratios and partition change under projection). Likewise twisted vs untwisted transfer/source and fixed spatial geometry must match. No identification by notation alone. This is separate from scalar terminal normalization and growing-period guards.
