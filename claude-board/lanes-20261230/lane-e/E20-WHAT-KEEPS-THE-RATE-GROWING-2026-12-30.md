# E20: the exact scale relation for the shear's decay rate, and a two-part form of the gap (Lane E, Dec 30)
Labels: V proved here from the listed inputs; C from a source or a physics expectation; G guess. **Not a gap proof.** Refereed once (e20/REVIEW-E20.md: Theorem 2 re-derived and holds; the statements around it corrected here).
Setting: S(t) = int e^{-tE} dmu(E) is the ordered shear correlator, mu a positive measure on (0, oo). m(t) = -S'/S, V(t) = -m'(t) = variance of E in the law e^{-tE}dmu/S, m_* = lim m(t) = inf supp mu, r(t) = t m(t), Phi(t) = t^2 V(t).

## 1. Exact relation (V, elementary)
dr/dln t = r - Phi, and **m_* = m(t0) exp( - int_{t0}^oo (Phi/r) dt/t )**.
So a gap is the same as int (Phi/r) dt/t < oo. Power law t^{-p}: Phi = r = p.
On the lattice the same holds with S(n) = int l^n dnu(l), l = e^{-E}.
Other forms, no more information: (a) Ward/scale form (C): with t^p S = F(g(1/t)), r - p = -dln F/dln t is the normalised insertion of the integrated trace of the stress tensor. (b) Coupling derivative at fixed mesh: dln S(n)/dbeta is a sum of covariances of plaquettes with the two shears. It has no sign (board row 16, X3), and turning it into a derivative in t needs the lattice scale a(beta), that is, scaling.

## 2. A law that closes by itself (V)
**Proposition 1.** Let h be continuous, 0 <= h < 1 on [r0, oo), r(t0) = r0 and Phi(t) <= r h(r) for all t >= t0. Then
  m_* >= m(t0) exp( - int_{r0}^oo h/(1-h) dr/r ).
Proof. With u = Phi/r: dln r/dln t = 1-u >= 1-h(r) > 0, so r increases, and to infinity since h is continuous and < 1. dln m/dln r = -u/(1-u) >= -h/(1-h). []
- The integral condition cannot be dropped: S = exp(-t^k), 0<k<1, has h = 1-k and no gap; S = exp(-t/ln(1+t)) has h ~ 1/ln r and no gap. Both are Laplace transforms of positive measures (t^k and t/ln(1+t) are Bernstein functions).
- The law is **stronger** than the gap: it implies one, while a gap only gives the integrated bound of section 1.
- It fails in Maxwell for lack of a start: there Phi = r = 8 (exactly for the point field, in the limit for the smeared one), so h(8) = 1.

## 3. Approximate knowledge of S alone on a finite range cannot decide (V)
S + eps e^{-E0 t} is again of the same form, changes S by at most eps on all scales and has m_* <= E0. So no approximate information about S on t <= T1, however large T1, bounds m_* from below. Any one-source relation must be assumed at all late scales, or be combined with facts from outside S.

## 4. A target below gap strength
**(DECAY)  t^8 S(t) -> 0 as t -> oo.** In terms of the rate: int (r-8) dt/t = +oo. This is for the RAW shear and in each phase separately. In Wilson terms: **n^8 R(n) -> 0**, R(n) = #64's raw ordered ratio, n = physical separation; no renormalisation constant enters. R(n) is a phase average, so it controls a single phase only along subsequences.
- **Trap:** for the registered filtered reading G_b (which behaves like S'') the matching statement is n^10 G_b(n) -> 0. n^8 G_b(n) -> 0 already holds in free Maxwell and tests nothing.
- (V) A gap implies DECAY. For positive measures the converse is false: exp(-t^k), and t^{-9}.
- (V) Free Maxwell fails it: t^8 S tends to a positive constant.
- (C) All of E14's comparators fail it if their usual infrared pictures hold: SU(2) with 2 adjoint or 10 fundamental flavours (conformal), with 2 flavours (pions), massless QED (free photons and electrons). In each case the infrared stress tensor is nonzero, so t^8 S has a positive lower limit.
- So DECAY would separate pure SU(2) from every gapless comparator on our list if pure SU(2) has it, which is not known. The sign in E19 does not separate them.
- **Caution.** For positive measures DECAY is strictly weaker than a gap. In field theory it may be equivalent to it: any phase with a nontrivial scale-invariant infrared stress tensor violates it, and we know no gapless theory that satisfies it.
- (V given H1-H5 of E1; this is E1's Theorem 2.) If S decays faster than every power, so does the correlator of every local field.

## 5. What is missing between DECAY and the gap (V given E1's H1 to H4)
Notation. T has its mean removed. eps(r) = max over components and directions of E[T theta T]^{1/2} at separation r, c(a) = sup_{r >= a} r^8 eps(r)^2 (DECAY for the shear in a phase gives c(a) -> 0 there for all components: shell by shell every component at distance r is at most a constant times the shear at r/2; derived by the referee, constant checked numerically). Fix a scale a, at least 4 times the fixed s of H4. O is a local field with zero mean supported in 0 < x_0 <= a/8, |z| <= a/8, S_O its correlator, m_O = -S_O'/S_O, X = the product of O moved to time a and its reflection.
  kappa = a^4 || e^{-aH/4} T_00(0) e^{-aH/4} ||,   D = S_O(a/2)/S_O(2a),   K = sup_n E[X theta_n X] / S_O(2a)^2,
theta_n = reflection in the plane n.z = 3a/16.
**Theorem 2.** If c(a/8) < oo then, with w = 1 - (2/pi) arcsin tanh(pi/4) = .5447,
  a m_O(2a) <= (pi/48) (kappa D)^{1-w} (4096 sqrt(K c))^w + 256 pi sqrt(K c),   c = c(a/8).
Proof. Ward identity as in E1 Step 1: -S_O'(2a) = int d^3z F(z), F(z) = <e^{-aH}psi, T_00(0,z) e^{-aH}psi>. (The window terms vanish: O(R^2 R^{-4}) at the sides, O(1/T0) at the late face.)
Far, |z| >= a/4: reflect in n.z = 3a/16, n = z/|z|. Cauchy-Schwarz gives |F| <= eps(2|z| - 3a/8) sqrt(K) S_O(2a), and 2|z| - 3a/8 >= |z|/2 >= a/8. So |F| <= 16 |z|^{-4} sqrt(K c) S_O(2a). Its integral over |z| > a/4 is 256 pi sqrt(Kc) S_O(2a)/a.
Near, |z0| < a/4: take e orthogonal to z0 and g(w) = F(z0 + w e), analytic in |Im w| < 3a/4. On |Im w| <= a/2, |g| <= kappa a^{-4} S_O(a/2). On the real rays |x| >= a/4 the far bound gives |g| <= 4096 a^{-4} sqrt(Kc) S_O(2a). The two-constant theorem in the strip minus the rays, with the harmonic measure w of the rays from 0 (E1 Step 4, r = a/4, h = a/2), bounds F(z0). The ball has volume pi a^3/48. Divide by S_O(2a)/a. []
**Corollary 3 (conditional theorem).** Assume H1 to H4, DECAY, and
**(TAME)** if there is spectrum in (0, delta) for every delta, then there are scales a_j -> oo and fields O_j as above with a_j m_{O_j}(2a_j) >= eta > 0 and kappa, D, K bounded.
Then there is a gap. Proof: otherwise Theorem 2 gives eta <= o(1). []
- **DECAY and TAME together are equivalent to the gap; given DECAY, TAME alone is.** So this splits the problem and does not shorten it. Neither is proved for SU(2). TAME says of a hypothetical gapless phase that at large scales some field looks like an ordinary field with a bounded fourth moment.
- Free Maxwell satisfies TAME (smeared bilinears of F, exact scaling) and fails DECAY.
- T has mean zero, so K may be replaced by K_c = K - 1, and TAME weakened: with c = c(a_j/8) it is enough that K_c c -> 0 and (kappa D)^{1-w} (K_c c)^{w/2} -> 0.
- (V) If kappa and D stay bounded and a m_O(2a) >= eta while c -> 0, then K_c >= const/c for every such O, the shear included. A small stress amplitude forces strongly non-Gaussian fluctuations (the usual 1/c weight of the stress tensor in a four-point function).
- Related: Rattazzi and Vichi, arXiv 1009.2725, bound the stress coefficient below in 4D conformal theories with a scalar of dimension between 1 and 2, under an assumption on the scalars in the operator product (read by machine, in part). Theorem 2 uses no conformal symmetry but needs kappa, D and K. No claim that it is new.

## 6. Status
- Sections 1 to 3 give examples: a relation equal to the gap, one stronger, and the limits of finite-range data. They do not classify all relations.
- No method for DECAY is known here. It concerns arbitrarily late scales, so it does not avoid the middle couplings.
- Open: DECAY for Wilson SU(2); TAME, in particular whether kappa stays bounded in an interacting gapless phase.
- Not checked: E1's hypotheses in the Lean source beyond E1's own reading; the comparators' infrared pictures.
