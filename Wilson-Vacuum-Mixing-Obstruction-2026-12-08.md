# Exact vacuum-mixing obstruction for a centered temporal Wilson plaquette

2026-12-08. This is an exact finite-volume statement for the original 4D Wilson transfer; it is not an obstruction to the mass gap itself. It sharpens the open question in [the centered cylinder note](Wilson-Cylinder-Centered-Plaquette.md).

## Claim

On a finite periodic spatial cubic lattice of side at least 3, with strictly positive temporal coupling and spatial plaquette coupling, vary the temporal coupling at one spatial link e. Normalize the transfer by its top eigenvalue for each value of the coupling. Write T for the normalized transfer, Φ for its unit vacuum, and B = d_e T for the signed derivative (the negative of the physically centered plaquette insertion). Then

    ⟨Φ,BΦ⟩ = 0,   but   BΦ ≠ 0.

In particular no finite C, even one depending on the volume and cutoff, can give |⟨f,Bf⟩| ≤ C⟨f,Hf⟩ for all form-domain vectors f, where H = −log(T)/a. The obstruction is a matrix element between the vacuum and its orthogonal complement, not a lower bound on the gap.

## Proof

Work in the gauge-invariant subspace of the product-Haar Hilbert space. Factor the unnormalized transfer as T₀ = M K M, with M the strictly positive half-spatial-action multiplier and K the product of normalized central link convolutions. Let κ be the top eigenvalue, S = K^(1/2) M, g = MΦ, and ψ = SΦ. K has a strictly positive continuous kernel and strictly positive Fourier multipliers on each link; the top vector Φ may be taken strictly positive. The central convolutions, and averaging the link e against Haar, preserve the gauge-invariant subspace. M is bounded and boundedly invertible at a fixed finite volume. Thus both S and S* are injective, and S* has dense range.

As in the cylinder note, differentiating the e factor of K gives K^(1/2) L_e K^(1/2), with L_e diagonal by the link e representation. Its eigenvalue on the trivial representation is zero; all other eigenvalues are strictly positive. The latter follows from the positive integral for h_ν = d_β log(I_ν/I₁) in that note. Although L_e can be unbounded, L_e K^(1/2) is bounded at fixed coupling because the link multipliers decay factorially while h_ν grows at most linearly in ν. Differentiation of T = T₀/κ gives

    B = κ^(-1) S*(L_e − c)S,    c = ⟨ψ,L_eψ⟩/κ.

Since ||ψ||²=κ, the vacuum expectation vanishes. Suppose BΦ=0. Injectivity of S* gives (L_e−c)ψ=0. The constant function 1 lies in ker L_e and K^(1/2)1=1, so ⟨1,ψ⟩=⟨1,MΦ⟩>0. Testing the eigenvalue equation against 1 forces c=0. The kernel of L_e consists of functions independent of link e, by Haar/Fourier decomposition. Consequently ψ is independent of e. Haar averaging in e commutes with K^(1/2); injectivity of K^(1/2) then implies that g is independent of e as well.

But T₀Φ=κΦ gives M² K g=κg. Both g and Kg would be independent of e, and Kg is strictly positive. Their quotient would force M² to be independent of e. This is false for the spatial Wilson action: setting the other spatial links to identity makes every spatial plaquette containing e contribute a factor depending on Tr(g_e); their positive coefficients add. The continuous multiplier is therefore not independent of e even almost everywhere. This contradiction proves BΦ≠0.

Finally choose f₁ in the form domain, orthogonal to Φ and with Re⟨f₁,BΦ⟩≠0 (the form domain is dense; rotate a complex phase if necessary). For f=Φ+t f₁ the centered insertion has a nonzero linear term in t, whereas ⟨f,Hf⟩ is quadratic in t. The claimed pure-energy domination is impossible. Likewise, adding a finite symmetric time buffer T^r on both sides leaves a nonzero mixed vacuum block, since T^rΦ=Φ and T^r is injective.

## What remains

The calculation rules out importing the full-space cylinder inequality with no norm error. It does **not** rule out a bound on Q B Q, with Q the projector off the vacuum, or a bound with a small norm term that separately controls the mixed block. The next question is whether the excited-sector form and the size of BΦ can be controlled uniformly in spatial volume and as the cutoff is removed. No quantitative lower bound on that mixed block and no claim of a 4D continuum gap are made. This is an analytical checkpoint, not an independently reviewed result.
