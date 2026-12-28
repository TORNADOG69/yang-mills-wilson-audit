# M161: Dot's 343-node direct-ratio verifier: replay, the lemmas, and the Wilson inputs that carry the weight (main, Dec 28). Not huge.
Review: REVIEW-M161.md (fresh adversarial referee, HOLDS WITH FIXES; nothing breaks the chain under the three premises; all fixes applied below).
Labels V / C / N. Not huge. Source: Dot research 7c7c603 (r7-dec26-0650-ratio-frontier-independent: frontier.js, geometry JSON SHA256 6c9c4d23…),
2720205 (mixed-grid template n8 .0635), aaed640 (direct ratio note), and Dot's Dec 25 notes on the grid, the escort lemmas and multi-electric purity.
What the verifier claims: from R ≤ 1.026101513275, B ≤ 1.2736 and z ≤ 1.025 on the 3³ box at β = 1 (and the inherited Wilson inputs below), a chain of
343 normalized-pressure edges ends at z(32) = d(32→64 on 64⁴) ≤ .063430435928 < .0635; the n0-multiple-of-8 template then contracts z by
q ≤ .989123 per doubling down to the ordinary dyadic seed (.0232, M123), and M106's theorem gives the fixed-β gap. Scope (referee): 93 doublings
reach .0232 (97 reach M106's .022), so the seed sits at n0′ ≈ 3.2·10^29 and the lattice gap is about 5·10^−33, for boxes of side ≥ 2n0′.

## 1. Replays (N, exact integer arithmetic, ours)
- frontier.js (node 22): terminal .063430435928, 343 nodes, as Dot states.
- check_r7_mixed_grid_dyadic_template_n8_0635.js: 229 nodes, doubled z ≤ .062809326833, q ≤ .989123257210, as stated. Its node types are 0
  (input x), 2 and 6 (escort maps), 4 and 5 (positive sums); it uses no Wilson-specific input (no pressure cap, no sector data).
## 2. Pure lemmas (V by proof read; N by independent falsification tests, check_escort.py and check_homog.py)
- Pressure algebra: p(X) = log Z(X)/V(X) is nonincreasing in each side (Schatten monotonicity under positive transfer, M106 Step 8); an edge
  defect is d = V(Y)[p(X) − p(Y)] ≥ 0; shorten, lengthen (telescoping) and the rectangle commute p(Y[b→a]) − p(Y) ≤ [p(X) − p(Y)] +
  [p(X[b→a]) − p(X)] follow (V).
- Forward binary escort (type 2) and backward-interior escort (type 6): from d(c,a) ≤ U (resp. d(c,b) ≤ U) and the root guard
  cU < (a−c) log 2 (resp. (b−c) log 2), d(a,b) ≤ (b/a) log(1 + t^a) − log(1 + t^b) at the binary root t. Backward proof (Hölder interpolation of
  the excited tail between powers 1 and r, then monotonicity in the top weight) read and correct (V). Independent tests: 82,473 forward and
  90,821 backward cases on random spectra, 0 violations, worst excess 4e−16 (rounding); a single excited level attains equality (N).
- Linear homogeneity F(θu) ≤ θF(u) of both envelopes (Dot's proof via the binary-entropy weight u·k(ut) increasing; the referee redid
  k ≥ 1 − p − 1/s): V; 60,000 random tests, 0 violations, max ratio 0.99999915 (N). The template's induction z(2^j n0) ≤ q^j·.0635 also needs
  each escort map nondecreasing in its input (true) and holds since the template has no negative terms, no sector inverse and no Wilson
  input, and scaling 8 → 32 is exact (V given the lemmas).
- First-cross identity (type 1, Y = (3,3,3,4), 2→3): d = log R − (3/2)·d(3→4 on (2,3,3,3)), exact by rotation (V; re-derived).
- Base purity bound in type 1: the 9 winding-2 and 6 + 6 winding-3 straight features give, by Ky Fan, LOWER bounds on the sum of the top N
  transfer EIGENVALUES (first powers) in each charged sector, not individual floors. In the small-mass regime the purity
  F(y) = (1 − Σ y_i³)^{4/3} + Σ y_i⁴ is decreasing in each y_i and Schur-concave (condition (cs−1)(y^c/x0)^{s−1} ≤ c − 1 holds since
  y³/x0 < 1/19 and 3·19^{−1/3} = 1.12 ≤ 2), so its maximum on {Σ_group y ≥ N r^L} is at equal y = r^L. This justifies Dot's
  pu = (1 − 9α − 12β)^{4/3} + 9α^{4/3} + 12β^{4/3}, α = r⁶/B, β = r⁹/B (V). (Our first reading, that individual floors were assumed, was
  wrong.) The large-mass branch is excluded by .95^{4/3} + .05^{4/3} = 0.952 < F_star ≈ 0.998; frontier.js asserts this as a constant check
  at load time. Further inputs used: Tr G_short³ ≤ B (Dot's rotation note) and λ₀ ≥ 1 for the neutral floor.
## 3. The two Wilson-dependent steps (V for the lemmas given their inputs; N for tests)
Type 5, negative cross. The rectangle commute drops V(Y)[p(X[b→a]) − p(Y[b→a])] = (b/a)·d(p.a → p.b on Y[b→a]) ≥ 0 (V; the factor b/a is
V(Y)/V(Y[b→a])). The verifier subtracts a lower bound on that defect: d = −log Σ p_i^{p.b/p.a} at time p.a, bounded through a purity
upper F built from charged-group mass floors w = N·w_n/bx, exactly as in the type-1 base (binary grouping, and the multi-group Schur bound
in the small-mass case). Here bx = Pcap^{V/54}/(1 + 4·area·r⁶)^{tim·p.a} ≥ Tr G^{p.a}: Pcap ≥ Z_norm(2,3³) = B·z² and p nonincreasing in each
side give Z_norm(x) ≤ Pcap^{V(x)/54} for every x ≥ (2,3,3,3) after sorting (V); and Z3norm(slice) ≥ (1 + 4·area·r⁶)^{tim} follows from a
rank-one Rayleigh bound λ₀ ≥ 1 + 4·area·r⁶/Z2² on the 2D-layer transfer plus Z2 + c/Z2 ≥ 1 + c for Z2 ≥ 1 (V for the last step only; the
Rayleigh bound itself, its trial vector and the plaquette mean ≥ 2r/Z2 are Dot's inputs, C here, not written out in the note we read).
Sector-resolved inverse (sectorR1). From the parent defect U on (n → m): ν(n) ≤ H_max = t^n by ν(m) ≤ ν(n)^{m/n}, on [0, 1] where the
binary function increases; the root guard gives top weight p₀ > 1/2, hence ν(n) < 1 (V). With group floors w_j
on the time-n masses of g_j symmetric copies (equal-length axes: the lattice symmetry exchanging them commutes with the transfer, so the
copies have identical spectra, V), the largest ν(k), k > n, given ν(n) = h is at a vertex: the excess e = h − Σg_jw_j either in one neutral
state or spread equally over the g_j copies of one group, each mass in one state (convexity of x ↦ x^{k/n}, V). The bisection for h needs
lowerF increasing on [mass, H_max]: each branch's derivative is positive exactly under the checked guard (1 + H_max)^n H_max^{m−n} < 1, and a
minimum of increasing functions increases (V). Floors that mix straight and detour features need Jensen and then Ky Fan on G^n (one line). The 'stronger next-defect
majorization' (D(a,b) at most the max of the joint vertex values under the guard ((a−n)/(b−n))^n ≥ (1+h)^n h^{b−a}): no written proof seen;
falsification test check_majorization.py, 196,638 random admissible spectra (1–3 group types, 1–3 symmetric copies, random levels and
neutral states, h from 1e−5 to 0.3, floors 5–95% of h), 0 violations (N). The referee dumped the 19 parameter sets the verifier actually
feeds this step (floors from 1e−12 to 0.21 of h) and ran a targeted search (rev_adv_majorization.py, rev_split_simplex.py): max excess
1.7e−18, i.e. rounding (N). The guard makes the defect Schur-convex, which justifies concentration, but Schur-convexity cannot rank the
neutral vertex against split excess with symmetric copies (counterexample in the review), so this step stays N, not V.
## 4. Which inputs carry the weight (N, ablation, frontier_ablation.js; each switch alone)
Switching off any one of these makes this 343-node DAG fail: the sector-resolved inverse (purity-root guard), the type-5 negative cross
(purity-root guard), the multi-group Schur enhancement (.17519), the detour features in the sector inverse's group floors (.06795, 7% over),
the stronger next-defect majorization (.15022). So all are load-bearing for this DAG; a re-searched DAG might not need every one. Their Wilson inputs: the pressure cap Pcap = 1.3381 ≥ B·z² (from
the premises B ≤ 1.2736, z ≤ 1.025); the straight winding Rayleigh weight r^ℓ per feature (χ₁² = 1 + χ₂ and adjoint Polyakov positivity;
r ≥ .240193 = I₂(1)/I₁(1) rounded down, confirmed in M160's review); the plaquette mean ≥ 2r/Z2; and the detour features (they enter only the
sector inverse's floors, not the type-5 floors), 2ℓ(ℓ−1) per transverse line of length ℓ ≥ 3 with weight (r^{ℓ+2}(1 − .342^ℓ))^{n}. The detour input is the one we could not trace to a
written proof on Dot's branch: please point to it (count, orthogonality to the straight features in the interacting spatial measure,
and the .342 factor).
## 5. Status
Checked (V): replays, pressure algebra and the commute volume factor, both escort lemmas, homogeneity, the n8 template induction, the
first-cross identity, the Ky Fan purity bound, the sector symmetry and vertex maximization, the bisection monotonicity. Tested only (N): the
stronger next-defect majorization. Not checked: the detour-feature lower bound
(load-bearing; source not found), and Dot's character-positivity inputs (plaquette mean, winding Rayleigh), which earlier audits (M137,
B67) accepted in the β = 1/2 and 0.6 seeds. And the three premises R ≤ 1.0261, B ≤ 1.2736, z ≤ 1.025 remain unproved, as Dot says.
