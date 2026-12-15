# Soft-center smoothing preserves the small-momentum form of the flat Wilson Hessian

Dec 15, 2026. This is a control of the exact effective action at the flat configuration, not the Hessian under typical strongly interacting configurations or a continuum mass gap. It tests whether the auxiliary smoothing secretly inserts a perturbative mass.

## Uniform differentiated locality

For fixed k≥5 and r=ε/√β with ε small, use the cap-noise polymer expansion. Derivatives of order one and two in center coordinates of h_e have uniform bound C βr on their finite neighborhood: when differentiating the difference between a one-link insertion and no insertion, one small link increment remains. Derivatives of the mixed remainder R_p are O(r²) for the same reason, retaining at least two link increments even when differentiating their center factors. Thus for local u=-log m_e,
    ||Hess u|| ≤ C[βr+(βr)²]
by differentiating a log integral (expectation of the second derivative and covariance of the first).

For a polymer γ, a center derivative of e^(−βR_p)−1 is O(βr²), or O(ε²), and likewise for two derivatives. Derivatives of a tilted product prior introduce centered derivatives of h on at most O(|γ|) sites. Thus derivatives of total order j≤2 of z_γ have bound
    C (1+|γ|)^j (1+βr)^j [C βr²]^|γ|.
This is valid uniformly on the entire group and has support only in the polymer's bounded enlargement. The same estimate can be inserted into the absolute cluster expansion termwise. Derivatives of a product choose at most two factors; polynomial factors in the total size are absorbed by taking a slightly stronger exponential allowance in the Kotecký–Preiss test (make ε small initially). Consequently the Hessian of the sum of connected-cluster potentials has an exponentially decaying kernel with row norm, including every fixed distance moment, at most C (1+βr)² βr². These statements are for the action as a function of center links, not the covariance under its probability law.

Combining local and polymer terms, the difference Hessian kernel between exact center action and bare Wilson action, divided by β, has every fixed distance moment at most
    C [r+β r² + (1+βr)² r²] ≤ C'(ε²+r)
for β≥1 and ε small. Control comes from differentiating the uniformly convergent local expansion, not an annealed derivative estimate or numerical comparison.

## Gauge invariance and inversion at the flat field

Use an even periodic four-torus of side M; set all center links to identity. Each local contribution to the difference action is gauge invariant, and its first derivative at the flat field is zero by constant SU(2) conjugation invariance. Restrict the polymer sum for a moment to clusters whose padded supports lift into a contractible box smaller than M/2. The discarded part has Hessian row norm O(β(ε²+r) e^(−cM)); it requires supports of diameter at least order M, including any winding terms.

Consider a spatially and temporally constant perturbation a_i = c_i X in one common imaginary quaternion color X. The links exp(t c_i X) commute and are a pure gauge on every such contractible support (choose site phases exp(t Σ_i x_i c_i X) with the appropriate sign). Hence each retained gauge-invariant potential is constant along that path. A globally color-invariant quadratic form is the identity in the color factor, so by testing all c_i it follows that the *full* retained constant-mode Hessian vanishes. This argument does not require claiming commuting torus holonomies are globally pure gauge.

The retained sum is translation- and inversion-invariant, since the cap noise, Wilson interactions and cluster-diameter truncation have these symmetries. In the edge-centered Fourier convention, inversion x↦−x sends a link tangent to its negative at the reflected edge center. The two minus signs cancel in the Hessian, and the Fourier symbol is even in k. With the zero value at k=0 and the summed second distance moment of the kernel, the retained difference symbol is bounded by C β(ε²+r)|k|² on the fundamental Brillouin box, by |cos(k·x)−1|≤|k·x|²/2. Adding back the excluded tail,
    || Hess S_eff(flat;k) − Hess S_W(flat;k) ||
      ≤ C β(ε²+r) [ |k|² + e^(−cM) ].

On transverse nonzero modes the bare Hessian eigenvalue is β q(k), q(k)=4 Σ_i sin²(k_i/2), comparable to β|k|². Thus a sufficiently small smoothing step preserves its quadratic order and cannot create a nonzero constant term in the flat dispersion as M→∞. This agrees with the exact noncompact Gaussian calculation: if C=U+independent noise with covariance σ² I, its precision is Q(I+σ² Q)^(-1) and the posterior precision is Q+σ^(-2)I. The posterior can be uniformly strongly mixing while the center marginal retains the low mode. The nonlinear Wilson mass-gap problem concerns the actual interacting center Gibbs measure (or equivalent original law), not its Hessian at one flat configuration.
