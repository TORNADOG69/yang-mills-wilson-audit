# Empirical latent product-mixture rank certificate (soft covering), independent audit
2026-12-24 10:36. PROVED abstract normalized density estimate, extends arbitrary finite latent mixture guard without explicit quantization map. Actual Wilson likelihood-tail/info bound OPEN; no continuum claim.

## 1. Setup and TV soft covering
Actual cut law J(w), w=(x,z), with nonnegative normalized amplitude Psi=sqrt J and op norm 1/sqrt(Rrel) (actual projected neutral kernel, or correctly normalized signed common-top magnitude as earlier). Suppose a candidate probability Q is a mixture of product endpoint densities q_c(w)=p_c(x)r_c(z), c~nu arbitrary standard Borel latent, Q=∫q_c dnu, TV(J,Q)<=delta. Densities use common dominating cut product measure. For nu-a.e. c, q_c<<Q (joint measure statement, enough for sampling). Define likelihood ell_c=q_c/Q on {Q>0}, arbitrary 0 on null region. At Q-a.e. w, E_nu ell_c(w)=1.

For threshold K>=0, truncate ell_c^K=ell_c 1_{ell_c<=e^K}, unnormalized. Let
   eps=E_nu∫Q ell_c 1_{ell_c>e^K}=Pr_{nu(dc)q_c(dw)}(log ell_c>K),
   m(w)=E ell_c^K(w)=1−tau(w), 0<=tau<=1, ∫Q tau=eps.
Draw R>=1 iid latent c_r~nu, empirical normalized product mixture Q_R=R^-1 Σ_r q_{c_r}. Let truncated empirical density T_R=Q Z_R with Z_R=R^-1 Σ ell_{c_r}^K, and mean T=Q m. Triangle for L1:
   E TV(Q_R,Q) <= (1/2)(E ||Q_R−T_R||_1 + E ||T_R−T||_1 + ||T−Q||_1).
First and last are each eps because truncation nonnegative. Pointwise Var(Z_R)=Var(ell^K)/R<=e^K m(w)/R. Integrate E|Z_R−m| via Cauchy/variance:
   E ||T_R−T||_1 <=∫ Q sqrt(e^K m/R)<=sqrt(e^K/R).
Thus
   E TV(Q_R,Q)<=eps+0.5 sqrt(e^K/R)
(and refine sqrt(e^K(1−eps)/R)). Some deterministic sampled labels attain at most this loss; no constructive label evaluation claimed, labels may repeat. By triangle TV(J,Q_R)<=delta+eps+0.5sqrt(e^K/R) for that sample. If sum<1, Aff(J,Q_R)>=1−that sum. Direct sqrt(Q_R) kernel need NOT rank R. But pointwise sqrt(Q_R)<=Phi=R^-1/2 Σ sqrt(p_{c_r}) sqrt(r_{c_r}), a positive sum of R rank-one normalized product amplitudes, trace norm<=sqrt R. Therefore
   Aff(J,Q_R)<=<Psi,Phi><=sqrt(R/Rrel)
and
   log Rrel<=log R−2log[1−delta−eps−0.5 sqrt(e^K/R)].
This independently verifies parent claim. No need finite latent bin map or uniform TV continuity in c. If q_c fails product form, must separately approximate by product refs with actual normalized Q closeness to J.

## 2. Sharper Hellinger loss, O(e^K/R) instead of its square root
For any z>=0,
   1−sqrt z=(1−z)/2+(sqrt z−1)^2/2 <=(1−z)/2+(z−1)^2/2.
Thus pointwise 1−E sqrt(Z_R) <=tau/2 + [Var(Z_R)+tau²]/2 <=tau+e^K m/(2R).
Because raw empirical likelihood Q_R/Q >=Z_R, multiply by Q and integrate:
   E[1−Aff(Q,Q_R)]<=eps+e^K(1−eps)/(2R).
Thus Hellinger (rather than TV) directly avoids sqrt variance loss. To combine with actual J, use same pointwise inequality with weight sqrt(JQ):
   E Aff(J,Q_R)>=Aff(J,Q)−∫sqrt(JQ) tau−[e^K/(2R)]∫sqrt(JQ)m.
Last integral<=1. Since tau∈[0,1], arithmetic-geometric mean and TV imply
   ∫sqrt(JQ) tau <=(E_J tau+E_Q tau)/2 <=eps+delta/2.
Alternatively by Cauchy, write sqrt(JQ)=Q+(sqrt J−sqrt Q)sqrt Q, giving <=eps+sqrt(2delta eps) because squared Hellinger norm <=2delta and ∫Q tau²<=eps. Also Aff(J,Q)>=1−delta. Hence
   E Aff(J,Q_R)>=1−delta−eps−min(delta/2,sqrt(2delta eps))−e^K/(2R).
Some deterministic sample attains at least this. If positive, trace bound log Rrel<=log R−2 log(that lower bound). Choose stronger of this and §1's TV-affinity lower depending parameter sizes. In particular for delta=0,
   log Rrel <= log R−2 log(1−eps−e^K(1−eps)/(2R)).
This beats square-root sampling penalty, without stronger likelihood assumptions. A third valid combination via Hellinger triangle gives Aff(J,Q_R)>=1−(sqrt(delta)+sqrt(eps+e^K/(2R)))², may be weaker. No claim all bounds optimal.

## 3. Information spectrum and cost
Under joint law nu q_c, positive tail eps above is an information-spectrum probability. Negative part of log ell has finite mean
   E_{nu q_c}[(-log ell)_+]=∫nu Q ell(-log ell)1_{ell<1} <=1/e
since scalar x(-log x)<=1/e on [0,1] and nu⊗Q probability. Thus if I_Q(C;W)=E_{nu q_c} log ell<∞, its positive part mean <=I+1/e, Markov eps<=(I+1/e)/K for K>0. One can sharpen negative-part trivial bound by TV of joint vs its product (x(-log x)<=1−x). Alternatively a finite likelihood pth moment E_{nu⊗Q} ell^p<=M_p for p>1 gives eps<=M_p exp[-(p−1)K]. Neither actual Wilson moment nor mean bound is known here.

For target eps0 choose K=(I+1/e)/eps0 if I bound, then e.g. choose R>=e^K/(2 eta) for Hellinger sampling loss eta (vs TV R>=e^K/(4 eta²)); upper logR~K+log(1/eta)+O(1) by ceiling. This is cutoff independent IF information-spectrum cap uniform and product approximation delta uniform. Base balanced pressure compatibility remains: bound C0=log R−2log affinity must be moderate relative to h_gap t0. No automatic guarantee when coarse latent includes many physical cells. If I infinite but finite cutoff-independent upper-tail threshold K at fixed eps exists, the spectrum formulation still works (no averaging requirement).

For q_c chosen product of actual endpoint marginal conditionals under latent C (Q differs from actual J only by conditional fine dependence), chain identity
   I_Q(C;X,Z)=I_J(C;X)+I_J(C;Z)−I_Q(X;Z)
<=sum of the two endpoint latent informations, since Q shares each (C,X)/(C,Z) marginal and independent X,Z given C under Q. This identity holds with finite information or via suitable extended nonnegative chain inequalities (avoid subtracting infinities). Hence distant coarse-parameter sensitivity/locality can target each endpoint, but does not by itself bound total information if prior latent variation large. In exact midpoint case Q=J, finite mean info already bounds I_J(X;Z) by ordinary data processing, so direct log trace<=I_J(X;Z) also works; soft covering has genuine value for approximate product mixtures J≈Q in TV where J MI may diverge on rare errors, or bounded spectrum tails even if mean diverges. This distinction prevents treating sampling as a proof of missing Wilson info.

## 4. Scope in actual project
Can choose C as full continuous Balaban coarse bulk field or midpoint pair, no finite-bin map needed. Need actual normalized cut product-mixture approximation and uniform positive likelihood-tail control under that candidate mixture, not unnormalized path densities, typical bare Wilson moment bounds, or mere continuity. Exact midpoint conditional independence supplies product representation Q=J, but likelihood information spectrum then still open. Restricted regular first-shell HS endpoint mixing can supply good conditional product approximation in its product chart only; actual all-scale relative mixture and info bounds not supplied. Parent requested no external writes. No continuum claim.
## 5. Essential absolute-continuity caveat (no deterministic continuous endpoint labels)
The preceding likelihood calculation explicitly requires a jointly measurable Radon-Nikodym likelihood of the candidate joint latent-endpoint law nu(dc)q_c(dw) relative to nu(dc)Q(dw), equivalently q_c<<Q for nu-a.e. c with measurable density. A common measurable dominating cut density for q_c suffices; finite I_Q(C;W) also suffices. Mere existence of the mixture probability Q, even if Q has a smooth cut density, does NOT imply this assumption. Counterexample: C uniform on [0,1], q_c=delta_c(dx) times independent uniform dz. Mixture Q is uniform density on [0,1]^2, but every q_c is singular w.r.t Q, the latent joint law has infinite mutual info, and every finite empirical mixture Q_R is supported on finitely many vertical lines, TV(Q_R,Q)=1. Even though Q itself is product and could use a different trivial latent representation, this particular continuous latent cannot be used for soft covering. Deterministic continuous coarse values retained in X or Z can create exactly this pathology. Finite endpoint bins avoid singularity only if actual within-bin residual is controlled; no automatic quantization. Full interior midpoint variables of positive Wilson half kernels are more plausible because their endpoint conditional densities are positive Haar-density products, but uniform likelihood-tail bound remains OPEN.
Moderate retained latent event variant: for actual E with probability p>0, suppose its normalized cut law J_E has candidate product mixture Q_E and likelihood-tail controls as above. Apply soft covering only to Q_E and J_E. Since J>=p J_E pointwise, Aff(J,Q_R)>=sqrt(p) Aff(J_E,Q_R), so add −log p to all resulting log-trace bounds. Thus information spectrum need only controlled on a suitable moderately probable regular coarse region, not all latent histories. Uniform moderate p and compatibility still needed; no actual event proved.
## 6. STRICTLY SHARPER: direct positive nuclear integral, no empirical rank or sampling
In exactly same dominated likelihood setup, define kernel
   Phi(x,z)=∫ sqrt(q_c(x,z)) dnu(c)=∫ sqrt(p_c(x)) sqrt(r_c(z)) dnu(c).
This is NOT sqrt(Q). Each integrand is a rank-one trace-class operator of nuclear norm 1. For jointly measurable conditional densities on separable cut L² spaces, their square-root endpoint vectors are strongly measurable and the rank-one map continuous in those norms, so the integral is a Bochner trace-class integral with ||Phi||_1<=1. Nonnegative kernel representative given by Tonelli/HS integral (also HS norm<=1), no finite latent labels required. Equivalently approximate by simple functions in trace class. Positivity and trace duality give <Psi,Phi><=1/sqrt(Rrel).
On good likelihood ell_c<=e^K, sqrt(ell_c)>=e^-K/2 ell_c, so at each w with Q>0,
   Phi(w)=sqrt(Q(w)) E_c sqrt(ell_c(w)) >= e^-K/2 sqrt(Q(w)) m(w), m=1−tau.
Hence
   1/sqrt(Rrel) >= <Psi,Phi> >= e^-K/2 [Aff(J,Q)−∫sqrt(JQ) tau]
       >= e^-K/2 [1−delta−eps−min(delta/2,sqrt(2delta eps))].
If bracket positive,
   log Rrel <= K−2log[1−delta−eps−min(delta/2,sqrt(2delta eps))].
For δ=0 exact Q=J, log Rrel<=K−2log(1−eps). No need to choose empirical R at all, no extra log sampling count or variance loss. Same singular-latent caveat: common dominated product densities/actual measurable likelihood required. If one has Hellinger control η=1−Aff(J,Q) instead of TV, same direct bracket ≥1−η−eps−sqrt(2 eta eps), by Cauchy with squared Hellinger norm 2η. For retained good event p add −log p as before. Finite info or Renyi moment sufficient for eps, with actual Wilson bound still OPEN. This bound improves soft covering when objective is only operator norm/relative trace; empirical finite rank may still be desired for constructive computation or algorithmic compression. Do not confuse Phi with a probability density amplitude: it is simply a positive trace-class test majorant scaled to truncated likelihood, nuclear norm<=1 is the essential advantage.
## 7. Jensen mean-information and retained-event form of direct guard
For exact Q=J and finite I=I_Q(C;W), same nuclear Phi overlap equals
   <sqrt Q,Phi>=∫nu(dc) Q(dw) sqrt(ell_c(w)) = E_{nu q_c} exp[-log ell_c/2] >= exp[-I/2]
by Jensen (negative part integrable as §3; all integrals finite by affinity<=1). Thus log Rrel<=I directly, no truncation or empirical sample. This is also consistent with ordinary Markov data processing when the product mixture is exact. For approximate Q, the crude mean-info version <Psi,Phi>>=exp(-I/2)−sqrt(2delta) (||Phi||HS<=1) works only if positive; the information-spectrum truncation §6 is robust when I moderate and TV error not exponentially tiny.

For actual latent event E with probability p>0, form its normalized conditional cut law J_E and a dominated product-mixture Q_E, likelihood measured relative to Q_E as in §1. Since Psi=sqrt J>=sqrt p sqrt(J_E), every positive nuclear test Phi_E used above yields overlap at least sqrt p times its conditional overlap. Thus direct log-trace guard adds −log p: e.g.
   log Rrel <= −log p + K −2log[1−delta_E−eps_E−min(delta_E/2,sqrt(2delta_E eps_E))],
or exact mixture and finite mean information log Rrel<=−log p+I_{Q_E}(C;W). Only need a moderately probable good latent region, not all histories; physical BASE compatibility and actual normalized likelihood control remain unproved.
