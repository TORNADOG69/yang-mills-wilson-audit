# F56: the lightest level is enough, up to a finite-size ratio R expected to be bounded

Lane F, 31 Dec 2026, 04:12 UTC. Reasoning only, no runs.
Labels: V proved here; C from a source or physics knowledge; OPEN. Nothing here is a gap proof. Reviewed once: HOLDS WITH FIXES, all applied. The reviewer also tested the theorem on small 2D Ising transfer matrices (no violation).
Setting: one-plaquette action with nonnegative character coefficients, so the transfer operator 𝒯 is >= 0 in every direction. nu(T) = weight of the excited states on the slice (2n)^3 at time T, z(n) = 2 log(1 + nu(n)) - log(1 + nu(2n)) (F52).

**Question.** Suppose the lightest excited energy in the box is known to be at least m. How much can all heavier states add?

**Answer.** The short-time trace bound alone costs a factor e^(C V), V the number of sites of the slice. Locality replaces it by e^(2R) (V), where R is one ratio of finite partition functions in which the free energy per site cancels exactly. That R has no volume factor is expected (C), not proved. So:

    nu(n) <= e^(2R - m n/2),   and   m n >= 4R + 9.1  implies  z(n) <= .022.

R does not carry the gap: it is expected to stay bounded in gapless theories too (C). So this line does not just restate "z small": it replaces the weight of all states by the energy of one. The hypothesis is strictly stronger than z(n) <= .022, so the box is larger.

## 1. The theorem (V)

n even. Put

    R(n) := 64 log Z((n/2)^4) - (1/2) log Z(n x (2n)^3).

Both terms cover 4 n^4 sites, so a constant per site drops out of R.

**Theorem.** (i) 1 + nu(n/2) <= e^(2R). In particular R >= 0.
(ii) Let m be the lowest excitation energy of 𝒯 on the slice (2n)^3. Then nu(n) <= e^(2R - m n/2).
(iii) By sectors: the neutral part obeys nu_0(n) <= e^(2R - m_0 n/2) with m_0 the lowest neutral excitation energy, and the flux part obeys nu_f(n) <= e^(2R - m_f n/2) with m_f the lowest energy with electric flux.

*Proof.* (i) For a transfer operator 𝒯_1 >= 0 in a spatial direction, Tr 𝒯_1^(2a) <= (Tr 𝒯_1^a)^2. So halving a side squares at most: Z(..., 2a, ...) <= Z(..., a, ...)^2. Halve each of the three sides 2n twice, at time n/2:
 log Z((n/2) x (2n)^3) <= 64 log Z((n/2)^4).
Write l(T) = log(1 + nu(T)) = log Z(T x (2n)^3) - T log lambda_0. Take lambda_0 from time n: (n/2) log lambda_0 = (1/2) log Z(n x (2n)^3) - (1/2) l(n). So l(n/2) <= R + (1/2) l(n). And l(n) <= l(n/2), because every eigenvalue of 𝒯/lambda_0 is at most 1. Hence l(n/2) <= 2R.
(ii) Each excited eigenvalue is at most e^(-m), so nu(n) <= e^(-m n/2) nu(n/2). (iii) The same in each sector, with nu_0(n/2), nu_f(n/2) <= nu(n/2). []

**Corollary (V).** If m n >= 4R(n) + 9.1 on the one slice (2n)^3, then nu(n) <= .011 and z(n) <= 2 nu(n) <= .022: the box is a seed, and Theorem B gives a gap on all larger tori. Since m = min(m_0, m_f), it is enough that both m_0 n and m_f n are at least 4R + 9.1, both energies measured from the neutral vacuum.

Conversely z(n) <= .022 gives nu(n) <= .0223, so m n >= 3.8. So up to the constant R, "the box number is small" and "the lightest state in the box is heavy in units of 1/n" say the same.

## 2. What R is

- **Without locality:** nu(1) <= e^(C V (1 + log beta)) and nu(n) <= e^(-m(n - 1)) nu(1). One needs m n >= C V: useless.
- **R is a finite-size effect.** With f the infinite volume free energy per site, R = 64 [log Z((n/2)^4) - (n/2)^4 f] - (1/2) [log Z(n x (2n)^3) - 8 n^4 f], both brackets >= 0.
- **Size (C).** For weakly coupled gluons it is a pure number plus a multiple of log beta from the flat directions. In a fixed box the exponents of F52 give R about 95 log beta. In a box where the coupling is of order 1 it is a number of order 100. The true weight at time n/2 is smaller: the black body value is l(n/2) = 64 (pi^2/90) 6 = 42 at high temperature, and less near the starting box, because 2/n is not far above the deconfinement temperature there.
- **Price in box size (C).** If only a uniform bound R <= 100 is known, one needs m n of about 400, against about 8 for the true threshold. But in a gapped theory the true R(n) falls exponentially once m n is large. For a free field with 6 components at n = 24 the reviewer finds R = 30, 1.3 and .06 at m n = 8, 16 and 24. So the condition is probably met at m n of order 15 to 25 (flux loops not computed). The box is a few times larger than the one in F50.
- **Boundedness: OPEN, ultraviolet, no easier than the matching step.** At fixed n it is false (95 log beta). It is needed only for the boxes n = L^j n_1 on the trajectory of F49. There it follows from TRAJ, stated also for the tori (n/2)^4 with n_* even and with the same constant per cell removed for all shapes (V given that): R changes by at most 65 rho_k per step, and the chain ends on the compact interval I_1, so R <= sup over I_1 of R(n_1, .) + 65 sum rho_k. General ultraviolet stability bounds of the form e^(C volume) are not enough.

## 3. Tests

| theory | R | m n in the box | conclusion |
|---|---|---|---|
| compact U(1), d = 4, weak coupling | bounded up to log beta (C) | at most about pi; one unit of electric flux lies lower (C) | hypothesis fails at every n, as it must |
| SU(2), d = 5, beyond 1.64 (with 2^8 and the 5-dimensional shapes) | grows at most like log(beta n) (C) | at most about pi; flux or constant modes lie lower (C) | hypothesis fails |
| F52 family, large b | bounded up to logarithms (C) | neutral: the eight vacua are split by about e^(-c b L), so m_0 n is about 0 (C) | the neutral hypothesis fails; the flux one holds |
| first order point | bounded (C) | about 0, two vacua (C) | hypothesis fails |
| infrared fixed point | bounded (C) | a constant at every n, not large (C) | hypothesis fails |

So the theorem is true and empty in all of them. The gap sits in m n, as it should. Nothing here helps to bound m n.

## 4. What it changes

- SEED0 can be asked for energies instead of weights: **one box where the lightest flux state and the lightest neutral state both have energy at least K/n above the vacuum, with K = 4R + 9.1.** Extra vacua count as light neutral states.
- For the flux half: a lower bound on the lowest flux energy is enough. Given a bound on R, no count of flux states is needed.
- For the neutral half, given a bound on R: the entropy of moving glueballs (most of nu_0 in the true box, F52) is no longer part of the problem. The lightest level is, and it stays OPEN with no idea on our list (F55).
- New input: a bound on R, on the first interval of couplings if the later steps are done with z alone (F57 section 4), along the whole trajectory otherwise. It belongs to the matching step.
