# M113: one axis of box size l·√σ for 4D SU(2) Wilson theory: where each control ends, against the seed box (Dec 24)

Detail detective + literature scout. Labels: V = checked against a source I read (quote or table); N = numerical/lattice;
C = my own conversion or arithmetic; GUESS. "Read" means fetched as text in this run (arXiv/ar5iv, mp_arc, Springer abstract pages,
van Baal's archive). Not read = recollection, unverified. Nothing here is a theorem of ours.

Conversion (C): √σ = 440 MeV, ħc = 197.327 MeV·fm ⇒ 1/√σ = 0.4485 fm, so l√σ = 2.230·(l in fm). With 425 / 450 MeV the factor is
2.154 / 2.280. A ratio l√σ is scale-free; only fm values depend on this choice.

Seed box (from B42 + Theorem B §1, not re-derived): torus L (time) × (2L)³ (space), T = 1/L, needs purity > 0.978 (z ≤ 0.022).
B42's estimate: L√σ ≈ 2.0–2.3 (its SU(2)-only range is 1.95–2.15; 2.0–2.3 also uses SU(3) data and D31). So the spatial side is
2L√σ ≈ 4.0–4.6 ≈ 1.8–2.1 fm (C). Below, "l" is a SPATIAL torus side, so the seed sits at l√σ ≈ 4.0–4.6 (time extent 2.0–2.3).

## Table

| method | rigorous / numerical | largest l√σ (or coupling) | what it gives about the spectrum | source actually read |
|---|---|---|---|---|
| Lüscher small-volume expansion (zero-momentum effective H on T³), with Lüscher–Münster's higher orders | perturbative/asymptotic, not rigorous | z = m₀L < 0.95; boundary conditions felt once z > 0.9. l√σ ≈ 0.25 if m₀ = 3.74√σ (C; finite-volume m₀ differs, so only indicative) | low-lying levels as series in g(L)^{2/3}; insensitive to b.c. below z ≈ 0.95 | van Baal review hep-ph/0008206 (pdf.arxiv.org copy), V for the quoted z values. Lüscher NPB 219 (1983) itself NOT read (Inspire page needs JavaScript) |
| van Baal–Koller semiclassical tunnelling (electric-flux energies), Ann. Phys. 174 (1987) | semiclassical, not rigorous | own range z ≈ 1.2 (tunnelling sets in; "assumptions ... break down"); conjecture: to z ≈ 2. l√σ ≈ 0.32 (0.53 conj.) with m₀ = 3.74√σ (C) | electric-flux energies, b.c. effects; MC data then available only for z ≈ 1.5–8, no overlap | van Baal archive pdf APNY174_299 (OCR text), V |
| van Baal effective Hamiltonian with b.c. on the vacuum valley ("femto-universe"), as summarised in the 2000 review | analytic + numerical diagonalisation, not rigorous | agrees with lattice data "up to a volume of about 0.75 fermi"; breaks down at z₀ = m₀L ≈ 5–6 (instantons). l√σ ≈ 1.67 (0.75 fm, 440 MeV) or 1.34 (z₀ = 5, m₀ = 3.74√σ) (C) ⇒ ≈ 1.3–1.7 | full low-lying T = 0 spectrum on T³ (0⁺⁺, 2⁺⁺, flux states) | hep-ph/0008206, V for "0.75 fermi", "z0 = 5 to 6", "z = m0L > 0.9", "below z = 0.95"; which √σ gave 0.75 fm is NOT stated in what I read |
| Magnen–Rivasseau–Sénéor, CMP 155 (1993) | claimed rigorous; authors: "We do not claim to provide here the proofs of convergence of our expansion in all detail" | unit torus R⁴/Z⁴ ("the unit scale of our finite box"); bare coupling by an asymptotic-freedom ansatz with "a large constant C", renormalized coupling small as C → ∞. In l√σ: some l small enough, no number given | Schwinger functions in the trivial sector, regularized axial gauge, no UV cutoff, fixed IR cutoff never lifted. No OS axioms ("we cannot study the complete set"), no transfer matrix, no gap, no uniqueness | mp_arc 92-38 TeX, sections I–V read; theorem (end of §VIII) NOT reached (stored copy cut at 120k chars) |
| Bałaban, CMP 109 (1987) 249–301; CMP 119 (1988) 243–285; CMP 122 (1989) 175–202 (+ part II) | rigorous (UV stability) | abstracts state no volume or coupling range. Board (M57, Dot's reading): finite torus, conditional on the running coupling staying small to the final scale. Mine: not read | bounds on effective actions/partition function only (Faria da Veiga–O'Carroll 1903.09829 on such bounds: "do not give information on the energy-momentum spectrum"); limit only along subsequences (recollection, unverified) | Springer abstract pages, V for titles/pages/abstracts; Project Euclid refused (bot check), recorded, not worked around |
| Misumi, arXiv 2612.00849 (Dec 2026, unrefereed) | claimed rigorous, proofs not checked by me | N ≥ 2 sites fixed, g₀ → 0, so LΛ → 0: l√σ → 0 | gap a·m → ω₀ (free value), glueball bound state; two parts stated as conjecture | arXiv pdf, abstract + summary, V for scope only. Board rule: an input to check, not a result |
| SF running coupling (ALPHA, SU(2)) | numerical | ḡ²_SF = 4.765 at L₀ = 0.546(36) r₀ ⇒ L₀√σ = 0.656(53) with r₀√σ = 1.201(55) (C, two papers combined); step data to ḡ²_SF(2L) ≈ 5.1 (continuum-ish) / 5.364(28) (L/a = 5), at a 2L between L₀ and 2L₀, i.e. l√σ ≈ 0.7–1.3 (C) | coupling only | de Divitiis et al. hep-lat/9411017 (eq. 4.12–4.13, Tables 7–9), V; Teper hep-th/9812187 Table 3, V |
| TPL running coupling, SU(2) | numerical | ḡ²_TP = 5.597 at L√σ ≈ 0.25 and 8.20(13) at L√σ ≈ 0.50 (2-loop: 10.48) (C from E = 1/L = 1.70, 0.85 GeV with their √σ = 425 MeV, "an exercise") | coupling only | de Divitiis–Frezzotti–Guagnelli–Petronzio hep-lat/9407028 Tables 3–4, V |
| LSWW SF coupling, NPB 389 (1993) | numerical | abstract: highest momentum q = 20√K, α_MS̄ = 0.187(5)(9); their L_max·√K NOT read (ar5iv copy stops in §2) | coupling only | hep-lat/9207010 abstract + §2, V |
| Strong-coupling cluster expansion | rigorous | β ≲ 0.08 (board's convergence range, not re-checked); a√σ ≈ 1.98 there (C: leading order σa² = −ln[I₂(β)/I₁(β)] = 3.91). Board's single-coupling seed certificates to β ≲ 1.2: a√σ ≈ 1.12 (C, same LO formula, rough) | infinite-volume mass gap at that FIXED mesh (Osterwalder–Seiler 1978, recollection, unverified); no continuum statement | none read this run |
| Monte Carlo (Wilson) | numerical | any box; Teper Table 10: a√σ = 0.467(10), 0.3687(22), 0.2686(21), 0.1834(26), 0.1326(30), 0.1005(20) at β = 2.2, 2.3, 2.4, 2.5, 2.6, 2.7; e.g. 32⁴ at β 2.5 is l√σ ≈ 6.0 (C) | spectra, m₀⁺⁺/√σ = 3.74(12) (continuum) | Teper hep-th/9812187, V (his own conversion uses √σ ~ 450 MeV) |

## The axis (spatial side l·√σ)

    0 ──[MRS, Bałaban, Misumi: rigorous, l√σ "small", no number]── ~0.25 Lüscher (z<0.95) ── 0.32 vB–K (z≈1.2)
      ── 0.50 TPL data end (ḡ²=8.2) ── 0.66 SF L₀ (ḡ²=4.765) ── 0.7–1.3 SF data end ── 1.3–1.7 femto-universe ends (0.75 fm)
      ── [ UNCONTROLLED ] ── 2.0–2.3 seed time extent L ── 4.0–4.6 seed spatial side 2L ── (≈2/√σ = one strong-coupling mesh at β 0.08)

- Last NON-rigorous analytic control: the femto-universe Hamiltonian, l_ctrl√σ ≈ 1.3–1.7 (C, V-sourced inputs).
  Window to the seed's spatial side: [1.3–1.7, 4.0–4.6], ratio 4.0/1.7 = 2.4 to 4.6/1.3 = 3.5 (C); ≈ 2.4–2.8 in fm (0.75 → 1.8–2.1 fm).
  Measured on the time extent instead: [1.3–1.7, 2.0–2.3], ratio 1.2–1.8.
- Last RIGOROUS continuum control: MRS/Bałaban, at an unstated l where the coupling is small. No source I read gives a number.
  If one asks for 2-loop-accurate couplings, the measured couplings put that below l√σ ≈ 0.25–0.5 (GUESS). Window to the seed's
  spatial side then ≥ 4.0/0.5 = 8 to 4.6/0.25 ≈ 18 (GUESS); to the time extent ≥ 4–9 (GUESS). And these rigorous results give no
  spectrum at any l, so for a GAP statement the rigorous window is the whole axis below strong coupling.
- Strong coupling never enters the continuum window: its mesh (a√σ ≈ 1.98 at β 0.08; ≈ 1.1 at β 1.2) already exceeds the
  femto-universe range, and the seed time extent is ≈ 1 site there (B1-min needs n ≥ 2: L√σ ≥ 3.96 at β 0.08, C).
- Even inside 1.3–1.7 the femto-universe gives T = 0 levels on T³; the seed needs Tr e^{−L·H} on side 2L, i.e. the whole low
  spectrum at side 2L ≈ 2.4–3.5 times larger. So the femto-universe does not reach the seed on either axis (C).

## Item 3: ḡ²(l) at l√σ ≈ 1 and 2

No printed value found in any source I read. Printed values nearest: ḡ²_SF = 4.765 at l√σ = 0.656(53) (C conversion), SF data to
ḡ² ≈ 5.1–5.4 at l√σ ≈ 0.7–1.3, ḡ²_TP = 8.20(13) at l√σ ≈ 0.50. At l√σ = 2 no scheme on my reading has data; 2-loop running is
already 28% off at 0.5 in TPL (8.20 vs 10.48). GUESS: SF ≈ 5–7 at l√σ = 1; no meaningful weak-coupling value at 2.

## Check of every number against its source (mismatches flagged)

1. "z < 0.95 Lüscher–Münster", "z = m0L > 0.9", "z0 = 5 to 6", "about 0.75 fermi": V (hep-ph/0008206). The scale behind 0.75 fm is
   not given in what I read; 1.67 assumes 440 MeV. The review also quotes "L = 400N exp(−3.38β) fm" for its twisted data, V.
2. van Baal–Koller: z ≈ 1.2 own range, z ≈ 2 conjectured, MC at z ≈ 1.5–8: V (OCR text). MISMATCH (minor): the fetch reported pages
   "199–371"; the file name and the usual citation give p. 299. Unresolved; cite as Ann. Phys. 174 (1987) 299.
3. MRS: unit torus, large C, IR cutoff "which we never try to lift", no OS axioms, "do not claim ... proofs ... in all detail": V.
   FLAG for the board: our files call MRS "finite-volume UV control"; their own text says the convergence proof is not given in full.
4. Bałaban: titles, pages, abstracts V. Volume/coupling conditions: board's M57 only, NOT verified by me.
5. L₀/r₀ = 0.546(36), ḡ²_SF(L₀) = 4.765, Tables 7–8 values: V. r₀√σ = 1.201(55), m₀/√σ = 3.74(12), a√σ table: V (Teper).
   L₀√σ = 0.656(53) combines two papers with different actions: C.
6. TPL Table 4 (2.075 … 8.200, E = 27.9 … 0.85 GeV, √σ = 425 MeV): V. l√σ values are C and scale-free given their calibration.
7. LSWW: only q = 20√K and α_MS̄ = 0.187(5)(9) read: V. Their L_max relation: not read.
8. Strong coupling a√σ at β 0.08 / 1.2: C from the leading-order formula; "β ≲ 0.08 convergent" and "β ≲ 1.2 certificates" are board
   claims, not re-checked. Note CONDITIONAL-THEOREM-B.md says certificates "at individual strong couplings (β ≲ 1.2, M96–M99)".
9. Seed L√σ ≈ 2.0–2.3: matches B42's combined reading; its SU(2)-only range is 1.95–2.15 (minor, flagged).
