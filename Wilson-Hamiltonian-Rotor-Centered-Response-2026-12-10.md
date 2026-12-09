# Neutral response in the fixed-box SU(2) Hamiltonian limit

10 December 2026. Use a finite periodic spatial cubic graph with side lengths at least five. At fixed real $\tau$ take $\gamma=\tau/\beta$ and $\beta\to\infty$. Write $D_e=C_e/2$, $D=\sum_e D_e$, $H_\tau=D-\tau V$ and $G=H_\tau-E_0$. For a fixed $E>0$ outside the neutral spectrum of $G$ we prove in operator norm
\[
 P_{\beta,E}\to P_E,\qquad
 \beta^2P_{\beta,E}(\partial_eT)P_{\beta,E}
 \to P_E(D_e-b_e)P_E,\qquad b_e=\langle\Omega_\tau,D_e\Omega_\tau\rangle.
\]
The centered response is relatively bounded by the excitation energy on the entire neutral vacuum complement of this rotor. Below we give an explicit fixed-box constant at every $\tau$ and a volume-independent one for sufficiently small fixed $|\tau|$ on periodic cubes. No continuum energy lower bound follows.

## 1. Exact transfer and whole spectral windows

Here $P_E=\mathbf1_{(0,E]}(G)$ and $P_{\beta,E}=\mathbf1_{(0,E]}(G_\beta)$ on the neutral physical space. The concurrent fixed-box proof also obtains logarithmic norm-resolvent convergence. Section 2 below addresses the high-spin derivative on its moving bands. [Earlier fixed-box proof and its open insertion estimate](https://github.com/TORNADOG69/yang-mills-wilson-audit/blob/0d70e39aad6bde921395ef6c6f5cd8ed6d810f81/Wilson-Fixed-Box-Hamiltonian-Limit-2026-12-09.md)

Use product probability Haar on $SU(2)^n$, one variable per positive-direction spatial edge. Physical functions are invariant under vertex gauge rotations. Neutral means even under each of the three noncontractible seam flips, which multiply the links crossing the seam by the center element $-I$. Let $s_p=\operatorname{ReTr}(U_p)/2$ and $V=\sum_p s_p$, each spatial face counted once. Write $v=|\tau|N_p$ for $N_p$ faces and $M=\exp(\tau V/(2\beta))$. The product $K$ of central temporal convolutions and the spatial multiplier $M$ commute with these symmetries. Set $A=MKM$, $\kappa=\|A\|$, $T=A/\kappa$, $G_\beta=-\beta\log T$. At finite box and cutoff the transfer is compact and injective, with a strictly positive kernel on the full product. The simple positive top vector $\Phi_\beta$ is gauge invariant and neutral by uniqueness. [Pinned conventions](https://github.com/TORNADOG69/yang-mills-wilson-audit/blob/7922828d43fcbf0fe8b481a6a4860b437d1f19f7/Wilson-Centered-Link-Norm-2026-12-09.md)

To recover the single-link multiplier, integrate the normalized spin character $\sin((m+1)\theta)/[(m+1)\sin\theta]$ against $\exp(\beta\cos\theta)$ with Haar angle density $2\sin^2\theta/\pi$. The raw multiplier is $(I_m-I_{m+2})/(m+1)=2I_{m+1}/\beta$. Dividing by the trivial multiplier gives $q_m=I_{m+1}/I_1$. A spin assignment has $K$ multiplier $k=\prod_\ell q_{m_\ell}$. The unit three-sphere Laplacian $C_e$ has multiplier $m_e(m_e+2)$, where the link spin is $m_e/2$. At fixed $m$,
\[
 \beta(1-q_m)\to m(m+2)/2,\qquad
 \beta^2d_m\to m(m+2)/2,\quad d_m=\partial_\beta\log q_m .
\]
For the second limit insert the fixed-order expansion through $\beta^{-2}$ into $d_m=m/\beta+I_{m+2}/I_{m+1}-I_2/I_1$. [Bessel recurrences](https://dlmf.nist.gov/10.29) · [Large-argument expansions](https://dlmf.nist.gov/10.40)

Define $D_\beta=\beta(I-K)$. For $a>0$, $(D_\beta+a)^{-1}\to(D+a)^{-1}$ in norm. Below a maximum link label $J$ the space is finite-dimensional and fixed-spin limits suffice. On its complement the lower bounds on the two kinetic energies are $\beta(1-q_J)$ and $J(J+2)/2$, respectively. Indeed $I_{j+1}/I_j<1$ from its positive integral representation as a tilted angular mean. Take $\limsup_{\beta\to\infty}$ before $J\to\infty$ to control the resolvent tails.

Write $L_\beta=\beta(I-A)=D_\beta+B_\beta$ with $B_\beta=-\beta(M-I)KM-\beta K(M-I)$. Since $\beta(M-I)\to\tau V/2$ in norm and $K\to I$ strongly, $B_\beta\to-\tau V$ strongly with uniformly bounded norm for $\beta\ge1$ at fixed $v$. Choose $a>1+v+\sup_{\beta\ge1}\|B_\beta\|$. The limiting free resolvent is compact, so $(B_\beta+\tau V)(D+a)^{-1}\to0$ in norm by finite-rank approximation. In
\[
 (L_\beta+a)^{-1}=(D_\beta+a)^{-1}[I+B_\beta(D_\beta+a)^{-1}]^{-1}
\]
both factors now converge in norm. This proves norm-resolvent convergence to $H_\tau$ on the full product and on the reducing physical and neutral spaces. $H_\tau$ has compact resolvent. Its heat kernel is positivity improving by Feynman–Kac with bounded real potential, so its unit positive ground state $\Omega_\tau$ is unique, physical and neutral.

Uniform lower bounds and norm-resolvent convergence give $\ell_\beta=\beta(1-\kappa)\to E_0$ and norm convergence of the ground projection. For any bounded isolated cluster, both its projection and $L_\beta$ times its projection converge in norm by contour integration. For the logarithm the scalar energy map is
\[
 F_\beta(x)=-\beta\log[(1-x/\beta)/(1-\ell_\beta/\beta)] .
\]
It converges uniformly on bounded intervals to $x-E_0$ and obeys $F_\beta(x)\ge (x-\ell_\beta)/\kappa$ for $x\ge\ell_\beta$. At the accumulation point $x=\beta$ the log resolvent has value zero. Cutting at arbitrarily large thresholds off the limiting spectrum gives norm convergence of $(1+G_\beta)^{-1}$ to $(1+G)^{-1}$: below a cut use bounded-cluster calculus, above it the resolvents have uniformly small norm. Restrict to the neutral sector, cut at $E$ above the moving vacuum, and subtract its rank-one projection. Then $P_{\beta,E}\to P_E$ and $G_\beta P_{\beta,E}\to GP_E$ in norm with eventual equality of ranks. This includes empty windows and thresholds that meet a level only in a different symmetry sector.

## 2. The marked temporal derivative

Give link $e$ its own temporal coupling. Differentiate at fixed spatial coupling and fixed other temporal couplings; only then set the temporal couplings equal and substitute $\gamma=\tau/\beta$. Thus the marked insertion has no spatial multiplier derivative. With $X_\beta=\beta^2\partial_eK$ of multiplier $\beta^2 k d_{m_e}$ and $S=K^{1/2}M$,
\[
 c_{\beta,e}=\partial_e\log\kappa
 =\langle S\Phi_\beta,d_{m_e}S\Phi_\beta\rangle/\kappa,\qquad
 \beta^2\partial_eT=\kappa^{-1}MX_\beta M-\beta^2c_{\beta,e}T .
\]
Here the score inside the bracket is the diagonal link-spin operator.

Use the all-spin estimate $0\le\beta d_m\le4(-\log q_m)$ at $\beta\ge2$. Its scalar proof combines $d_m\le\min(m/\beta,m(m+2)/\beta^2)$ from the Bessel recurrence and Riccati comparison with $-\log q_m\ge m(m+2)/[2(\beta+m+1)]$, splitting at $m+1=\beta$. Since $k\le q_{m_e}$ and $-k\log k\le1-k$, it yields $0\le X_\beta\le4D_\beta$. Therefore $Z_\beta=X_\beta(1+D_\beta)^{-1}$ is uniformly bounded and converges strongly to $D_e(1+D)^{-1}$ by the fixed-spin limits and density. [Proof of the all-spin estimates](https://github.com/TORNADOG69/yang-mills-wilson-audit/blob/7922828d43fcbf0fe8b481a6a4860b437d1f19f7/Wilson-Pointwise-Transfer-Entropy-2026-12-09.md)

Let $P_\beta,P$ be a separated bounded cluster, including possibly the ground cluster. The transfer identity gives
\[
 D_\beta MP_\beta=\beta(M-M^{-1})P_\beta+M^{-1}L_\beta P_\beta
 \ \longrightarrow\ \tau VP+H_\tau P=DP
\]
in norm. Thus $(1+D_\beta)MP_\beta\to(1+D)P$ in norm, with finite-rank limit because $P$ has range in $\operatorname{Dom}D$. Multiplication by $Z_\beta$ now proves $X_\beta MP_\beta\to D_eP$ in norm. Applying this first to the ground projection yields $\beta^2c_{\beta,e}\to b_e$ since the positive unit ground vectors converge. Finally $\kappa\to1$ and $TP_\beta\to P$. We obtain even one-sided norm convergence $\beta^2(\partial_eT)P_\beta\to(D_e-b_e)P$. This establishes the claimed two-sided limit on the entire window without replacing the response by conditional slice multiplication.

For $P=P_E\ne0$, the maximum absolute generalized Rayleigh quotient is
\[
 \mathcal R_E=\| (G|_P)^{-1/2}P(D_e-b_e)P(G|_P)^{-1/2}\|.
\]
The inverses act on the range of $P$. The corresponding finite-cutoff quotient using $G_\beta$ and $\beta^2\partial_eT$ converges to this number. The inverse square roots on the excited window, extended by zero outside, converge in norm by separated-cluster calculus. Define the quotient as zero for an empty window.

## 3. Relative bound and volume dependence

Delete all four spatial plaquettes containing $e$ and write $H_\tau=D_e+H_{\rm rest}+W_e$ in the full tensor product. The rest operator acts only on the other links and $\|W_e\|\le w=4|\tau|$. Its unperturbed rest ground energy is $E_{\rm rest}=\inf\sigma(H_{\rm rest})$. A constant on $e$ tensored with a rest ground state has expectation zero for each deleted half-trace, because $e$ occurs once and its fundamental matrix entries have zero Haar integral. Hence $E_0\le E_{\rm rest}$. This full-space variational calculation gives the physical ground energy by uniqueness and symmetry. In quadratic forms,
\[
 0\le D_e\le G+wI,\qquad 0\le b_e\le w.
\]
If $\Delta_{\rm n}$ is the first positive neutral rotor energy above the vacuum, taking the two signs of the centered form gives on the entire neutral vacuum complement
\[
 |\langle f,(D_e-b_e)f\rangle|
 \le\langle f,Gf\rangle+w\|f\|^2
 \le(1+w/\Delta_{\rm n})\langle f,Gf\rangle .
\]
The additive constant is independent of box and window for every $\tau$.

**Explicit fixed-box control for every $\tau$.** The free physical kinetic energy above the vacuum is at least six. At a vertex, gauge invariance rules out a single nontrivial incident spin, so every nonempty support contains a cycle. Its length is at least four on these tori, and each occupied link costs at least $3/2$. A fundamental elementary face attains six in the neutral sector. For an interacting state $f=\Omega_\tau u$, integration by parts gives $\langle f,Gf\rangle=\frac12\int\Omega_\tau^2|\nabla u|^2$. Here $u$ has the same symmetries, and for $f\perp\Omega_\tau$ its weighted mean vanishes. Bound the weighted variance by $(\max\Omega_\tau)^2$ times the Haar variance by testing the latter's minimizing constant. Apply the free neutral Haar Poincaré inequality to $u$ and bound the gradient integral in terms of the weighted one. This gives $\Delta_{\rm n}\ge6(\min\Omega_\tau/\max\Omega_\tau)^2$. Smooth functions suffice by form closure.

At time two the heat kernel of $D_e$ differs from 1 by at most $\sum_{m\ge1}(m+1)^2 e^{-m(m+2)}<1/4$, using $|\chi_m|\le m+1$, $m(m+2)\ge3m$ and $(m+1)^2\le4^m$. Feynman–Kac bounds the interacting kernel between $e^{-2v}$ and $e^{2v}$ times the product heat kernel. Applying this to the positive ground state gives $\max\Omega_\tau/\min\Omega_\tau\le e^{4v}(5/3)^n$. Thus
\[
 \Delta_{\rm n}\ge\delta_{\rm box}=6e^{-8v}(3/5)^{2n},\qquad
 \mathcal R_E\le1+4|\tau|/\delta_{\rm box}.
\]
This explicit relative bound has no assumed spectral input and deteriorates with box size.

**Uniform estimate at small fixed $|\tau|$.** Use D. Yarotsky's Theorem 1(1) for periodic cubes. Group the three outgoing links at $x$ into one site. Their kinetic sum $t_x$ is diagonal in a product Peter–Weyl basis with unique constant ground state and on-site gap $\delta=3/2$. For $R=\{0,\hat1,\hat2,\hat3\}$, write the free block term of the rescaled Hamiltonian $(|R|/\delta)H_\tau$ as $\delta^{-1}\sum_{y\in x+R}t_y$. The block itself has a simple product ground state and gap at least one on its full local space. Its translates sum to the rescaled free Hamiltonian. The three plaquettes based at $x$ are supported on the same outgoing-link block. Their rescaled perturbation has norm at most $3|R||\tau|/\delta$. Translation invariance, infinite-dimensional on-site spaces and unbounded diagonal free terms meet the stated hypotheses. [Yarotsky, hypotheses and Theorem 1, pp. 2–3](https://arxiv.org/pdf/math-ph/0412040#page=2)

When this perturbation norm is below the theorem's positive bounded-perturbation threshold, the full rotor gap $g(\tau)>0$ can be chosen independent of the cube size, in original units after multiplying the theorem's gap by $\delta/|R|$. Restriction to the physical neutral vacuum complement retains this lower bound. Hence $\mathcal R_E\le1+4|\tau|/g(\tau)$ independently of the side and $E$. No numerical value for this small-coupling threshold is required or inferred. The convergence of transfer quotients is at fixed box and threshold; its onset can depend on $\tau$, the box, $E$ and its spectral separation.

**Failure on the full neutral space.** For $\tau\ne0$, $(D_e-b_e)\Omega_\tau\ne0$. Otherwise pairing with the constant forces $b_e=0$ by positivity. Then $\Omega_\tau$ is independent of $e$, and the ground equation forces $V$ independent of $e$ because the remaining Laplacians act on other variables and $\Omega_\tau$ is smooth and strictly positive. Setting the other links to identity contradicts this for the four incident faces. The mixed vector is neutral. Testing with $\Omega_\tau+t(D_e-b_e)\Omega_\tau$ produces a nonzero linear centered term against a quadratic excitation energy. This failure explains the vacuum projection; it is compatible with the excited-sector estimate.

## 4. Face-band check and remaining continuum step

At $\tau=0$ the energy-six eigenspace is spanned by the orthonormal elementary face characters $2s_p$. Equality in the cycle bound requires exactly four fundamental edges on a face, with a unique two-valent intertwiner at each corner. The marked operator on this entire degenerate band is diagonal, $3/2$ on the four incident faces and zero on the others. Its largest quotient on that band is $1/4$.

As an independent check, rotor perturbation at fixed box gives $D\dot\Omega_0=V$ with $\langle1,\dot\Omega_0\rangle=0$, hence $\dot\Omega_0=V/6$. The four orthogonal incident faces each have squared norm $1/4$, by Haar orthogonality, and these are the only terms contributing to $D_e^{1/2}\dot\Omega_0$. Thus $b_e(\tau)=\tau^2/24+O_{\rm box}(|\tau|^3)$. The isolated ground vector is locally analytic in the graph norm of $D$ by bounded perturbation and the eigen-equation. For the continued energy-six projection $P(\tau)$ its first variation is $\dot P=S_6(-V)P+P(-V)S_6$, where $S_6=(6-D)^{-1}$ on $P^\perp$, zero on $P$, and the right side is at $\tau=0$. Differentiating the ambient compression gives both $\dot P D_eP+P D_e\dot P$ since $\dot b_e(0)=0$. Their internal block vanishes at zero because $D_e$ preserves $P$ and $P\dot P P=0$. We make no second-order expansion of this moving compression. The vacuum coefficient agrees with the audited $\lim_{\beta\to\infty}q_1^4d_1/(1-q_1^4)^2=1/24$, established here on the rotor without interchanging Taylor remainders. [Audited face-band calculation](https://github.com/TORNADOG69/yang-mills-wilson-audit/blob/7922828d43fcbf0fe8b481a6a4860b437d1f19f7/Wilson-Neutral-Band-Spatial-Response-2026-12-09.md)

Run **python check_hamiltonian_rotor_20261210.py** with NumPy and SciPy. It enumerates all 375 faces on the side-five torus and checks the counting in the vacuum coefficient. Its numerical interacting control activates only one spatial plaquette and restricts to class characters of its holonomy. This sector is invariant for the modified action; all its states satisfy Gauss law and are center neutral. Within it $D=4D_e$ for an edge of the face, and multiplication by the half-trace maps $\chi_m$ to $(\chi_{m+1}+\chi_{m-1})/2$, with $\chi_{-1}=0$. The script exponentiates the finite section of this multiplication matrix and separately normalizes each transfer by its numerical Perron eigenvalue. At $\tau=2$ the threshold $E=20$ includes two excited levels in this sector. Cutoffs on the integer spin label of 8, 12 and 18 agree within the script's tolerances. At $\beta=4096$ the transfer quotient is 0.2629381 and the rotor quotient is 0.2637006. These numerical checks have no certified truncation error. The assertions about the homogeneous theory and its whole degenerate bands rest on the analytic projection and tail arguments.

**First unresolved step.** For unrestricted fixed $\tau$ the deletion comparison leaves $4|\tau|\|f\|^2$ to absorb uniformly with box size. The explicit fixed-box estimate and the small-$|\tau|$ rotor theorem leave that step open at large $|\tau|$. Separately, isotropic refinement has $\tau=\beta^2$ in these variables. The fixed-$\tau$ limit gives no control along that trajectory. The selected construction requires estimates on centered periodic correlators of renormalized fields at fixed physical time, first through full UV refinement at fixed suitable physical period, then along the selected IR subsequence, together with the phase-selection and dense-state spectral argument. A rotor energy in these time units gives no positive lower bound in the physical units of that construction. [Periodic-trace obstruction and construction references](https://github.com/TORNADOG69/yang-mills-wilson-audit/blob/7922828d43fcbf0fe8b481a6a4860b437d1f19f7/Wilson-Periodic-Trace-Bridge-2026-12-09.md)
