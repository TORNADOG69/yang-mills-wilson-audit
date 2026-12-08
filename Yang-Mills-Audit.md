# Yang–Mills: what the lattice project shows, and what the continuum proof still needs

**Scope.** This is a theorem-statement audit and an independent spectral calculation. It is not a rerun of the Monte Carlo or a verification of every strong-coupling estimate. It does not establish a new Yang–Mills mass gap.

## 1. Audit of the claims

- **Simulations:** The reported 0++ channel signal and ratio to the string tension are evidence consistent with a nonzero gap. The measured exponential is restricted to the states the chosen operators can see and to a finite set of volumes, spacings, and time separations. A signal in that channel gives neither a rigorous lower bound on its own channel gap nor a lower bound across the full spectrum. A positive gap in lattice units at fixed bare coupling is not the positive physical gap after removing the cutoff.
- **Strong coupling:** The master Lean theorem proves explicit geometry and conditional inequalities. Its stated hypotheses include analytic transport-cost bounds. In particular, it takes a lattice spectral gap, an exponential-clustering estimate, and a comparison of continuum joint spectral points with the coarse lattice spectrum as inputs. The spectral conclusions are implications from those inputs, not an independent construction of them. “No sorry” and “[the theorem] compiles” are not the same claim as “Lean verified the Wilson measure satisfies these hypotheses.”
- **The 0.354656 claim:** A separate block-Dobrushin calculation. Do not label this value as the conclusion of the Lean master theorem or claim a best published bound without checking normalization, observable class, boundary conditions, and the uniform-in-volume argument. The cited strong-coupling threshold is not a percentage of the way to a continuum proof.
- **External status:** The November review group's assessment says the October result constructs a Wightman scaling limit; it expressly excludes mass gap and uniqueness of the infinite-volume limit. Clay still lists the Millennium problem as unsolved.

Sources: [project write-up](https://github.com/Tornadoguy69/yang-mills-mass-gap-lattice/blob/main/POST.md), [master theorem and hypotheses](https://github.com/Tornadoguy69/yang-mills-mass-gap-lattice/blob/main/proofs/YangMillsComplete.lean#L5585-L5636), [spectral bridge](https://github.com/Tornadoguy69/yang-mills-mass-gap-lattice/blob/main/proofs/YMBridgeSpec.lean#L545-L601), [strong-coupling paper](https://arxiv.org/abs/2204.12737), [review group's assessment](https://github.com/yang-mills-group/YM), [Clay problem](https://www.claymath.org/millennium/yang-mills-the-maths-gap/).

## 2. An exact counterexample to a finite-time inference

Fix any integer N ≥ 0, a physical time interval r > 0, and any 0 < q < 1. There are two normalized positive spectral correlators with *identical exact* values at the times 0, r, …, Nr. One has its lowest coupled energy at least −log(q)/r. The other has a lowest coupled energy arbitrarily close to zero.

**Proof.** In transfer variables x = exp(−rE), choose N+1 distinct nodes x₀, …, xₙ in (0,q], and positive weights wᵢ summing to 1. Choose y in (q,1). Let ℓᵢ be the Lagrange interpolation polynomial which is 1 at xᵢ and 0 at the other x nodes. For sufficiently small ε > 0, all wᵢ − εℓᵢ(y) are positive. Compare the probability measures

    μ  = Σᵢ wᵢ δ_(xᵢ)
    μ' = Σᵢ (wᵢ − εℓᵢ(y)) δ_(xᵢ) + ε δ_y .

For p with degree at most N, interpolation gives p(y) = Σᵢ ℓᵢ(y)p(xᵢ), so the two integrals of p agree. In particular they agree for p(x)=xᵏ at k=0,…,N. These moments are exactly C(kr). Both measures give positive spectral correlators: one can realize each by a diagonal Hamiltonian with energies −log(x)/r and a vector with coefficients equal to the square roots of the weights. A vacuum vector at energy zero can be added orthogonally. The second model has an extra coupled energy −log(y)/r, which tends to zero as y approaches 1. ∎

**Exact arithmetic test.** The attached verifier constructs two rational measures with r=1, agreement at all seven sampled times 0,…,6, and lowest energies ≈0.693147 and ≈0.0100503. The moment equality and positivity checks are exact; only the display of energies uses floating point. This is an abstract transfer-spectrum counterexample, not a Yang–Mills counterexample.

## 3. A concrete sufficient estimate for the continuum bridge

Let H≥0 be the reconstructed Hamiltonian, in physical units. Fix r>0 and let D be a dense linear subspace of the vacuum-orthogonal Hilbert space. If on D

    ⟨v, exp(−rH)v⟩ ≤ q ⟨v,v⟩       for one fixed q < 1,

then the vacuum-orthogonal spectrum is bounded below by −log(q)/r. This is also necessary at the spectral-gap rate: the spectral theorem bounds exp(−rH) by exp(−rΔ) on this subspace. For sufficiency, boundedness extends the form inequality to the entire subspace, and the spectral theorem excludes any spectral projection where exp(−rE)>q. If H has a vacuum-orthogonal zero mode, the inequality fails, so this form also excludes an additional zero-energy vector in the chosen representation.

Equivalently, for every finite family from a dense class of positive-time test vectors, the matrix qG₀−Gᵣ must be positive semidefinite, where G₀ is their reconstructed Gram matrix and Gᵣ is the same matrix with the time-translation operator inserted. Testing more operators is useful, but one finite family gives a compression, not a guarantee for the complement. The largest exact Rayleigh quotient in a trial space is at most the full operator norm: minus its logarithm over r is an **upper** bound on the full gap, not a lower bound.

### How to make a coarse-lattice route prove that estimate

At the **same physical time r**, suppose a coarse transfer operator T_c contracts its entire excited sector by q_c < 1. Find a map J from the dense class into that excited sector such that, for every v in the class,

    ‖Jv‖² ≤ (1+η) ‖v‖²
    ⟨v, exp(−rH)v⟩ ≤ ⟨Jv,T_c Jv⟩ + ε ‖v‖² .

Then q = (1+η)q_c+ε is a certificate if it is strictly below 1. The proof is direct substitution into the continuum form test. When these estimates are proved before taking limits, the norm and shifted forms must converge on the dense class and the positive margin 1−q must survive refinement and increasing volume. In lattice units a physical time r is about r/a steps, not one fine-lattice step. This formulation isolates a measurable margin for the genuine RG step; matching a partition function or seeing an effective coupling enter a strong-coupling range does not by itself supply it.

**Next target:** Prove one such inequality for the exact blocked Wilson law, with explicit errors and coverage of a dense class of gauge-invariant positive-time observables. Start by accounting for the interactions generated by blocking and showing that the correlation comparison controls the whole relevant sector. Improving a strong-coupling constant alone does not establish this estimate.
