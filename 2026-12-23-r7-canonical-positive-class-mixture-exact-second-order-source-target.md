# Canonical positive class mixture: exact second-order source-relative interpolation target

23 December 2026. No claim actual effective action is this mixture or the required quartic source estimates hold. This removes the common linear coupling drift exactly, at the level of the actual finite Wilson-like class law rather than a Gaussian benchmark.

## 1. Fix the canonical scalar coupling

Fix canonical βbar>0, p∈[0,1] and relative width ε≥0. Set β=βbar/(1+pε), t=ε/(1+pε), x=βbar E_p. The independent positive annealed plaquette weight is exactly
  W_ε(E)=e^(−x) [(1−p)e^(tp x)+p e^(−t(1−p)x)]
           = exp(−x+K(t,x)),
  K(t,x)=log E_{h∼Bern(p)} exp[−t x(h−p)].
Let S_ε=Σ_p (x−K(t,x)). K(0,x)=K_t(0,x)=0, K_tt(t,x)=x² Var_{t,x}(h)∈[0,x²/4]. Hence 0≤K(t,x)≤t²x²/8 globally, and with t′=(1+pε)^−2,
  ∂_ε S_ε=−ε Σ_p U_{ε,p},
  U_{ε,p}= (t′/ε) K_t(t,x_p) ∈[0,x_p²/4].
At ε=0 define U_{0,p}=p(1−p) x_p² by continuity (Bernoulli variance). This scalar extraction shows first-order variation is EXACTLY zero at ε=0 on the canonical coupling curve, for arbitrary volume, without a Taylor approximation of the extensive action. The full perturbation is quadratic in relative width but may be extensive. The already proved positive mixture deficit MGF bounds all fixed local moments of U_{ε,p}; it does not establish a spatially summable source-marked correlation.

## 2. Exact normalized correlation-ratio derivative

Let P be the same real bounded actual source at fixed canonical βbar and same period/cutoff. Let V_n,V_f be fixed actual near/far observations (raw cuts, or a fixed stochastic kernel independent of ε with its own variables). Under μ_ε∝exp(−S_ε), write F_s=E_ε[P−E_εP|V_s], N_s²=E_ε F_s²>0. Define square-marked law dμ_{s,ε}=F_s² dμ_ε/N_s². Exact differentiation of conditional and marginal means gives
 d_ε log(N_f²/N_n²)
 = ε [2 E F_f Cov(P,U_ε|V_f)/N_f²
          −2 E F_n Cov(P,U_ε|V_n)/N_n²
          +E_{μ_f,ε}U_ε−E_{μ_n,ε}U_ε],
where U_ε=Σ_p U_{ε,p}. The ordinary extensive thermal action cancels exactly. A uniform bound on the bracket C independent of volume, periods and cutoff yields
  |log R_ε−log R_0|≤Cε²/2.
Only the *difference* of signed near/far contacts and square-marked expectations needs to be bounded. It is stronger than per-site quartic moment bounds and weaker than requiring both extensive mark shifts separately uniformly bounded. This supplies a summable defect target for ε_j~1/β_j along the conditional running-coupling ladder; no actual bound on the bracket is proved here.

If P_ε or the observation kernel changes, their explicit source/likelihood derivatives must be added and common scalar source factors may cancel; the present identity only applies to fixed source/observations or an actual common lifted law with unchanged kernel. The registered curve and coupling matching must be checked, not inferred from this algebra.

## 3. Why this could matter and limits

The homogeneous class mixture with small running width is a concrete accepted positive family for the natural-scale microscopic joint tail (prior note, scope). The new exact canonical derivative targets the real residual class perturbation rather than its much larger common coupling correction; the Gaussian quartic Wick response and positive Gaussian history covariance provide only benchmarks for the bracket. The actual Wilson quartic mixed source correlations, hidden-history drift, same-period near norm and crossover remain open. No statement about arbitrary polymers, fixed-width scalar action perturbation, or continuum mass gap.
