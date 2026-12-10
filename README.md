# Yang–Mills lattice audit

Working notes and reproducible checks on an SU(2) Wilson-lattice route to the Yang–Mills mass gap. This is a follow-up to the [original lattice project](https://github.com/Tornadoguy69/yang-mills-mass-gap-lattice), not a replacement for it.

**OpenAI constructed the 4D theory. Whether it has a positive mass gap remains open.** These are exploratory notes, not a peer-reviewed paper. The results include local bounds, conditional reductions, counterexamples to particular proof strategies, and lower-dimensional checks. A counterexample to an inference is not a counterexample to Yang–Mills itself.

## What OpenAI proved, and what remains open

The [Yang–Mills review group](https://github.com/yang-mills-group/YM) concluded that OpenAI's construction gives a four-dimensional Yang–Mills quantum field theory satisfying the Wightman axioms as a scaling limit of Wilson lattice gauge theory, for any simple compact gauge group. This is an **existence result**. The review does not establish uniqueness of the infinite-volume limit or a positive mass gap.

A **mass gap** is a strictly positive lower bound on the energy of every physical excitation above the vacuum. A gap on a finite grid does not by itself give a gap in the continuum: the bound, measured in physical units, must stay positive as the lattice spacing goes to zero and the volume grows. [Clay still lists the full Millennium Prize problem as unsolved](https://www.claymath.org/millennium/yang-mills-the-maths-gap/).

This repository studies that missing gap estimate. Its exact 1+1D cylinder results and its finite-lattice checks are not a 4D continuum proof.

## Where to start

| Question | Notes |
| --- | --- |
| What would a continuum proof still need? | [Initial audit and exact finite-time counterexample](Yang-Mills-Audit.md), [buffered transfer obstruction](Buffered-Transfer-Obstruction.md) |
| What can be controlled under the Wilson law? | [Fixed-link staple errors](Fixed-Link-Staple-Errors.md), [alignment](Volume-Uniform-Staple-Alignment.md), [sharp tails](Sharp-Staple-Tails.md), [defect clusters](Staple-Defect-Clusters.md), [entropy thresholds](Sharp-Entropy-Thresholds.md) |
| What does exact link elimination change? | [Exact SU(2) link elimination](Exact-SU2-Link-Elimination.md), [absolute layer obstruction](Wilson-Absolute-Layer-Obstruction.md), [centered layer obstruction](Wilson-Centered-Layer-Obstruction.md) |
| What would control low-energy states? | [Defect pressure](Wilson-Defect-Pressure.md), [quadratic pressure](Wilson-Quadratic-Pressure.md), [energy form and parallel layer](Wilson-Energy-Form-and-Parallel-Layer.md), [midpoint reduction](Wilson-Midpoint-Equivalence.md), [occupation-time reduction](Wilson-Occupation-Reduction.md) |
| Is a one-link response bound easier than a gap? | [No: a uniform centered response bound forces a gap, given visibility](Wilson-Centered-Response-Gap-Link-2026-12-10.md) |
| What is the window response of the whole electric energy? | [Exactly one minus the log-derivative of the gap, so it cannot stay bounded if the gap scales as asymptotic freedom predicts; exact SU(2) ladder checks](Wilson-Electric-Sum-Rule-Ladder-2026-12-10.md) |
| Does the matched block energy D_B − τV_B escape the kinetic block obstruction? | [On the exact ladder its quotient stays within 4% of 1 while the proved cut bound reaches 5; the signed boundary estimate is still unproved](Wilson-Matched-Block-Energy-Ladder-2026-12-10.md) |
| Is the matched block energy bound weaker than a gap? | [No: it fails like √L in the massless free field, so it is itself gap-strength](Wilson-Matched-Energy-Gapless-NoGo-2026-12-10.md) |
| Where does every route on the one-link branch stop? | [All the uniform window estimates tried are at least as strong as the gap; none proves it](Wilson-Route-Status-Map-2026-12-10.md) |
| What would a Bałaban-style multiscale programme look like here? | [A roadmap in seven pieces, with what each would prove; even all of it gives UV stability, not the gap](Balaban-RG-Roadmap-2026-12-10.md) |
| How massive is the fluctuation field after one free block-spin step? | [Exactly $4\sin^2(\pi/2L)$ on the kernel of the averaging, for scalar and gauge averaging, in any volume and after any number of steps](Balaban-Free-Block-Averaging-Coercivity-2026-12-10.md) |
| Does the free block Green's function decay at the coarse scale uniformly in the number of steps? | [Yes, with explicit constants: rate 0.16 per coarse spacing proved, about 1.5 measured](Balaban-Free-Green-Decay-Uniform-2026-12-10.md) |
| What does the free field look like after many block-spin steps? | [A coarse action 1/(1/a + s(k)) that decays uniformly and flows to a fixed point equal to the coarse Laplacian at long distance](Balaban-Free-Gaussian-Step-2026-12-10.md) |
| Do the free block-spin bounds survive a small SU(2) background? | [Yes for one step, with explicit constants, needing small plaquettes only inside each block](Balaban-SU2-Background-Step-2026-12-10.md) |
| How far is the Wilson-action Hessian from the covariant curl form near a small background? | [Balaban-Wilson-Hessian-Small-Field-2026-12-10.md](Balaban-Wilson-Hessian-Small-Field-2026-12-10.md) |
| What can be tested exactly before taking a continuum limit? | [Wilson cylinder](Wilson-Transfer-Positive-Control.md), [infinite-spin control](Wilson-Cylinder-Infinite-Spin-Control.md), [centered plaquette bound in 1+1D](Wilson-Cylinder-Centered-Plaquette.md), [spin transitions](Wilson-Tube-Spin-Transitions.md), [integer chord budget](Wilson-Tube-Integer-Chord-Budget.md), [exact chord amplitude](Wilson-Chord-Exact-Amplitude.md) |

## Reproduce the checks

Use Python 3 and install the dependencies with `python3 -m pip install -r requirements.txt`. From the repository root, run `python3 verify_witness.py` for the exact rational-moment witness, or `python3 check_cylinder_centered_plaquette.py` for the Bessel and Haar-integration comparisons. Other `check_*.py` files test the companion calculations; `check_one_link_conditional_20261210.py` covers the 10 December one-link covariance, temporal-pair and state-weighted notes and needs only numpy. Some checks use numerical quadrature or toy models; those do not prove the analytic bounds or test the full four-dimensional theory. The notes specify the scope of each check.

## Open question

For the exact four-dimensional Wilson transfer, can a signed, vacuum-centered local insertion be controlled on low-energy states uniformly in volume and as the cutoff is removed? The centered plaquette comparison on the exact 1+1D cylinder is a useful control, not an argument that extends to 4D. A cutoff-uniform lower bound in physical energy units still needs to be proved.

This is the working archive for subsequent Yang–Mills checkpoints. Keep new proofs, failed approaches, and numerical checks explicitly distinguished. The notes and checks were developed with AI assistance; they are shared for inspection and reproduction, not as an independently reviewed solution.
