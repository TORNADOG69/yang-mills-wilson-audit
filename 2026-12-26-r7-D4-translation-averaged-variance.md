# D4 actual plaquette covariance: translation-averaged moments and full frame cap

**Owner analytic argument and exact arithmetic, needs independent review.** Retained E4=.000751942676, candidate .000734908348 (gain .000017034328). Fixed actual beta1 three-cube only. Uses the already audited precursor δ=.006558800002, h3=.000079598422, and existing endpoint cap n=.062200841354. No changes to other D4 crosses.

## Method and exact controls

Use a fixed spatial 2D slice of 3×3 torus, spatial reference normalized u=√μ, physical neutral vacuum ψ, ||ψ−u||≤δ. The finite 3D measure in this slice is the normalized positive spectral mixture of vacuum and excited vectors, with total normalized excited trace h3. All nine spatial plaquette marks have the same distribution by translations, even for the finite mixture (the positive transfer vacuum unique and invariant; no assumption of spatial independence in Wilson law). Let m=2r1 be the independent open single plaquette mean, X=χ1−m and Y=X². Denote true open V=E_open X², W=E_open(Y−V)². Positive character expansion and certified Bessel brackets bound V both ways and W above by the same inputs in the published D4 scalar fourth-moment checker 2026-12-25-r7-odd3-sharp-ground-low-conditional-propagation.md.

The earlier connected-complement reference density bound gives |ratio−1|≤e_k with e_k=2ε_k/(1−ε_k), ε_k≤∑_(n≥1)(n+1)² (.25)^{n(9−k)} when the k selected 2D face complement is connected. In particular, pairwise independent under open law and relative-density error:
- |E_mu avg(Y−V)| ≤ e1 sqrt(W).
- E_mu [avg(Y−V)]² ≤ W[(1+e1)+8e2]/9, expanding all 81 ordered pairs with 9 coincident and 72 distinct. The independent open off-diagonal products have mean zero and absolute mean ≤W. No Gibbs independence asserted.
- E_mu [avg X]² similarly ≤V[(1+e1)+8e2]/9, reference mean absolute ≤e1 sqrt(V).

For a bounded real mark F centered about a reference constant, write ψ=u+e. Difference of vacuum and reference expectations bounded by 2δ sqrt(E_mu F²)+δ²||F||∞. Including positive excited mixture adds h3||F||∞ (safe since normalized denominator≥1, applying to F directly). Use ||avg(Y−V)||∞≤(2+m)² and ||avg X||∞≤2+m. Translation average now reduces the large vacuum-error term by approx √9 without independence. Actual plaquette variance ≤E_actual avg X², yielding .892333240209; actual mean offset |E_actual X|≤.004545277899. Lower variance ≥V_lower−error_upper−mean_offset²=.881450295840... (directed low rounding), so actual diagonal contribution alone >.000697140079 as kinetic r1>.24019. Absolute maximum improvement available in E4 from any method <.000054803.

For a nonzero displacement d in 3×3, use F_d=(1/9)∑_u X_u X_(u+d). Under independent open variables E F_d=0. Reference |E F_d|≤e2 V (all pairs distinct). For E F_d², exact geometry:
- 9 ordered identical pairs with union2; upper (1+e2)V².
- 18 ordered pairs sharing a single site with union3; open mean of product zero, absolute expectation ≤V² by independence and Cauchy, connected complement; upper e3 V².
- 54 ordered pairs with union4; open mean0, absolute mean ≤V². For axial d all complement connected; for diagonal d 36 connected and 18 disconnected. Connected upper e4 V²; disconnected fallback Cauchy of each original two-face product square reference expectation ≤(1+e2)V². Geometry verified for all eight nonzero d by verify_translation_four_face_geometry.py.
Thus E_mu F_d²≤V²[(9+z)(1+e2)+18e3+(54−z)e4]/81 with z=0 axial and z=18 diagonal. Applying vacuum and thermal estimate as above, plus squared actual mean offset, gives actual covariance magnitudes .005185053601 axial, .007966355542 diagonal. Every displacement belongs to a class (four each) and same-plane weighted raw HS² upper is 9 diag²+36 ax²+36 di²=7.169580017878.

## Full-frame replacement

In the earlier audited D4 grouped assembly only replace same-plane HS, vacuum variance/column operator by consequences of actual finite Gram. If Y_i=(χ_i−actual μ)ψ, its Gram is dominated in PSD order by (1+h3) times the actual centered single-plane covariance Gram: actual Gram is normalized positive mixture, includes the vacuum term, all additional terms PSD. Compression by Qψ needed for endpoint columns can only decrease. Therefore ||Y_i||²≤(1+h3) diag, and ||Y||op≤sqrt((1+h3)(diag+4ax+4di))=.972118353096. This replaces previous Bop+Dhs triangle. For centered sup FN use 2+2r1_hi+mean_offset. Retain existing endpoint n bound and all group-counts, unchanged parallel/endpoint/thermal formulas. The exact output E4=.0007349083479446961, upward 10^-12 upper .000734908348. Existing E4 is .000751942676, so gain .000017034328 only (2.27%). Any later cross using E4 by PSD could be recomputed safely, but this is not a reduction of C46 or C48 direct bounds; neither was modified.

Reproduce:
- node avg1.js (adapted first published checker: mean, variance, per-displacement moments, directed floor)
- python verify_translation_four_face_geometry.py
- node avg_assembly.js (old assembly with specified stronger frame inputs).
No finite seed/full lattice claim.
