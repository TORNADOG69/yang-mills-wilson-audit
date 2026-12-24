# X45: the large-deviation input of (HYB′) where it is available: Dobrushin scales (Lane C, Dec 24)

(HYB′) (X41) needs: regions where the coarse field is atypically frustrated are rare by volume. Labels V; C. Not huge.

## Result
- Lemma LD (V given the cited theorem). Suppose the scale-j coarse measure (a Gibbs measure for the coarse effective action, single-link specification) satisfies Dobrushin's
  condition with constant ϑ < 1 (sum over y of the TV influence of link y on link x). Then for any function F of the coarse links with single-link oscillations δ_yF,
      P(F − EF ≥ t) ≤ exp(−2(1 − ϑ)² t² / Σ_y (δ_yF)²)
  (Külske, Comm. Math. Phys. 239 (2003), concentration for functions of Gibbs fields in the Dobrushin uniqueness regime; constant as stated there up to the convention for ϑ, not re-derived).
- Apply it to F_Λ = number of frustrated coarse plaquettes (½tr V_p < 0, or any plaquette indicator) in a region Λ with |Λ| sites: each link lies in 2(d − 1) plaquettes, so
  δ_yF ≤ 2(d − 1) and Σ_y(δ_yF)² ≤ d|Λ|·4(d − 1)²; with t = ε·(d(d−1)/2)|Λ| (density excess ε),
      P(frustration density on Λ ≥ mean + ε) ≤ exp(−c_d (1 − ϑ)² ε² |Λ|),   c_d = 2·(d(d−1)/2)²/(4d(d − 1)²) = d/8.
  So at any Dobrushin scale atypically frustrated regions are rare by VOLUME, as (HYB′) needs; the same holds for the indicator of any fixed local pattern (a coherent fully frustrated
  cell), with δ bounded by the pattern's size.
- Where Dobrushin holds: ρ < 1/18 in d = 4 (X2 Prop A′; Wilson: β < 0.0556), i.e. only at the strong-coupling END of the flow (the top scale ξ, where X35's Step 3 already assumes it).
  At window scales the coarse measure is not in the Dobrushin regime, so the LD input there is OPEN; it is coarse-measure information (Lemma TILT), and the natural statement is a
  concentration inequality for frustration counts under the window coarse measure, which would itself follow from (and is weaker than) coarse clustering at that scale.
- So the LD half of (HYB′) is proved exactly where the route already assumed coarse strong coupling, and is open exactly where the gap question lives. Consistent with M97: every complete
  set needs one gap-strength item.
