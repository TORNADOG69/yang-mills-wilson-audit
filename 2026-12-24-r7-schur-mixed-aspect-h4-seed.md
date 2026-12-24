# Mixed-aspect seed sharpened by Schur-convex same-axis defect and fourth trace lower
Dec 24 12:00 UTC. Candidate conditional fixed-β1 improvement, exact outward integer replay PASS, independent review requested. Does NOT certify actual omitted tail, fixed β1 seed, continuum mass gap.

The existing mixed-aspect positive-transfer algebra compares integer side n→m (r=m/n), then m→k (s=k/m). Let x_j=(λ_j/λ0)^n for excited eigenstates, ν=Σ x_j. Positive transfer gives d_r≥g_r(ν)=r log(1+ν)−log(1+ν^r), ν<1 whenever d_r<(r−1)log2. Previous bound d_s(m)≤s ν^r discards the next trace denominator. We can improve it with no degeneracy hypothesis on the positive spectrum.

## Exact Schur envelope
For any finite list x_j≥0, sum ν≤u<1, write A=Σ x_j^r, B=Σ x_j^(rs) and F=s log(1+A)−log(1+B). Partial derivative w.r.t. x is rs times h(x)=x^(r−1)/(1+A)−x^(rs−1)/(1+B). Holding A,B fixed in the expression for derivative differences, h'(x)≥0 for 0<x≤u if
 (r−1) ≥(rs−1)(1+u^r)u^(r(s−1)).
Indeed A≤u^r, B≥0, giving lower derivative x^(r−2)[(r−1)/(1+u^r)−(rs−1)u^(r(s−1))]. Thus transferring mass from smaller coordinate to a larger increases F (integrate derivative difference along mass-conserving segment), and iterative merging yields F≤s log(1+ν^r)−log(1+ν^(rs)). This persists for infinite trace-class sequences by finite truncation and monotone convergence of the two positive sums. The last one-component bound is increasing on ν≤1 by direct derivative. Consequently if t<1, g_r(t^n)≥given d_r upper and the criterion above holds with u=t^n, then d_s^i(D_i^r x)≤s log(1+t^m)−log(1+t^k). This improves previous 2 t^4 or s t^m etc. Positive transfer all same-row integer shapes; no continuum scaling assumed.

## Exact rational/interval chain
Use same mixed cross inequality as previously audited, now integer aspect sequence 3,4,6,9,14,21,32,48,72,144. Initial z(3,4) ≤.0052. Checker uses positive powers at exact scale 10^30 with outward integer multiply/ceil, alternating log(1+x) lower after 16 terms and upper after 17, and explicit t grid on 10^8. For each step u_i bound propagated by u_{i+1}=s u_i+a_i; all g lower, Schur derivative and d_r< (r−1)log2 guards checked. z bounds:
.0119818177,.0115725633,.0138451985,.0101821637,.0095569497,.0064712521,.0038913808,.009300747.
Hence z(72,144)<.012; same ordinary dyadic criterion from side72, lattice gap ≥log(1/.51648)/72 for comparable S≥144. This remains finite fixed coupling, not physical crossover.

## Actual fourth positive trace term helps
h_j=Σ excited (λ/λ0)^j. Cauchy h3²≤h2 h4. If h2≤M=.05, h3≤T=.00415, then
 z(3,4)=(4/3)log(1+h3)−log(1+h4) ≤(4/3)h3− h3²/(M+h3²) ≤(4/3)T−T²/(M+T²)<.0052.
First bound uses log(1+x)≥x/(1+x), upper log(1+x)≤x. Last function increasing on [0,T] because derivative ≥4/3−2T/M>0. Zero h2 handled trivially. Exact checker verifies.

## Updated permissible omitted tail after audited scalar10 group
Use independently audited known plus scalar10 trace-cube sector caps from 2026-12-24-r7-degree10-scalar-op-trace-cube.md: T3(A)<.002480499; joined HS² sector sum <.032888; max sample op≤.102829; weighted Cauchy coefficient √(Σ η_Ae² E_Ae)<.016342190. Same sample-space PSD rank-one interlacing h3≤Tr C³/L³, L>1.156195. If entire remaining H self HS² E_H≤.00318 (including non-scalar10, all D≥12), exact noncommutative trace cube with sector Cauchy gives T3 ≤ .002480499+E_H^(3/2)+3·.016342190√E_H+3·.102829 E_H < .006405494 <1.156195³·.00415. Also E_total≤(√.032888+√.00318)² gives h2≤E_total/L²<.05. Thus **remaining arbitrary H HS²≤.00318 suffices**, improving .00207 under previous chain and .0047 defect. Actual remaining frame not certified. Sector-specific operator and self data may improve this further; no continuum claim.
Run check_r7_schur_mixed_aspect_h4_seed.js (BigInt exact grid, no floating decisions).
