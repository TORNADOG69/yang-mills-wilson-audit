# Actual Wilson outer-shell annealed contraction of the non-Abelian wedge channel through beta=2.5

## Theorem and distinction from previous obstruction
Finite nondegenerate periodic or open 4D SU2 Wilson lattice, with a central raw link U along μ and six private parallel opposite μ-links at transverse displacement v=±e_j. All links/plaquettes in this radius-two local geometry distinct except the intended shared boundaries (e.g. periodic lengths at least 6). Choose any three distinct private leaves I. Transport all fields to common central endpoints by the fixed radial connectors. Conditional on central U and exterior of star, these leaves S_i are independent vMF with field beta(U+h_i), h_i=sum of five external transported unit staples T_ir (r=1..5). Source f=det(U,S_i,S_j,S_k) is actual gauge invariant non-Abelian alternating. Forecast g(U,h)=E[f|U, exterior]=product alpha_i det(U,h_i,h_j,h_k), alpha_i=r(beta|U+h_i|)/|U+h_i|.

Define G(U,T)=sum_{r,s,t} det(U,T_ir,T_js,T_kt)^2. Then for actual full Wilson expectation, 0<beta≤5/2,

  E |E[f|exterior]|² ≤ E g² ≤ (81/100)^3 E G < .532 E G.

This is an actual annealed, not pointwise frozen-exterior, local exterior-channel norm contraction across the entire target bounded-beta range. It does not assert a uniform inequality conditional on arbitrary frozen exterior fields (previous pointwise counterexample remains valid). It is not closed repeated propagation, and f is not the registered shear.

## True conditional outer shell geometry
Fix two distinct directions δ and ρ, transverse to μ. For each of the three selected leaves at v, choose its nonbacktracking external-staple left-layer raw transverse connectors in directions ±δ, and its nonbacktracking right-layer raw transverse connectors in directions ±ρ. Radial backtracking direction −v is excluded: it is not one of the five external staples and is a fixed central transport. Since δ≠ρ, each leaf contributes k_i=3 or 4 distinct external staples, each containing exactly ONE selected raw link. The other connectors, opposite μ-links, radial transports, central U and all six S are held fixed in this enlarged shell conditioning.

No Wilson plaquette contains two chosen raw links. Within either layer all chosen links are parallel. Starts of distinct leaves differ by two coordinate steps. Normalizing a negative connector to positive orientation shifts the start by −δ (or −ρ); a potential one-step perpendicular displacement between starts can only arise when one leaf lies on the chosen axis and its selected connector points inward to the center, which is precisely the excluded radial backtrack. Same-leaf opposite connectors lie in a collinear pair, not one plaquette. Across left and right layers the chosen links have distinct transverse directions; a square connecting μ-separated layers has its two transverse edges parallel, so no shared plaquette. Radius-two nondegeneracy excludes periodic wrap exceptions. Also the exterior staples of different leaves cannot share a raw transverse connector: their initial leaf vertices are nonadjacent; a shared connector would join those vertices or be the same outward edge at the same vertex. The δ and ρ choices cannot occur in the same staple. Hence every selected T_ir depends on only its own one selected raw link; every unselected T_ir is frozen. All chosen raw links are independent conditional vMF, each with field norm at most 6beta (six incident Wilson plaquettes). Transported staple T_ir is a left/right quaternion product of this unit quaternion or its inverse with frozen unit factors, an O4 transformation preserving vMF and field norm.

These geometry assertions have exact finite checker for all 20 selected leaf triples and six ordered distinct δ,ρ axis choices (120 cases) with explicit raw plaquette links and all thirty exterior staples. Conditional probability is the actual Wilson law, not a reference product approximation; product only emerges after this extra conditional shell.

## Uniform scalar second-moment / variance inequality
For any unit tangent w⊥U and a random transported T under vMF on S³ with parameter t≤15, let X=w·T. With r=I2/I1, lambda=r/t (lambda(0)=1/4), c=w·field unit,
 E X²=lambda+(1−4lambda)c²,
 Var X=lambda+(r'−lambda)c².
Both are affine in c². For all t∈[0,15],
 E X²≥lambda>.06 and Var X≥ .06−.07 E X².
Proof: c²=0 follows lambda>.06; c²=1 follows exactly r'+.07(1−3lambda)>.06. Check 150 rational t intervals [j/10,(j+1)/10], using lambda decreasing (ratio of positive Bessel series) and r' decreasing (r''<0 established from Riccati r'=1−3r/t−r²: near0 negative; at any zero r''=0, r'''=6(tr'−r)/t³−2r'^2<0). Rational I_n series with 50 terms plus geometric upper tails, then lower r' at upper endpoint via r upper. Exact checker PASS all intervals. At t=0 values follow continuous limits.

In each group i and unit w in U⊥, denote projected sum of deterministic staples B and random k_i staples X_a. Define d=sum deterministic projected squares +sum E X_a² = w^T B_i w, with B_i the expected tangent second-moment sum. Then d≥.06 k_i≥.18. Independence yields total variance S≥.06 k_i−.07 sum E X_a²≥.18−.07d. Cauchy on five means gives
 E[(B+sum X_a)²] = (sum means)²+S ≤5(d−S)+S ≤5.28 d−.72.
Here no averaging approximation or replacing actual conditional field; each random link may have distinct arbitrary frozen field.

Pointwise, with Y=w·h_i=w·(U+h_i), |U+h_i|≥|Y|, so since alpha(t)=beta r(t)/t decreasing in t,
 alpha_i² Y² ≤ r(beta|Y|)².
The function x↦ r(beta sqrt(x))² is increasing and concave on x≥0: derivative beta² [r(t)/t] r'(t), product of nonnegative decreasing factors. Jensen and monotonic beta≤2.5:
 E[alpha_i² Y²] ≤ r(2.5 sqrt(5.28 d−.72))².

## Exact .81 per-group matrix inequality
Bessel recursion r(t)=t/(4+t I3/I2), I3/I2=t/(6+t I4/I3), and I4/I3≤t/8 (positive series ratio). Thus r² ≤ F(x)=x(6+x/8)²/(24+3x/2)², x=t², with F increasing (its log derivative positive, numerator for derivative equivalent x²+768>0). Also r²<1. For d≥.18, exact rational interval check:
  min{1,F((25/4)(132d/25−18/25))}/d < .81.
Use intervals d∈[j/1000,(j+1)/1000], j=180,...,1234, bounding numerator at upper endpoint and denominator at lower. F increasing and x nonnegative throughout. For d≥1.235, 1/d<.81. All rational comparisons PASS. Therefore in PSD order in U⊥,
 M_i:=E[alpha_i² (P h_i)(P h_i)^T] ≤ .81 B_i,
 B_i:=E[sum_r (P T_ir)(P T_ir)^T],
 with P=orthogonal projection onto U⊥. These are expectations conditional on the true outer-shell complement. Testing every unit w proves matrix order.

## Mixed determinant contraction and actual law
Under the shell conditioning all three groups independent (frozen U fixes tangent frame). Write the mixed discriminant D(A,B,C)=E[det(X,Y,Z)^2] when independent X,Y,Z with those second moments, equivalently Levi-Civita contraction. It is separately linear and monotone in each PSD argument (difference PSD gives a nonnegative contraction, using independent real random vectors realizing arbitrary PSD second moments). Thus
 E[g²|shell complement]=D(M_i,M_j,M_k) ≤ .81³ D(B_i,B_j,B_k)=.81³ E[G|shell complement].
Integrate this inequality against the exact full Wilson law. The same g is the previous conditional forecast given U and exterior only; shell conditioning freezes S as well, but g does not depend on S. Hence integrating g² over full law is exactly the previous annealed expectation, no conditioning exchange asserted. Finally conditional Jensen E|E[f|exterior]|² ≤ E g². .81³=.531441<.532.

This result is stronger than arbitrary-frozen-background central reflection or weighted bad-set criteria: true outer-shell randomization supplies sufficient noise even with adversarial other fields, but not for each fixed external h. It is not an assertion that the old central-only ratio E_pi g²/E_pi G<1 for every h; the Wilson law has been averaged over extra exterior raw links. Boundary conditions that freeze these selected links are excluded.

Exact standalone checker: check_r7_actual_wilson_wedge_outer_shell.js (120 geometry cases, scalar intervals, .81 matrix and cube factors PASS). Independent review requested. Missing global bridge: G's oriented exterior triplets often have overlapping transport geometry, and are not automatically same private-star sources at a farther site. Need a recursively closed vector/source-weighted estimate without counting 125 channels repeatedly or losing the sign-cancellation, and a separately calibrated registered shear. No full R7 or mass gap claimed.