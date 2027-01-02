# D. Migdal-Kadanoff (MK) cousin: mechanism, monotone quantity, proof, failing step

Runs: D-mk.py (100-digit engine), D-run.py/.out, D-var.py/.out, D-starts.py/.out. Labels: PROVED (argument written here, not independently reviewed), NUMERIC, EXPECTED.
No novelty claimed. Convergence is the title result of Mueller-Schiemann, "Convergence of Migdal-Kadanoff iterations: a simple and general proof" (Lett. Math. Phys.); Ito has "Permanent quark confinement in 4D hierarchical lattice gauge theories of MK type"; a "Continuum limit of a hierarchical SU(2) lattice gauge theory in 4 dimensions" also exists. Only titles/search entries were seen, papers not read; the proof below may be the same as theirs.

## 1. Drop per doubling (b=2)
Weak coupling, heat kernel p_t on SU(2) = S^3: near 1, p_t ~ (th/sin th) exp(-th^2/4t). Tile: t -> 4t. Fourth power: (th/sin th)^4 exp(-th^2/4t) = p_t (th/sin th)^3, and (th/sin th)^3 = exp(th^2/2+...). With beta th^2/2 in the exponent, beta drops by exactly 1 + O(1/beta).
- General b, d=4: (b^2-1)/3. As b->1 this is (2/3) log b, against the true (11/(3 pi^2)) log b = .3715 log b. At b=2: 1 against .2575 (MK runs 3.9 times too fast).
- O(N), d=2, b=2: (N-2)/6. O(3): .1667 against the true log2/(2 pi) = .1103. O(2), U(1): 0 to all orders.
NUMERIC: SU(2) from beta=20: drop 1.01 to 1.03 per step down to beta 10, 1.16 near 4.6, 19 steps to c_1/2<.1. O(3): drop .171 at K~12, 64 steps. U(1) d=4, beta 4: 2.1e-4 per step (images e^{-c beta} only). O(2) beta 4: 2e-8; beta 2: 5e-3.

## 2. Monotone quantity
K(f) = sup over g and unit v of -(d/ds)^2 log f(exp(sv)g), the worst concavity of log f. Wilson/Heisenberg: K = beta.

Lemma (PROVED, any compact G, biinvariant metric): K(f*g) <= K1 K2/(K1+K2).
  Shift x_s = exp(sv)x and the integration variable y_s = exp(sav)y (Haar invariant). Then y_s^{-1}x_s = y^{-1}exp(s(1-a)v)x. The log of the integrand h has h'' >= -(K1 a^2 + K2 (1-a)^2). Since (log int e^h)'' = E h'' + Var h', optimising a gives the claim.
So tiling by b^2 gives K/b^2, bond moving multiplies K by b^{d-2}: **K(Tf) <= b^{d-4} K(f)**. Spins: b^{d-2} (zonal kernels lifted to SO(N)). Critical dimension is exactly where the bound is 1.
Exact form at d=4: K(Tf) <= K(f) - b^2 Var(h'), h' = sum of <grad log f(u_i), v_i>/b^2, v_i = v carried along the chain by Ad.

Mechanism. In a flat abelian group the v_i are all equal and a Gaussian has h' constant, so Var = 0 and K is marginal. In SU(2) the frames rotate by ~beta^{-1/2} along the chain while grad log f ~ beta^{1/2}, so Var is O(1) at every beta: that is the constant drop.

NUMERIC:
- SU(2) drop of K per step while K>1: >= 1.007 from Wilson beta = 4,8,...,30; >= .93 over 20 random four-harmonic starts. O(3): .171 to .30 while K>.5.
- Twin: U(1) 2.1e-4, O(2) 2e-8. So weak monotonicity holds for the twin; the UNIFORM drop is what fails for it.
- Lemma on 36 random pairs: ratio to bound <= .754 (SU2), .947 (U1), .690 (O3).
- c_1/2 is NOT a good quantity: it rises at first for U(1) (beta 4), O(2) (beta 2, 4), and for some random SU(2) starts. T = min_n -log c_n/(n^2-1) decreased 1/(2T) in every printed run, but proving it needs a Griffiths-type inequality for class functions after normalisation, which I do not have.

## 3. Proof of the whole trajectory (PROVED, qualitative; no computer needed)
Let f>0 be a class function with K(f)<infinity, d=4.
1. K=0 iff f constant (log f convex along closed geodesics and bounded).
2. Strict: if K(f^{*4}) = K/4 is attained at (x,v), then Var h'=0 and every h'' is extremal, so -(d/ds)^2 log f(exp(sv)u) = K for every u. A bounded function on a line cannot have constant second derivative -K unless K=0. So K(Tf)<K(f) for nonconstant f.
3. Compact: at a maximum of f, log f >= max - K diam^2/2, so osc log f is bounded by K0; f^{*4} of Lipschitz f is bounded in C^{3,1}. The orbit after one step is precompact in C^2, where K and T are continuous.
4. K decreases along the orbit to k. Every limit point f* has K(T^m f*) = k for all m, so by 2, k=0. Hence T^n f -> 1. Steps needed are bounded uniformly on {K<=K0} by compactness.
5. Strong end: e = ||f-1||_2 gives sup|f^{*4}-1| <= e^4/4 = D (as |c_n|<=e/2 for n>=2), so ||Tf-1|| <= ((1+D)/(1-D))^4 - 1, which is < e for e <= .7. Numerically .35 -> .007 -> 1e-9.
This proves it for U(1), O(2) and SU(2) alike.

Quantitative version (drop >= const for all beta), NOT proved: needs a lower bound Var(h') >= const at the sup point for K >= K_w. Spread is free (log f >= max - K d^2/2), so an explicit estimate looks feasible; EXPECTED. Numerically there is no bad middle: drop >= 1 for all K>1, basin e<=.7 entered at step 2, 6, 10, 14, 18, 28 for beta 4, 8, 12, 16, 20, 30. If the estimate held for beta_w = 8, interval arithmetic would cover about 6 steps with some 40 coefficients, on a compact set of f, not one orbit. A finite computation, but for the rate only.

## 4. What is exact on the real lattice
- Tiling: exact identity when the integrated links lie only in the tiled plaquettes: d=2 lattice, or d=4 after bond moving. T itself is exact on the diamond-type hierarchical lattice.
- Pointwise power: exact for plaquettes sharing the same boundary.
- Bond moving: NOT an identity. The moved action has zero mean by translation invariance, so Jensen gives only Z_lattice <= Z_moved. No bound follows for Wilson loops, a mass, or vortex free-energy ratios (ratios of Z need both directions). Tomboulis tried to close this; Ito-Seiler (arXiv 0711.4930, 0803.3019) dispute it.
- It cannot be harmless. Steps 1-5 hold verbatim for U(1) d=4 and O(2) d=2, where they predict strong coupling at every beta. The real models have a Coulomb phase (Guth; Froehlich-Spencer) and a Kosterlitz-Thouless phase. So convergence under MK implies nothing about the lattice; any usable comparison theorem must use the uniform nonabelian drop, not convergence.
- Where the K argument breaks on the lattice: in one chain a shift can be spread evenly. With links shared by many plaquettes, each plaquette sees shifts rotated by different Ad(U); their sum need not be small, so E h'' gets worse while Var h' helps. In the abelian case the frames agree and the classical bound survives exactly. The open step is showing Var beats the frame cost uniformly in beta (EXPECTED to be the 12 - 1 split of 11, paramagnetic against diamagnetic; heuristic only).
