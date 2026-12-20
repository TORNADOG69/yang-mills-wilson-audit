# Polynomial local comparison for refreshed-neighbor Wilson angular redraw

20 December 2026. Follow-up to [#254](https://github.com/TORNADOG69/yang-mills-wilson-audit/pull/254)–[#256](https://github.com/TORNADOG69/yang-mills-wilson-audit/pull/256). Actual conditional pair, not whole-cut or physical transfer gap.

## 1. Pair and claim

Freeze all links except spatial cut link q and a free parallel off-cut neighbor v sharing exactly one temporal plaquette on a nondegenerate lattice. Quaternion orthogonal coordinate change absorbs the shared face transport into v. The conditional pair density on S³×S³ is proportional to exp[β(B·q+C·v+q·v)], |B|,|C|≤5. Let π(q) be its marginal. Refresh v given q, retain induced alignment q·(B+v), then independently redraw q on its Haar latitude (as in #254). The resulting compressed q kernel M is positive selfadjoint and reversible: it is the two-block conditional projection compression through the latent (v,alignment). Its Dirichlet form E_M(g)=E_{v,alignment} Var(g(q)|v,alignment). For β≥1 we prove, uniformly over the frozen fields,

    Var_π g ≤ C (1+β)^18 E_M(g).                              (1)

β-power is conservative. Constants depend only on fixed local dimension, not exterior, β or lattice volume.

## 2. Two-step minorization by coarea

Let δ=c0/(1+β)^(1/2) with c0 a small universal constant. At any q choose v0 a conditional v mode, i.e. (C+q)/|C+q| if nonzero and arbitrary otherwise. Choose unit e perpendicular in R4 to q,v0,B+v0 (at least one such direction). Consider intermediate q_m in a ball of radius cδ⁴ about exp_q(δ³e), and target q′ within cδ⁴ of q. Both nonzero chord vectors (q_m−q) and (q′−q_m) have lengths comparable to δ³ and unit directions n=±e+O(δ). Consequently |n·v0|, |h| and |h−n·v0| are O(δ) with h=−B·n.

The Haar projection density g_lat(t)=2√(1−t²)/π on S³ gives the exact angular conditional kernel wrt Haar(dz), at q,v with staple b=B+v nonzero and nonpolar radius:

    |b| δ_Dirac((z−q)·b) / g_lat(q·b̂).

Integrate over v|q and apply coarea to the constraint v·n=h for chord z−q. Since g_lat(q·b̂)≤C and g_lat(h)≥c for our chords, the resulting density is bounded below by c/|z−q| times the slice integral of |B+v| p(v|q) on v·n=h with normalized slice measure. The nearest slice point to v0 is O(δ) away, and this slice has S² radius ≥1/2. A slice cap of size δ there has area ≥cδ²; excluding |B+v|<γδ removes ≤Cγ²δ², so a fixed small γ retains ≥c′δ². Degenerate staples or poles may be omitted (at most finitely many v on the slice). Within O(δ) of v0 the vMF density p(v|q)≥c relative Haar since κ≤6β and κδ²≤C. For the second leg use p(v|q_m)/p(v|q)≥exp(−2β||q_m−q||)≥c, so the same cap estimate applies. Thus each leg kernel density≥cδ³/|chord|≥c. Integrating middle Haar ball of volume comparable to δ¹² gives

    M²(q,dq′) ≥ cδ¹² 1_{dist(q,q′)≤cδ⁴} dHaar(q′)
               ≥ cδ²⁴ K_ball,ρ(q,dq′),     ρ=cδ⁴,            (2)

where K_ball,ρ is normalized Haar cap; density statements hold a.e. and the equality q′=q causes no degenerate leg. All constants uniform. The cap proposal itself need not be reversible under π; (2) compares its nonnegative anchored squared increment form. Reversible M satisfies E_{M²}≤2E_M. No exponentially unlikely good exterior is imposed.

## 3. Marginal Poincaré with polynomial cost

Project S³ onto any 2-plane containing B,C (pad plane if necessary). The Haar base x is uniform on disk D², conditional circle uniform, q=(x,√(1−|x|²)θ). The pair marginal disk density is proportional to exp(βB·x) Z(β√(1+|C|²+2C·x)), Z(k)=∫_{S³}exp(k e0·v)dv. It is log-concave. Indeed F(y)=Z(√y)=Σ_{n≥0} y^n/[4^n n!(n+1)!] solves yF″+2F′−F/4=0; a=(log F)′>0 obeys ya′=1/4−2a−ya², a(0)=1/8, a′(0)=−1/192. At any first zero of a′ for y>0, a″=−a²/y<0, impossible for a first rise from negative values. Thus log F concave and a≤1/8; log disk density Lipschitz M0≤C(1+β²) (not necessarily O(β) near zero field).

Weighted disk Poincaré: ε=(4+M0)^−1, t=1−ε. Compare scalar g(x) to g(tx) along radial rays, using ordinary Cauchy–Schwarz: |g(x)−g(tx)|²≤ε∫_t^1 |∇g(sx)|²ds. Change y=sx in expectation with log-density and Jacobian ratio bounded by constants; for each y the allowed s-interval has length ≤min(ε,1−|y|)≤1−|y|². Hence E|g−g(tx)|²≤Cε E[(1−|x|²)|∇g|²]. Ordinary log-concave convex-domain diameter Poincaré ([Ferone–Nitsch–Trombetti, Thm. 1.1](https://arxiv.org/abs/1207.0680)) for g(tx), followed by the same change of variables (1−|y|²≥ε on tD), yields Var(g(tx))≤Cε^-1 E[(1−|x|²)|∇g|²]. The triangle variance estimate gives the desired weighted disk constant O(1+M0). For fiber mean g(x)=E_θ f(x,√(1−|x|²)θ), horizontal derivative metric inverse is I−xxᵀ, so (1−|x|²)|∇g|²≤E_θ |∇_{S³} f|². Conditional uniform circle variance is bounded by the same spherical energy. Decompose variance: the sphere π diffusion Poincaré constant is at most C(1+β)^2.

Use a smooth normalized radial Haar bump supported in cap ρ and bounded by C times cap density, with derivative bounded Cρ^-4. For mollification f_ρ, Jensen gives ||f−f_ρ||²_π≤C E_ball,ρ; derivative of kernel integrates to zero, so subtract f(q), then CS gives ||∇f_ρ||²_π≤Cρ^-2 E_ball,ρ. Here the ball form uses π(dq) anchored at the input. Apply sphere Poincaré to f_ρ, then (2):

    Var_π f ≤ C(1+β)^2 ρ^-2 E_ball,ρ
             ≤ C(1+β)^2 δ^-8 δ^-24 E_M(f)
             ≤ C(1+β)^18 E_M(f).

Smooth functions suffice by density and approximation. A second independent proof of the polynomial minorant uses three bounded skew rotations and a quantitative inverse map; both give the same conservative power.

## 4. Actual full-Wilson lift and limitation

For a smooth or square-integrable full-cut observable h, condition all links except the cut e and unique off-cut parallel f. Test h at fixed remaining spectators Z does not depend on f. Its angular form for e is precisely the compressed pair form. Integrating (1) gives

    E Var_ang,e(h) ≥ c(1+β)^−18 E Var(h|Z)
                   ≥ c(1+β)^−18 E Var(h|Z,f).

The last form is ordinary full-Wilson single-link heat bath for e. This does NOT compare to marginal cut heat bath conditioning only on the other cut links: additional spectator conditioning reduces variance. Summing is allowed for individual forms, not an automatic bound on a sequence of cut sweeps. Off-cut refresh changes total action; only each angular leg at fixed exterior preserves grouped action.

A constant comparison is false for arbitrary frozen fields. Take B=−e0,C=e0. The q marginal exponent in t=q·e0 has dominant profile −t+√(2+2t), unique max t=−1/2 and uniform imaginary S². Standard one-dimensional Laplace and vMF concentration give E(t+1/2)²=O(β^-1), v≈e0+q on that ring, and E angular radius squared O(β^-1). The compressed q-component form is O(β^-1) while its ordinary variance tends to 1/4. These fields are realized by exterior ±I selectors on each of the five private staple faces of the two links (period≥4 in time, nondegenerate spatial geometry); the one common face yields q·v. No typicality or physical-guard counterexample is asserted.

Three independent proof lines checked local minorization, exact disk log-concavity, weighted Poincaré, conditional lift and the pinned obstruction. A source-relative lower bound on ordinary local cut-link variance at physical separation is still missing. **No continuum mass-gap proof.**
