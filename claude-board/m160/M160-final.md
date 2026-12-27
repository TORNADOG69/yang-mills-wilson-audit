# M160: audit of Dot's direct periodic-ratio seed criterion (STATUS-DOT Dec 26 06:41 and 07:16 UTC): the algebra holds; R is a purity seed (main, Dec 27). Not huge.
Review: REVIEW-M160.md (fresh adversarial referee, HOLDS WITH FIXES, applied: symmetry argument, sharp flux floor, conditional wording, unsupported flux-share sentence dropped).
Labels V / C / N / GUESS. Checker: check_m160.py (runs in seconds). Scope: the swap-affinity identities, the Hellinger, tail and Jensen
sufficient conditions, and R's reading as a purity seed. NOT checked here: Dot's 343-node DAG, the B ≤ 1.2736 and Z3 ≤ 1.025 inputs, and
the statement that R ≤ 1.026101513275 plus those inputs gives the seed (that needs Dot's archive at 518f24e/aaed640), the 07:16 B/R trade-off
(R ≤ 1.0259 with B ≤ 1.2890), and whether Dot's G is exactly the kernel defined in §1.

## 1. Setting
G is the gauge-projected temporal-gauge transfer kernel on the 3³ spatial box at β = 1, against product Haar measure on SU(2)^81, with
P_G averaging over periodic gauge transformations only (centre maps kept as a global symmetry). Symmetry (V): Re Tr(UU′†) = Re Tr(U′U†),
the kernel is invariant under a common gauge transformation of both arguments, and Haar measure is invariant under g → g⁻¹. (Reflection
positivity gives G ≥ 0 as an operator, not symmetry.) Pointwise positivity survives projection (an average of a strictly positive
function), so G ≥ min > 0 and no ratio below divides by zero. Normalization (Dot): B = Z4(2, 3³)/Z3(3³)²; R does not depend on it.
R = (Tr G²)²/Tr G⁴ ≥ 1 because Σλ⁴ ≤ (Σλ²)² for the nonnegative spectrum.
P: two independent pairs (x, y), (x′, y′) with density G(x,y)²G(x′,y′)²/B². Q: the same with y and y′ swapped. T = √(dQ/dP) =
G(x,y′)G(x′,y)/(G(x,y)G(x′,y′)).

## 2. Identities (V; checker part 1, 300 random positive symmetric kernels, error ≤ 6e−16)
E_P T = Σ_{x,x′}((G²)(x,x′))²/B² = Tr G⁴/B² = 1/R, and E_P T² = Q(total) = 1. Both the normalization of P and this identity use G = Gᵀ (a non-symmetric 4 × 4 example gives 0.764 against 1.216); for the integral
kernel they follow by Fubini. So 1/R is the Bhattacharyya affinity of P and Q, and
R ≤ r ⇔ the Hellinger defect 1 − E_P T ≤ 1 − 1/r. At r = 1.026101513275: 0.0254375546 (Dot: .025437554605). V.
## 3. Tail criterion (V; derivation written out here, checker part 2)
Let ℓ = log T and μ its law under P. dQ/dP = e^{2ℓ}, and the swap maps P to Q and ℓ to −ℓ, so μ(−dℓ) = e^{2ℓ}μ(dℓ): the measure
ν := e^{ℓ}μ is symmetric. Then E_P T = ν(ℝ) =: A and 1 = E_P e^{2ℓ} = ∫cosh ℓ dν. For c > 0 with p := P(|ℓ| > c):
  ∫_{|ℓ|>c} cosh ℓ dν = ½∫_{|ℓ|>c}(e^{2ℓ} + 1)dμ = ½(Q + P)(|ℓ| > c) = p (swap invariance of the event),
so 1 = ∫_{|ℓ|≤c} cosh ℓ dν + p ≤ cosh c · A + p, i.e. A ≥ (1 − p)/cosh c and 1 − A ≤ 1 − (1 − p)/cosh c.
At c = .15, p = .0144: 0.0253849925 (Dot: .025384992545) < 0.0254375546 (margin 5.3e−5). So P(|log T| > .15) ≤ .0144 suffices. V.
## 4. Jensen criterion (V, with one wording point)
A = E_P e^{ℓ} ≥ e^{E_P ℓ} = e^{−KL(P‖Q)/2}. So KL(P‖Q) ≤ 2 log r = 0.0515334 suffices, equivalently the symmetric Jeffreys divergence
J = KL(P‖Q) + KL(Q‖P) = 2 KL(P‖Q) ≤ 4 log r = 0.1030667. Dot's stated threshold .025766682668 equals log r. So Dot's quantity must be E_P[−log T] = KL(P‖Q)/2: if "Jeffreys" means
J it is 4× stricter than needed, if it means KL(P‖Q) it is 2× stricter; still sufficient either way. Wording only.
## 5. R is a purity seed, and the flux floor it would force (V conditional on R ≤ r; GUESS for β = 1 numbers)
With ν(t) = Σ_{k≥1}(λ_k/λ₀)^t on the 3³ box, log R = 2 log(1 + ν(2)) − log(1 + ν(4)): the form 2 log Z(S × n) − log Z(S × 2n) of Theorem B's
z_a, at time 2 on spatial side 3. Since ν(4) ≤ ν(2)², R ≤ 1.026101513275 forces ν(2) ≤ 0.0130530 (sharp; this matches Dot's h2 values,
so Dot's h2 is this ν(2)). All flux sectors are in the trace (P_G averages only over periodic gauge transformations), and the three
single windings are degenerate by cubic symmetry, so M124 (i) gives 3e^{−2aE₁} ≤ ν(2) and, IF R ≤ r, aE₁ ≥ log(3/0.0130530)/2 = 2.72.
Strong coupling: u = I₂(1)/I₁(1) = 0.240194 for the action (β/2)Re Tr U, so σa² ≈ −log u = 1.426 and aE₁ ≈ 3σa² ≈ 4.28 (GUESS, leading
order). We do not apportion ν(2) between flux and neutral parts: leading order predicts ν(2) ≈ 1.5e−3, while Dot's Monte Carlo
log R ≈ 0.0121 forces ν(2) ≥ 0.006, so the expansion is off by at least 4×; and Dot's charged HS floor F = .006352 (07:16) would, if
"charged" means the nonzero centre sectors, put the flux share near 40%. Dot's Monte Carlo: R ≈ 1.0122 (RB17) and a second estimate
1.01762 ± .00286, quadrature spread .0026 (N, Dot's, no certified error); all sit inside 1.0261.
## 6. Verdict
The new mechanism's algebra (identities, Hellinger, tail and Jensen conditions) is correct. It is a lattice seed at fixed β = 1 on a 3³
box, i.e. a candidate for the board's β = 1 seed, not (B1) uniform in the mesh. Certifying R ≤ 1.0261 is Dot's open step; we have not
checked the DAG that turns it into the seed.
