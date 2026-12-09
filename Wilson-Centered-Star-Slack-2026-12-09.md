# The centered Gauss-law comparison fails on the physical vacuum complement

Fix a finite periodic cubic spatial lattice with side lengths at least three, strictly positive coefficients for the spatial plaquettes and common temporal coupling β>0. Mark an edge e and one of its endpoints v. Denote the five other incident links by i. Write T=A/κ, A=MKM, S=K^(1/2)M, with the temporal trivial characters divided out, and Q=I−|Φ⟩⟨Φ|. Each derivative below varies just its named temporal link.

The previous star comparison gives 5Σᵢ∂ᵢA−∂ₑA≥0. For the *centered* operator and scalar

    B★ = 5Σᵢ∂ᵢT − ∂ₑT,
    c★ = 5Σᵢ∂ᵢ log κ − ∂ₑ log κ,

the exact lower edge of the generalized Rayleigh quotient is

    inf_{0≠f∈Qℋ} ⟨f,B★f⟩ / ⟨f,Tf⟩ = −c★ < 0.

Infinitely many linearly independent physical vectors attain equality. The value c★ depends on the couplings and box. For example c★≤25(1−I₂/I₁) by the individual normalized vacuum slope bounds of the [centered link note](Wilson-Centered-Link-Norm-2026-12-09.md). No lower bound uniform in spacing or volume is asserted.

## Kernel of the uncentered difference

In the physical link-spin decomposition set L★=5Σᵢd_(m_i)−d_m, where m is twice the marked spin. The singlet condition gives m≤Σ m_i. The [Gauss-law result](Wilson-Gauss-Law-Response-2026-12-09.md) gives increasing d_m, positive for m>0, and decreasing d_m/C_m for positive m, C_m=m(m+2). Its proof uses the Bessel differential equation on the whole positive β axis. These inequalities identify the kernel of L★ exactly. If m=0 equality requires all neighbors to be zero. If m>0 and some m_i≥m, the factor five gives strict inequality. In the remaining case,

    Σ C_(m_i) ≥ m²/5 + 2m > C_m/5.

Using d_(m_i)≥C_(m_i)d_m/C_m proves strictness here too. Thus L★ vanishes precisely on the sectors trivial on all six star links. All operators in this step act on gauge-invariant states. Differentiating the normalized transfer now gives the bounded sandwiched form

    B★ + c★ T = S*L★S / κ ≥ 0,
    c★ = ⟨SΦ,L★SΦ⟩ / κ.

The second identity uses the simple Perron level. It does not assume that M and the kinetic spin projections commute.

## Strictness in the vacuum and equality away from it

If c★=0, SΦ is independent of every star link, in particular of e. Haar averaging that link commutes with K^(1/2), since the average projects to its trivial spin. Injectivity of K^(1/2) then implies that g=MΦ is independent of e. So is Kg. The vacuum equation M²Kg=κg and strict positivity of Kg would make M² independent of e almost everywhere. This contradicts the actual spatial Wilson action. With the other links equal to the identity, every spatial plaquette through e contributes its positive coupling times Re Tr(Uₑ)/2 to the log weight, up to constants. Continuity gives a positive-measure contradiction as well. This argument needs a genuine spatial plaquette and is the independence argument in the [vacuum-mixing note](Wilson-Vacuum-Mixing-Obstruction-2026-12-08.md).

Now choose a plaquette disjoint from the star links, for example in a coordinate plane offset in its normal direction from v. Write u_j for the SU(2) character of its holonomy in spin j. It is a gauge-invariant loop function independent of all six links. By Peter–Weyl decomposition, on each of its four distinct links it has spin j. K^(1/2) therefore multiplies u_j by a positive scalar. The distinct characters are linearly independent, since fixing the other links on this plaquette leaves one free Haar variable. At fixed box M is boundedly invertible. Thus every vector f in the algebraic span of M⁻¹u_j obeys (B★+c★T)f=0. One linear condition ⟨Φ,f⟩=0 leaves an infinite-dimensional space. Since T is injective the denominator of the quotient stays positive. This proves the claimed edge.

Projecting off the vacuum alone therefore cannot transport the star order through Perron subtraction. Because T is compact and injective, the sector H≤E has finite rank for every finite E at fixed box. Imposing orthogonality to it still leaves equality witnesses. Conversely an equality witness in Q can be approximated in norm by its projections to 0<H≤E as E→∞. Boundedness of B★ and strict negativity of its form on the witness then give a negative projected form for **some** finite E in that box. This last argument supplies no prescribed physical E or bound on its growth in a scaling family.

On the exact 1+1D circle a degree-two Gauss constraint equates the kinetic labels on the two incident links. The degree-two comparison has factor one, and its difference is identically zero. The three-state counterexample has no star of physical Wilson links. Here the strict negative edge arises within the four-dimensional lattice theory itself. Its eigenvalue implications are limited to the stated form quotient. The remaining low-energy question and the next conditional-slice calculation are in the [centered link note](Wilson-Centered-Link-Norm-2026-12-09.md).
