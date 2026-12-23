# Universal smooth binary SOS nearest-group restoration (sharpened)

This is an exact full-height denominator inequality, not yet full-height entropy. Use the previously proved nearest-group gauge partition restoration on a smooth binary height torus C. Let F0=Lx Ly, boundary perimeter P, B affected base cells, Q isolated cells, I number of same-height base edges joining two boundary vertices, T count boundary turns (one or three high incident cells, vs straight two-adjacent-high). No checkerboards.

## Sharper .185 and .221 group constants
For x>0, positive Bessel series give
 r(x)/x = (1/2) [Σ_{k≥0} (x²/4)^k/(k!(k+2)!)]/[Σ_{k≥0} (x²/4)^k/(k!(k+1)!)]
 = (1/2) E[1/(k+2)].
As x increases, the distribution of k under weights in denominator increases in monotone likelihood-ratio order (equivalently derivative of expectation in log x² is covariance with k). Thus r(x)/x decreases. Since log z0(x)=∫_0^x r(s) ds, log z0(x)/x²=∫_0^1 u [r(xu)/(xu)]du decreases. For b≤4,
 log z0(βb)/b²≥log z0(4β)/16>.119.
The last strict rational bound uses positive Bessel series lower and exponential series upper, below. At a uniform base vertex, raw C degree=4 at its unique level. A boundary base vertex has exactly two differing adjacent base edges. Each of these two has horizontal C link at both levels; two other edges each contribute horizontal link at their common height. The vertical edge contributes one at both levels. Thus straight boundary raw levels degree4,4; turn raw degrees3,5. For vertical z edge choose endpoint of degree≥4, and at a turn choose degree5. For horizontal C edge joining two uniform vertices degree4 suffices. The prior independent w± staple variance bound therefore improves to 2(1−r(2β)²) when endpoint deg≥4, or 2(1−r(β)²) at degree5. Exact positive Bessel bounds give r(2β)<.471 and r(β)<.267. Hence .119×2(1−.471²)>.185; .119×2(1−.267²)>.221. The selected log group gain ≥.185 at each ordinary such nearest edge and ≥.221 at vertical turn edges.

## Global matching and zero residual terms
Domain-wall edge graph on base vertices is degree0 or2, since no checkerboard. Therefore #boundary vertices equals P. Select every vertical z edge at every boundary vertex: P disjoint raw pairs connecting z0 andz1. All size-four rows are horizontal non-top squares whose four vertices are boundary vertices, hence every one has selected pair partner outside row. Its tilted mean is exactly zero by independent component center flip. Every diagonal edge touches boundary vertex by local diagonal classification (horizontal diagonal both endpoints transition boundary vertices; vertical diagonal one boundary and one uniform). Therefore no remaining diagonal edges outside selected vertical endpoints. Any size-two row not selected cannot join vertices within one selected nearest pair (all such plaquettes were included), so center-flip gives zero. No forest or residual Jensen penalty is needed.

Also select matching of horizontal C edges joining two uniform base vertices. Split by x/y direction and starting coordinate parity, four classes, each matching on even periodic base lengths. These are disjoint from vertical pairs, and cannot be sides of size-four rows (all boundary). Among these choose class of size at least E_uniform/4. If E_uniform is number base edges with both endpoints uniform, then each such edge supplies exactly one horizontal C link at common height. Total base edges 2F0; exactly P boundary vertices degree4 in base graph. Edges both endpoints boundary consist of P differing edges and I same-height edges. Number touching boundary is 4P−(P+I)=3P−I, so
 E_uniform=2F0−3P+I.
Thus selected normalization exponent is at least .185(P+E_uniform/4)+.036T
 = .0925 F0+.04625 P+.04625 I+.036T.
All omitted-row means zero as above; no r² or r⁴ penalties. Therefore exact normalized component upper
  t^F0 a^P z0^(B-Q) exp(−.0925F0−.04625P−.04625I−.036T),
t=r z0^8, a=r z0^4. This includes every smooth binary height torus, with label tail separate as before. It is stronger than earlier width5 forest pressure and is uniform without an assumed matching density, random geometry, or sign positivity. All-height entropy still open; finite-width periodic numerical pressure before I,T terms near .994, not proof of uniform width.

Numerical rational constants independently checked in check_r7_binary_sos_universal_matching_recovery.js.