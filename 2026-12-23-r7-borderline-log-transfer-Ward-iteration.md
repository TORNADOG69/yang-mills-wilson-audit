# Single seed and logarithmic borderline improvement for the bosonic stress-curl Ward iteration

23 December 2026. Conditional mathematics, no claim these infrared hypotheses hold for the actual SU(2) continuum. Complements the audited Xu pure-stress projected curl argument and phase-space grid interface. Goal: identify a weaker type of low-transfer improvement than a fixed power alpha>1. All point-compression domains, charge commutator, one-sided energy tails and local cyclicity must be those of the actual selected phase as in the earlier conditional theorem.

## 1. Single seed (not a full little-o)

For the prior alpha>1 recurrence, the smallness B(E)=o(E^5) was used only to select one starting e with b0=B(e)/e^5 below a fixed threshold. Uniform engineering upper bound B(E)≤C E^5 for sufficiently small E, polynomial high-energy tails, uniform charge/interpolation constants and the same hypotheses on energy-transfer estimates give a uniform threshold c L^{-A} independent of e. Thus a liminf_{E↓0} B(E)/E^5=0 suffices; indeed one suitably small seed at a known e suffices. The uniform envelope (or explicit controlled high-band tail at that seed) is still required, and a vacuum-to-operator promotion is separate. A sequence of low vacuum norms alone is not the operator seed. Free Maxwell saturates the necessary smallness and is not a counterexample to the conditional implication.

## 2. Logarithmically improved linear transfer

Let B(E)=max ||P_E D_I P_E|| and G(E)=max ||P_E ∂_μ D_I P_E||. Assume the uniform engineering envelope above and, for 0<s≤1,
  ||P_E D_{≤sE} P_E|| ≤ C E^5 s / (1+log(1/s))^η.
Together with smooth inverse-derivative patch bounds on the complement (as in the prior proof), this implies with b=B(E)/E^5, g=G(E)/E^6,
  b ≤ C [s/(1+log(1/s))^η + g/s].
For small 0<g<g*, take s=√g (1+log(1/g))^{η/2}; s≤1 and log(1/s)≥(1/4)log(1/g) for g sufficiently small depending on η. Hence
  b ≤ C_η √g / (1+log(1/g))^{η/2}.
At g=0 send s→0. For non-small g engineering upper bounds fill in constants if needed. Unlike a fixed extra power, this is asymptotically linear in B after the charge commutator; a geometric radius sequence need not work.

## 3. Polynomial radius schedule with Gevrey transfer tails

Additional genuine hypothesis: the local charge family can be chosen compact Gevrey with energy-split Fourier tail estimate (including high-energy weighted shell sum) exponential in (R h)^σ for a fixed 0<σ<1, e.g.
  G(E') ≤ C R^4 [B(E)^2 + e^{10} exp(-c (Rh)^σ)]
uniform e/2≤E'<E≤e, h=E-E', R≥e^{-1}, Rh≥1; harmless fixed powers of Rh may be absorbed by c. Here e^{10} denotes the tenth POWER of the small starting spectral energy e, not exp(10). This is not asserted for the pinned Wightman construction. The intended sufficient analytic mechanism is a compact Gevrey cutoff in the charge smearing, with smooth Gevrey high-transfer cutoff and uniform energy compression shell calculus; polynomial growth and sum over separated high shell transfers must be checked. The prior Schwartz N-tail for each fixed N does NOT automatically establish such an estimate. The inequality is an explicit conditional input.

Suppose η>8, choose σ sufficiently close to 1, d>0 small and q such that
  d+1+1/σ < q < η/4 .
Choose 0<D<η/2−2q. Set m=n+n0, E_n=e/2+ (e/2)(n0/m)^d, R_n=L m^q/e, n0,L≥1 fixed. Then h_n≥c_d e n0^d m^{−d−1} and R_n h_n≥c_d L m^{q−d−1} (ignore n0^d≥1). Let b_n=B(E_n)/e^5, g_n=G(E_n)/e^6. Since E_n∼e, normalizing by e instead of E_n changes bounded constants only, including the logarithm for small g. The charge estimate says
  g_{n+1} ≤ C L^4 m^{4q} [ b_n² + exp(-c' (L m^{q−d−1})^σ) ].
Because σ(q−d−1)>1, for all sufficiently large m, the exponential tail is ≤ exp(-2 D m log m) independently of e. If inductively b_n≤exp(-D m log m), then g_{n+1}≤2C L^4 m^{4q} exp(-2D m log m). For m sufficiently large g small and 1+log(1/g)≥D m log m. Applying interpolation (monotone in small g) yields
  b_{n+1} ≤ C' L² m^{2q}(D m log m)^{−η/2} exp(-D m log m).
The ratio of this right side to exp(-D(m+1)log(m+1)) is at most
  C'' L² D^{−η/2} m^{2q−η/2+D}(log m)^{−η/2},
since (m+1)log(m+1)−m log m≤log m+2. The exponent on m is strictly negative by choice of D. Increase n0 (after fixed σ,d,q,D,L) so the ratio is ≤1 for all m≥n0, and the tail/small-g premises hold. Select one e with b_0≤exp(-D n0 log n0) (uniform engineering upper envelope and actual operator liminf suffice). The induction gives B(e/2)=0 by monotonicity and b_n→0, exactly. The prior local charge and one-sided tail passage then implies a positive energy gap in that selected phase, if those hypotheses all hold.

If η≤8 this particular schedule does not close with compact Gevrey σ<1. No optimality claim. This does not prove that log gain holds or that the threshold η>8 is necessary. The point is a genuinely weaker ASYMPTOTIC transfer target than any alpha>1, at cost of an explicit stronger tail input. Simply inserting logarithms into the previous geometric iteration is unjustified. A finite-polynomial tail bound alone is insufficient for this exponentially small seed schedule.

## 4. Selected phase warning

For averaging over phases, if nonnegative scaled vacuum mass functions f_E have phase-averaged values tending to 0 along E_j, Fatou gives liminf_j f_Ej=0 almost everywhere (and stronger subsequences by Markov/Borel-Cantelli). This is not a uniform positive gap and does not justify the selected phase or an averaged q<1; the seed may occur at different scales in different phases. If scaled operator seed functions are equicontinuous on a compact full-support phase space and their averages tend to zero, nonnegativity plus finite covering gives uniform smallness; this is an extra uniform infrared premise, not supplied by weak continuity of each unscaled spectrum. A single selected-phase seed remains the safe target. No Yang-Mills mass-gap claim.

## 5. Independent audit and conditional Gevrey construction

Independent adversarial review passed §§1–4, including the logarithmic scheduling exponents. The Gevrey tail is available conditionally under the same coherent point-compression, translation multiplier calculus and charge-domain bounds, with compact Gevrey cutoffs of order 1/σ>1 in the charge test (temporal step derivative and spatial cutoff). The polynomial coordinate factors preserve Gevrey on compact support. For the fixed charge test f, derivatives through order 3 of its Fourier transform satisfy |∂^α fhat(p)|≤Cα exp(−c|p|^σ), because x^α f remains compact Gevrey. Smooth high-pass m_a(p)=(1−η0(p0/a)) fhat(p), a=Rh≥1, vanishes at |p0|<c0 a, and derivatives of the cutoff have bounded factors a^-k. Weighted Cauchy and Plancherel in four dimensions give ||check m_a||_1≤C∑_{|α|≤3}||∂^α m_a||_2≤C exp(−c′a^σ) (3>4/2). Rescaling gives R^4 exp(−c′(Rh)^σ). Between energy projections separated by h the multiplier changes no needed matrix element; higher intermediate dyadic bands K≈2^l e contribute their polynomial compression envelope multiplied by exp[−c(R K)^σ], a uniformly summable bound ≤C e^10 exp(−c′′(Rh)^σ). This conditional derivation requires the actual common-domain energy form and uniform operator multiplier/tail control; it is not an inference from bare Schwartz temperateness or the pinned OS vector convergence alone. Thus the log improvement is a mathematically consistent sufficient alternative to alpha>1, still with several OPEN actual pure-Wilson inputs. No continuum claim.
