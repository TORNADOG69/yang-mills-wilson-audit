# Source-inserted twist cooling: spectator obstruction and normalized thermal criterion

Status: complements temporal agent's 2026-12-23-r7-source-inserted-twist-cooling-thermal-criterion.md. Exact positive restricted Wilson cap-subcomplex spectator factor, precise normalized cooling sufficient condition and purely spectral counterexample to naive thermal subtraction. Not a counterexample to full isotropic Wilson, actual registered source, or accepted ordered limit. No repo writes.

## 1. Actual positive Wilson spectator factor can destroy absolute cooling while source ratio good

At fixed finite spatial/coupling transfer, normalize Perron λ0=1, E≥0. Use temporal notation M total blank duration, b filter, t reading (compatible guards). U_M(t)=ordinary source-filtered numerator, G_M(t)=R-twisted long-arm numerator, F_M(t)=U_M(t)/Z_period with common actual source/transfer factors. For added blank time s, J_s=G_{M+s}(t)/U_M(t), as temporal note. Absence of partition factor there is essential for its absolute-energy threshold proof, but can make it too strong to prove from source-local decay alone.

Concrete real positive Wilson selected subcomplex: spectator is one square cap per time step, smooth private four-face prism annuli between adjacent caps. Exact class transfer
 Q_4(x,y)=Σ_{n≥0} r_n(β)^4 χ_n(x)χ_n(y)
has Perron1 and class eigenvalues r_n^4, all n≥0 (full raw kernel gauge invariant, other modes zero). At β>0 fixed r1∈(0,1), gap m_spec=−log r1^4>0 in step units. Spectator circle partition Z_s(L)=Σ_{n≥0}r_n^(4L)>1 strictly decreasing L>0. Place N disjoint independent such rings on reflection-fixed x_1=0 plane (square caps in spatial 2,3, temporal connecting annuli directions 0); R acts identity on their raw variables. All private raw links/actions mutually disjoint. This is a genuine restricted Wilson subcomplex with inactive other plaquettes, not full isotropic Wilson.

For active subsystem use two other disjoint cap chains swapped by spatial R. Transfer T_A=Q_4⊗Q_4, vacuum constant, odd vacuum gap m=−log r1^4, A= multiplication by χ_1(x_+)−χ_1(x_−), real Hermitian R-odd local rooted polynomial (NOT the registered shear). A vacuum vector lies exactly in energy m odd sector, nonzero. At fixed t,b and large M, filtered ratio tends exp(−mb) as M→∞ by ordinary finite-species cap spectral trace with fixed active geometry (positive buffers, summable r_n powers); hence choose finite sufficiently large M pre-midpoint with F_A(t+b)/F_A(t)<q<1. This is exact genuine active contraction, independent of number of spectators. Tensor full transfer T=T_A⊗T_s^⊗N, R=R_A⊗I, source A_full=A⊗I. Odd vacuum threshold m remains unchanged (spectator energies≥0), source commutator extends with spectator free evolution contributions; careful accounting if A is a duration-w slab: spectator insertion is unmarked T_s^w, so spectator trace length includes all blanks and slab widths. For instantaneous A chosen here w=0. All source matrix elements connect identical spectator states, so energy differences same active d. Exact factors
 U_M^full(t)=U_M^A(t) Z_s(M)^N,
 G_M^full(t)=G_M^A(t) Z_s(M)^N,
 F_M^full(t)=F_M^A(t)
because normalized partition Z_A(M)Z_s(M)^N. But
 U_{M+s}^full/U_M^full=(U_{M+s}^A/U_M^A)[Z_s(M+s)/Z_s(M)]^N,
 G_{M+s}^full/U_M^full=(G_{M+s}^A/U_M^A)[Z_s(M+s)/Z_s(M)]^N.
At fixed M,s>0, strict ratio of spectator partitions<1, so absolute added-blank cooling and J_s→0 as N→∞, despite uniform odd gap and actual normalized F contraction. Thus positive source-local decay alone cannot give temporal note's sufficient absolute cooling lower. Source-rooted log cancellation eliminates disconnected spectator factors only in normalized source observable, not absolute λ0-normalized U cooling ratio.

Scope: this fixed-M growing-volume example is not the accepted matched physical period/mesh sequence. In this particular bounded-coupling tube model, if L=physical p/a grows and number spectators polynomial in L, then Z_s(L)−1≤r1^(4L)/(1−r1^(4L)) by r_n≤r1^n, so N log Z_s(L)→0 at β≤2.5 uniformly fixed p as a→0. Hence its spectator obstruction disappears in that ordered regime. It illustrates exactly the extra thermal estimate needed; cannot simply conclude it persists in actual accepted path. If one chose β(a)∼1/a instead of actual family scaling, individual tube gaps in physical units could stay finite and cutoff-growing spectator count again matter at fixed p; not our accepted path. In interacting full Wilson no factorization or corresponding thermal trace estimate presently available.

## 2. Normalized J ratio: exact what is lost and sufficient additional observable

Let Z_M denote actual λ0-normalized thermal partition at full period (include fixed source slab width in duration if needed). Define
 R_Z(s)=Z_{M+s}/Z_M=E_{thermal,M}[exp(−sE)],
 J_s^norm=(G_{M+s}(t)/Z_{M+s})/(U_M(t)/Z_M)=J_s/R_Z(s).
This cancels independent spectator products exactly. But the temporal threshold proof uses absolute energies on source long arm, and gives the exact inequality
 J_s≤p_high+(1−p_high)e^(−sm/2),
where p_high is actual source-inserted weight d≥m/2 (low d implies both energies≥m/2 by odd vacuum threshold). Thus
 **p_high ≥ [J_s^norm R_Z(s)−e^(−sm/2)]/(1−e^(−sm/2))**
whenever numerator positive. This is the correct normalized criterion: a nontrivial lower on Jnorm alone not enough; need actual observable R_Z(s), or a replacement active-sector energy distribution whose threshold m concerns the source alternation. If Jnorm≥η and R_Z≥c with η c>e^(−sm/2), gives uniform positive high-gap fraction, then exact pre-midpoint q_h of temporal note. Alternatively if thermal expectation E_{thermal} E≤E_*<m/2, Jensen R_Z≥e^(−s E_*), so Jnorm≥η>e^(−s(m/2−E_*)) sufficient. For q uniform need margin independent cutoff/period.

Concrete extra thermal trace sufficient: uniform bound Z_{M/2}≤C at compatible half physical period and same spatial lattice/coupling, λ0 normalized. Then Z_M≥1 and
 E_thermal,M E = (Σ E e^(−M E))/Z_M ≤ [2/(e M)] Z_{M/2} ≤2C/(e M),
because sup_{E≥0} E e^(−M E/2)=2/(e M). Also thermal tail Pr(E≥m/2)≤C e^(−Mm/4). Hence R_Z(s)≥exp(−2Cs/(eM))→1 for fixed s and M→∞. Such trace bound on accepted physical matched spatial volume and half period (including full ultraviolet limit) is a new substantial nuclearity/thermal estimate, NOT supplied by vacuum odd gap, compact finite-lattice trace, or actual source locality. Could be weakened to actual Z_{M/2}/Z_M=o(M). In exact spectator factorization one only needs active partition version if source leaves spectator states identical and odd threshold is active. Then all formulas legitimately use H_active and Z_active, since d is active energy difference and source weights factor spectator Gibbs. For full isotropic Wilson, proving source-linked approximate factorization or conditional active energy decomposition is precisely missing; no arbitrary active-region partition subtraction authorized by λ0 normalization. Formal rooted cluster spectator cancellation controls normalized ratios but does not identify the threshold on a renormalized active energy.

The ordinary normalized cooling derivative may be informative:
 ∂_s log[(U_{M+s}/Z_{M+s})/(U_M/Z_M)] = −E_source,M+s(E_long)+E_thermal,M+s(E).
It measures source energy EXCESS, not absolute low energy. Without thermal concentration or active local spectral decomposition it cannot directly imply E_long<m/2 or d≥m/2.

## 3. Pure spectral obstruction to naïve thermal normalization replacement, even with nonzero vacuum overlap

Finite family (abstract, not claimed Wilson): unique even vacuum E0=0, N even excited states e_k at E=m, N odd o_k at E=m+δ, m>0 fixed, δ>0 small; reflection diagonal. Real bounded R-odd A swaps e_k↔o_k with entries1, optionally tiny positive vacuum↔o_1 entry ε (ensure nonzero vacuum source overlap without dominating). Odd vacuum gap≥m. Let M→∞, choose t pre-midpoint with δ(M−2t)→∞ (e.g. t=M/4), δ→0, N e^(−mM)→∞ (choose N≥e^(2mM)). Fix b,s positive. Pair source weights (ignoring tiny vacuum term)
 U_M(t)=N f_b(δ)e^(−mM)[e^(−δt)+e^(−δ(M−t))],
 G_M(t)=N f_b(δ)e^(−mM)[e^(−δt)−e^(−δ(M−t))].
Even long state dominates by δ(M−2t)→∞, hence G_M/U_M→1, all source differences d=δ→0, actual F(t+b)/F(t)=U_M(t+b)/U_M(t)→1. Thermal partition Z_M=1+N e^(−mM)(1+e^(−δM)), dominated excited even multiplicity, so R_Z(s)→e^(−ms). Added source U ratio likewise→e^(−ms), G_{M+s}/U_M→e^(−ms). Therefore **J_s^norm→1** while every source weight is low-gap asymptotically. Add vacuum coupling ε sufficiently small depending family parameters so its high-gap contribution negligible (positive nonzero vacuum overlap at each finite member). A bounded uniformly (direct sum pair swaps plus tiny entry). All formulas exact spectral, no suggestion actual Wilson realizes this degeneracy. Shows qualitative normalized cooling or normalized twist near1 plus odd vacuum gap does NOT imply high-gap source fraction without thermal/active energy estimate. The problem is not merely spectator volume; actual long-arm energies could be high thermal typical and opposite parity nearly degenerate.

## 4. Next target

Temporal twist-cooling criterion remains a valid sufficient test with absolute λ0-normalized ratios. It may be hard/too strong in broad models. Normalizing by full thermal partition cancels independent spectator factors but subtracts precisely the absolute energy needed in vacuum-threshold argument. A rigorous repair needs either actual R_Z lower with required margin on accepted geometry (potentially derive via uniform finite physical-volume heat trace), or exact/controlled source-active spectral decomposition where spectator energies cancel both kernel and threshold, or directly bound high energy-DIFFERENCE source weights via actual #210 two-cut polynomial controls. These are explicit unresolved tasks. No repo writes.
