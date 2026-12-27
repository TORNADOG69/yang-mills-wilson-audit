# M158: twisted ratios Z_m/Z do not imply LB, as a structural implication (main, Dec 27; DRAFT for review)
LB (M156): a strict fixed-step contraction of the registered reading's low-momentum channel. Twisted ratios: Z_m/Z for 't Hooft
twists m ∈ (Z₂)^6 on 4D tori; "(Z) holds" means Z_m/Z ≥ 1 − η(L) with η(L) → 0 as the box grows, for every m.

## 1. What the twisted ratios measure (V)
By the Z₂ Fourier transform over spatial twists (the standard 't Hooft duality), Z_e := Σ_m (−1)^{e·m} Z_m / 2³ is the partition
function restricted to electric flux e, so Z_m/Z → 1 for all spatial m is equivalent to Z_e/Z_0 → 0 for every e ≠ 0: free energy of
non-zero electric flux grows with the box. All neutral-sector states (e = 0, contractible, the sector of every local gauge-invariant
source including the registered shear) sit inside Z_0 = Tr_{e=0}T^t. The twisted ratios compare sectors; they put no constraint on
the spectrum inside e = 0 beyond what Z_0 itself is.

## 2. Counterexample to the structural implication (C, relying on standard theorems cited from memory)
Model: product theory on the same 4D lattice, (SU(2) Wilson at small β) ⊗ (4D XY model at large coupling J), with no interaction.
- Gauge factor at small β: area law, positive transfer, a gap, and Z_m/Z → 1 for every twist (strong-coupling cluster expansion;
  Osterwalder–Seiler 1978); C (from memory).
- XY factor at large J: spontaneous breaking of the U(1) symmetry in d = 4 (Fröhlich–Simon–Spencer 1976), and a Goldstone boson: the
  spin-wave two-point function decays as a power (C, from memory; massless spectrum near p = 0).
- Twists act only on gauge links, so Z_m/Z of the product equals that of the gauge factor: (Z) holds.
- Source X = X_gauge + cos(θ_x − θ_{x+ê}) (bounded, local, invariant under gauge and global U(1) symmetry, reflection-compatible like
  the registered shear). Its low-momentum channel contains two-Goldstone states with energies → 0, so no q < 1: LB fails.
So "(Z) ⇒ LB for every local gauge-invariant source in every positive-transfer lattice gauge theory with Z₂ twists" is false.
## 3. What remains true, and what a proof would need (C)
- In pure SU(2) Wilson with the registered gauge source, (Z) ⇒ LB is not refuted by §2 (the counterexample adds matter). But §1 shows
  that the twisted ratios carry only inter-sector information, so any proof would need, besides (Z), a pure-gauge input relating the
  e = 0 low spectrum to the flux sectors (for example a bound of glueball energies by torelon energies, which is folklore with no
  proof that we know).
- Where (Z) IS useful: it is the flux share of (B1_mix) on (3ℓ)³ × 2ℓ (M121, X66), i.e. the seed route, not LB.
- Verdict: the twisted-ratio route does not reach LB without a new pure-gauge spectral input; it is not a shortcut.
