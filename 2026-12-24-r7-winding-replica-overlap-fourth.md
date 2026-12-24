# Winding replica overlap fourth moment (all straight 4-loops)

Status: conditional on same archived 3D spectral/overlap estimates; no global density sup. This supports X10's combined PW/WW scalar recoupling without double counting. Strict disconnected geometry: 7680 plaquette×winding pairs (160 plaquettes per winding, 40 windings per plaquette), 360 same-axis winding pairs, 576 distinct-axis winding pairs.

For each winding axis a, 16 straight winding characters h_i, mean zero by center. Define S_a=Σ_i h_i(X)h_i(Y) on two independent actual 3D replicas. Choose any transverse axis as time, so 4 h_i per one of 4 slices. D is multiplication by overlap of 4 spatial winding chars on pair-transfer Hilbert space, ||D||≤16. R2=R⊗R normalized, Ψ=ψ⊗ψ, excited spectral ≤r<.03, h'_4=(1+h4)^2−1<.000001421.

## Reference same-slice moments
On 2D 4×4 reference for four winding loops along one axis, transfer transverse direction acts on class holonomy character basis with eigenvalues T_n=r_n(1)^4. Multiplication H=χ₁ has matrix H_{ij}=1 if |i−j|=1, else0. For multiplicities m_0,...,m_3, sum m=k, moment of four winding row chars = Tr(∏_{j=0}^3 H^{m_j}T)/Tr T^4. All matrix entries nonnegative. Replica overlap reference kth moment equals Σ_{m tuple sumk} k!/(∏ m_j!) times this moment squared. For k=2,4 compute using indices n=0..12, truncate H to this block and use upper Bessel r_n (r1=.24019373,r2=.03922511,r3=.00484310,r4=.00048034,r5=.000039792,r6=.000002830; n≥7 use .25^n). Denominator≥1. This finite expression contains all trace terms with transfer indices≤8 exactly; any path internal to H^m stays≤12, since total m≤4. Remainder with some transfer n≥9 ≤4·2^4Σ_{n≥9}(.25)^{4n}<2e−20 per moment, via projection and trace norm with other T op≤1. Direct finite matrix recurrence gives reference M2<4.001,M4<52.003 (computed 4.0000886364 and52.0025955114). All constants decimal rationals; exact BigInt replay below.
Since ||Ψ−u⊗u||²=2(1−|⟨ψ,u⟩|²)<.00126, norm<.0355, compare DΨ,D²Ψ with reference:
 β2=||DΨ||² <(√4.001+16·.0355)^2<6.60;
 β4=||D²Ψ||² <(√52.003+256·.0355)^2<266.
β1=β3=0 by flipping winding center in one replica. ||D³Ψ||≤16√266.

## Four-slice temporal expansion for one axis
Eμ×μ S_a^4 = normalized trace sum with D insertions on 4 slices. All blank R2 transfers between distinct slice insertions have length≥1, sum4. Split P=|Ψ><Ψ|,Q. Let b2=6.6,b4=266,g1=√b2,g2=√b4,g3=16g2,e=16^4 h'_4. Thermal all-Q term always ≤e by Schatten Hölder over blank lengths. Pattern:
* [4] 4 times, sum≤4(b4+e).
* [3,1] 32 adjacent contributions, 16 opposite; P-P zero; mixed ≤(r+r³)g3g1 or2r²g3g1. Add e.
* [2,2] 24 adjacent,12 opposite; P-P≤b2², mixed ≤(r+r³)b4 or2r²b4. Add e.
* [2,1,1] 144 contributions, blank lengths {1,1,2}. All P zero. Only one Q term connecting both singleton D nonzero (others have isolated D zero): ≤r b2². Two Q terms with sole P: one chain endpoints D,D and middle D², norm≤r² b2·16²; two chains endpoints D²,D and middle D, each ≤r²g2g1·16. Add e. 
* [1^4] 24 terms, blanks1 each. At most 2 two-Q matchings nonzero, ≤2(r b2)^2. Four three-Q chains ≤4 b2·16² r³. Add e. 
Numerical sum using r=.03,h'_4=.000001421 is <4105 (4104.0871), use E S_a^4<4110.
Each S_a changes sign under independent winding center flip along axis a in either replica; other S_b invariant. Thus odd multiplicity per axis vanishes exactly and E(S_1+S_2+S_3)^4=Σ E S_a^4+6Σ_{a<b}E S_a² S_b²≤21·4110=86310 by Cauchy Schwarz. For plaquette centered overlap S_P center invariant and winding cross, E S_P² (Σ S_a)^2=Σ_a E S_P² S_a²≤3√(440438·4110), using previously proved actual plaquette fourth moment. This improves unconstrained Minkowski.

## Exact rational reference check
Use common scale 10^30 and upward-rounded multiplication. Build H 13x13 adjacency |i−j|=1, H^m m0..4. r upper decimals above (n≥7 use .25^n); T diagonal r^4 rounded upward. For m sum k, multiply H^{m_j}T four times, trace, add error 2e−20 as upward rational; square and multiply multinomial. For k2 assert sum<4.001, k4<52.003. This is entirely finite nonnegative matrix arithmetic, no cancellation or floating extrapolation. No isotropic seed claim.

Independent reference matrix replay PASS: M2<4.001, M4<52.003. No new physical result.

