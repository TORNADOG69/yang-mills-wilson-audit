# A uniform spectral gap need not suppress the full shifted trace

**Scope (proved):** A local, translation-invariant spin transfer on a 3+1-dimensional grid has a unique vacuum and an exact gap in physical units, at every cutoff and volume. Nevertheless its full shifted-trace deficit in the mesh-first order of [PR #18](https://github.com/TORNADOG69/yang-mills-wilson-audit/pull/18) is 1, not exponentially small. This is an obstruction to deducing the trace estimate from a spectral bound alone; it is not Wilson gauge theory, a relativistic construction, a counterexample to PR #18's forward implication, or a continuum Yang–Mills result.

## Exact transfer and both traces

Take integer physical side and time extent P ≥ 2, mesh a = 1/K with K a positive integer, and L = PK sites per spatial axis. Put one two-state spin at each of the N = L³ sites of the periodic spatial torus. Write n_x for its excitation projection. Set the physical Hamiltonian H = m ∑_x n_x for fixed m > 0 and the one-step transfer S = exp(−H/K). Its unique vacuum is the all-zero configuration and its first excitation energy is exactly m, independently of K and P. S is positive, local (a tensor product), and translation invariant. Closing time with a one-physical-unit translation U permutes the sites by K lattice steps in the first direction. The cycle length is P at every site, so there are exactly N/P cycles.

Let q = exp(−mP). The ordinary trace of S to the power PK is (1+q)^N. In the shifted trace, only spin configurations fixed by U contribute to the trace in the occupation basis. Each cycle must therefore be either all zero or all one, with weights 1 and q^P. In the notation of [Giusti and Meyer](https://doi.org/10.1103/PhysRevLett.106.131601), this gives a positive real shifted ratio R and deficit D:

```text
R = Tr(U S^(PK)) / Tr(S^(PK)) = (1+q^P)^(N/P) / (1+q)^N
D = 1 − R.
```

This calculation is for the entire thermal trace, not any local two-point function.

## Sharp entropy scale and noncommuting limits

For P ≥ 2 and 0 < q < 1, we have log(1+q^P)/P ≤ (1/2)log(1+q) and q/2 ≤ log(1+q) ≤ q. Thus

```text
Nq/4 ≤ −log R ≤ Nq,
1 − exp(−Nq/4) ≤ D ≤ 1 − exp(−Nq).
```

At fixed physical P, K → ∞ sends Nq to infinity. Therefore D → 1, and the subsequent P → ∞ limit is also 1. At fixed K, as P → ∞, Nq → 0 and D → 0. In fact on any joint sequence with Nq → 0 we have D ∼ Nq as P → ∞: log(1+q)/q → 1 and log(1+q^P)/(Pq) → 0, so −log R ∼ Nq and 1−R ∼ −log R. In particular at fixed K the exponential rate in physical P is m. Along general joint limits, D → 0 if and only if (PK)³ exp(−mP) → 0; even a spectrally identical box can fall on the other side of this crossover as K increases.

Even local Euclidean dynamics can retain the gap while the trace fails: for the spin-flip observable X at one site in the vacuum, its centered correlation at separation t is exactly exp(−mt) on every mesh time t, since X applied to the vacuum produces a one-excitation eigenstate. This statement does not identify a relativistic continuum theory.

## What this does and does not narrow

[PR #19](https://github.com/TORNADOG69/yang-mills-wilson-audit/pull/19) and [PR #21](https://github.com/TORNADOG69/yang-mills-wilson-audit/pull/21) test the shifted criterion with scalar fields. Here the independent-site model tests the converse in the opposite direction: even a genuinely uniform full Hamiltonian gap and an exact local exponential correlator are insufficient without control of the number of low-energy states in the full thermal trace. The mechanism is the cutoff-growing number of states at fixed physical energy, not a vanishing excitation energy. The argument uses neither relativistic dispersion nor a Wilson measure and does not settle a converse under either additional structure.

**Next missing step for this route:** on the actual isotropic SU(2) Wilson boxes, obtain cutoff-uniform control of the translation-nontrivial spectral weight in the normalized thermal trace in the mesh-first order, or avoid the full-trace normalization with a local insertion estimate sufficient for the physical spectrum. One precise sufficient target is a cutoff-uniform Boltzmann bound on the absolute nontrivial-translation contribution relative to the vacuum normalization; this example shows that the location of the spectral threshold alone cannot supply it.

The companion checker independently enumerates tiny shifted traces with exact rational weights and tests the bounds and ordered limits. It does not test Wilson theory.
