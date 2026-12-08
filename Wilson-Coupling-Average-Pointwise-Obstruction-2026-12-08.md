# Why the weak-coupling average need not bound the physical point

2026-12-08. This is a two-state transfer example, not a Wilson lattice counterexample. It satisfies the operator order and tail estimate used in [the weak-coupling note](Wilson-Weak-Coupling-Susceptibility-Tail-2026-12-08.md), yet permits an arbitrarily high susceptibility at a prescribed coupling. Thus those ingredients alone cannot replace a pointwise Wilson estimate.

Let c(β)=2 I₁(β)/β, r=(log c)′=I₂/I₁, and fix β₀>0. Define s(β)=β−β₀−log(c(β)/c(β₀)), so s′=1−r>0 and s(β₀)=0. For 0<ε<1/2 set

    A(β) = c(β) M(s),
    M(s) = [[ exp(s/4),     ε exp(s/2) ],
            [ ε exp(s/2),   exp(3s/4) ]].

The entries are strictly positive. The determinants of M and dM/ds are (1−ε²) exp(s) and (3/16−ε²/4) exp(s), respectively, and their diagonal entries are positive. Thus A is positive definite and A′ ≥ r A in quadratic-form order. Every entry has a logarithmic derivative g = r + α(1−r), where α is 1/4, 1/2 or 3/4. Hence r≤g≤1 and g′=(1−α)r′≥0.

Write κ for the Perron eigenvalue, ψ for its normalized eigenvector, T=A/κ, Q=I−|ψ⟩⟨ψ|, b=QA′ψ/κ, and S=⟨b,(I−T|Q)⁻¹b⟩. Differentiating the simple Perron eigenpair gives J′=⟨ψ,A″ψ⟩/κ−J²+2S for J=(log κ)′. With weights ψᵢ Aᵢⱼ ψⱼ/κ summing to one, the first two terms are Var(g)+E[g′]≥0. Also r≤J≤1 by the same weights. Thus integrating yields exactly the same bound ∫_B^∞ S ≤ [1−r(B)]/2 for every B>0.

At β₀ the normalized Perron and other eigenvectors are (1,1)/√2 and (1,−1)/√2. Their unnormalized eigenvalues are c(β₀)(1+ε) and c(β₀)(1−ε), so 1−T|Q=2ε/(1+ε). In their basis the sole mixing amplitude has magnitude (1−r(β₀))/[4(1+ε)]: the common derivative rA has zero mixing, and the diagonal entries of M′(0) differ by 1/2. Therefore

    S(β₀) = [1−r(β₀)]² / [32 ε (1+ε)].

This diverges as ε→0 at any chosen β₀, despite all the tail bounds. At that point the toy has an increasingly small transfer gap; this is not a fixed-gap counterexample. Nor does it have the exact Wilson character expansion, locality, or gauge constraints. It rules out inferring the pointwise bound solely from the operator order, bounded monotone entry scores, and the averaged estimate. The remaining task is to use genuinely Wilson-specific information to control the width or height of possible susceptibility peaks along the physical coupling trajectory. No continuum mass gap follows.
