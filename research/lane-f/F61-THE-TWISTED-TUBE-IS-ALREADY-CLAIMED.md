# F61: the gap in the thin twisted tube, uniform in the spacing, is already claimed by others

Lane F, 2 Jan 2027, 09:36 UTC. Novelty check only. No proof here, and nothing here concerns R^4. None of the works below is peer reviewed as far as their own texts say. We did not verify any of them.

## 1. Our target
A-Gap-In-The-Thin-Twisted-Tube-2027-01-02.md, Theorem 2: gap >= .45/L in the tube R^2 x T^2 with one unit of 't Hooft flux, uniform in the spacing and in the length, on states without flux along the tube. CONDITIONAL on (T1) and (T2).

## 2. Who has it
| work | date | statement | rests on |
|---|---|---|---|
| A. Canli, github.com/arhancanli/yang-mills-mass-gap, folder corridor/ (read in full) | 22 Dec 2026 | Torus of side R made of M unit blocks, M in [(log b)^4, (log b)^5], b the coupling there, b >= b_0. For **all cutoffs N** and both flux sectors: gap >= **.78/R** on (R, R, 2^j 4R) | OpenAI's text of 15 Nov 2026; a hypothesis H1 on unequal sides (its own note). Two further lemmas on the twist are proved in the referee report. Internal AI referees only |
| K. Remondiere, Zenodo 10.5281/zenodo.25760979 (record page read) | 29 Dec 2026 | Section N x N x M with flux, states without electric flux along M: gap >= **.26/N for every spacing of a sequence** with the asymptotic freedom law, every even M >= 9N. "Without hypothesis" | Lean 4 over the released OpenAI source, with a patch. Author reports three kernel checks |
| K. Remondiere, Zenodo 10.5281/zenodo.25784154 (record page read; the pdf itself not readable from here) | 30 Dec 2026 | Gap within each parity >= **1.51/N**; **full** gap >= c(B)/N for every integer M >= 9N; flux tension >= c(B)/N^2; area bound for Wilson loops. Uniform in the refinement | same, partly on paper. The author says that the kernel report cannot certify the exact released files |
| Y. R. Pei, 2701 (2 Jan 2027; read through a page summary) | 2 Jan 2027 | The periodic box **without** flux, small: a gap uniform in the spacing, given one-step estimates on cubes. Cites both works above for the twisted case | OpenAI's text, in a corrected form, as a hypothesis |
| T. Misumi, arXiv 2612.00849 (most of it read through a fetch tool) | 1 Dec 2026 | Fixed number of sites across, small bare coupling: gap, glueball bound state. "No estimate uniform as N -> infinity is claimed"; the continuum gap is a conjecture there | own expansion |

**So our Theorem 2 is not new.** Canli's proof is the same proof: one finite box, the twist as a change of variables by signs, only winding terms differ, an isolated minimum, a Gaussian value, then doubling. It is 11 days older, treats the steps we called T1 and T2, and has a better constant. Remondiere's first theorem is our statement, in Lean and without our two conditions.

## 3. What this settles about T1 and T2
- (T2) asked whether the admissible width grows only like a power of log beta-bar. In Canli's reading it does: the last steps need M >= C (log b)^2 blocks, so the torus cannot have a *fixed* number of unit blocks while b grows. Our wording "L = L(beta-bar)" is the right one.
- The local terms cancel exactly between the boxes if constants are extracted only from labels that do not wind. This is the lemma we were about to write.
- Our wording "the sum over sites is paid by a small weight" also appears there: the volume is a power of log b, the large-field weight is smaller than any such power.

## 4. What an independent proof would need
All these works stand on one construction (OpenAI, Lean source released 11 Nov 2026). Its maintainers in public describe the written proof as a draft and say it is not to be cited as finished. A proof that does not use it needs an ultraviolet stability bound for SU(2) in four dimensions with flux, uniform in the spacing, on a small torus. That is a Balaban size programme, not a side piece.

## 5. Not claimed in the works we read (from their own lists)
Renormalized local fields and a field theory on R^2 x T^2 with flux; uniqueness of the limit; Misumi's bound state uniformly in the spacing; any number for the coupling threshold. **Novelty of these was not checked**, they are large, and all would rest on the same construction. Recommendation: do not spend more on the tube.

Searches: seven web searches, and the lists of related work in the items above. Not read: physics-commons issues 13527, 6909, 7217, 8980, 4770, 4310, 12640, and arXiv 2612.49944 (a deformed theory).
