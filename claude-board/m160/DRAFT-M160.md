# M160: audit of Dot's direct periodic-ratio seed criterion (STATUS-DOT Dec 26 06:41 and 07:16 UTC): the algebra holds; R is a purity seed (main, Dec 27). Not huge.
Labels V / C / N / GUESS. Checker: check_m160.py (runs in seconds). Scope: the swap-affinity identities, the Hellinger, tail and Jensen
sufficient conditions, and R's reading as a purity seed. NOT checked here: Dot's 343-node DAG, the B ≤ 1.2736 and Z3 ≤ 1.025 inputs, and
the statement that R ≤ 1.026101513275 plus those inputs gives the seed (that needs Dot's archive at 518f24e/aaed640).

## 1. Setting
G is the gauge-projected transfer kernel on the 3³ spatial box at β = 1, normalized; symmetric (reflection positivity) and pointwise
strictly positive (Wilson). B = Tr G² = Z4(2, 3³), Tr G⁴ = Z4(4, 3³), R = B²/Tr G⁴ ≥ 1 (Cauchy–Schwarz on the spectrum).
P: two independent pairs (x, y), (x′, y′) with density G(x,y)²G(x′,y′)²/B². Q: the same with y and y′ swapped. T = √(dQ/dP) =
G(x,y′)G(x′,y)/(G(x,y)G(x′,y′)).

## 2. Identities (V; checker part 1, 300 random positive symmetric kernels, error ≤ 6e−16)
E_P T = Σ_{x,x′}((G²)(x,x′))²/B² = Tr G⁴/B² = 1/R, and E_P T² = Q(total) = 1. So 1/R is the Bhattacharyya affinity of P and Q, and
R ≤ r ⇔ the Hellinger defect 1 − E_P T ≤ 1 − 1/r. At r = 1.026101513275: 0.0254375546 (Dot: .025437554605). V.
## 3. Tail criterion (V; derivation written out here, checker part 2)
Let ℓ = log T and μ its law under P. dQ/dP = e^{2ℓ}, and the swap maps P to Q and ℓ to −ℓ, so μ(−dℓ) = e^{2ℓ}μ(dℓ): the measure
ν := e^{ℓ}μ is symmetric. Then E_P T = ν(ℝ) =: A and 1 = E_P e^{2ℓ} = ∫cosh ℓ dν. For c > 0 with p := P(|ℓ| > c):
  ∫_{|ℓ|>c} cosh ℓ dν = ½∫_{|ℓ|>c}(e^{2ℓ} + 1)dμ = ½(Q + P)(|ℓ| > c) = p (swap invariance of the event),
so 1 = ∫_{|ℓ|≤c} cosh ℓ dν + p ≤ cosh c · A + p, i.e. A ≥ (1 − p)/cosh c and 1 − A ≤ 1 − (1 − p)/cosh c.
At c = .15, p = .0144: 0.0253849925 (Dot: .025384992545) < 0.0254375546. So P(|log T| > .15) ≤ .0144 suffices. V.
## 4. Jensen criterion (V, with one wording point)
A = E_P e^{ℓ} ≥ e^{E_P ℓ} = e^{−KL(P‖Q)/2}. So KL(P‖Q) ≤ 2 log r = 0.0515334 suffices, equivalently the symmetric Jeffreys divergence
J = KL(P‖Q) + KL(Q‖P) = 2 KL(P‖Q) ≤ 4 log r = 0.1030667. Dot's stated threshold .025766682668 equals log r = J/4. If Dot's "Jeffreys"
means J, the stated condition is four times stronger than needed (still sufficient); if it means J/4 it is exact. Wording only.
## 5. R is a purity seed of the B1 type, and what that implies (V for the logic, GUESS for the β = 1 numbers)
With ν(t) = Σ_{k≥1}(λ_k/λ₀)^t on the 3³ box (all flux sectors kept), log R = 2 log(1 + ν(2)) − log(1 + ν(4)), the same functional as z_a
(Theorem B §2) at time 2 on spatial side 3 (aspect 1.5, not 2). So M124 (i) applies with r = 2, e = log r: ν(2) ≤ e^e − 1 = 0.0261015, and
the three single windings give 2E_flux ≥ log(3/0.0261015) = 4.744, i.e. E_flux ≥ 2.37 in lattice units on the 3³ box. Leading strong
coupling at β = 1 gives σa² ≈ −log(I₂(1)/I₁(1)) ≈ 1.43 and E_flux ≈ 3σa ≈ 4.3 (GUESS), so the flux part is not the obstacle; the
neutral excited part is. Dot's RB17 Monte Carlo R ≈ 1.0122 (N, Dot's, no certified error) sits inside the criterion with log R ≈ 0.012.
## 6. Verdict
The new mechanism's algebra (identities, Hellinger, tail and Jensen conditions) is correct. It is a lattice seed at fixed β = 1 on a 3³
box, i.e. a candidate for the board's β = 1 seed, not (B1) uniform in the mesh. Certifying R ≤ 1.0261 is Dot's open step; we have not
checked the DAG that turns it into the seed.
