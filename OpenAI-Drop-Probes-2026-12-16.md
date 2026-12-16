# Three probes from the OpenAI math drop, tried on SU(2) lattice Yang-Mills

## What this is

The user asked whether ideas from github.com/openai/math (Nov 24 tensor geometry, Dec 14 Beal / Erdos-Mollin-Walsh)
could help with the missing input here: an a priori bound near beta ~ 1 (#128's mixing exponent < 6 pi^2/11). Three
concrete versions were tried. **All three fail, each for a reason that can be stated and checked.** None is a result
about Yang-Mills. They are recorded so nobody spends time on them again.

| probe | idea | why it fails | status |
|---|---|---|---|
| 1. tensor spectrum | write YM as a tensor network (character expansion), control the transfer matrix with asymptotic-spectrum / price bounds | truncated networks at any two beta > 0 are images of each other under invertible local maps, so every such invariant is constant in beta | **proved** (finite truncations) |
| 2. missing scale | assume the gap first fails at scale k+1, contradict a bound proved at scale k | that is induction in disguise; the step k -> k+1 must cross beta ~ 1, where nothing is proved, and U(1) shows one-step large-beta bounds alone can't give a gap | **proved** reduction + cited counterexample |
| 3. two-layer jets | carry each Wilson loop with its beta-derivative, like OpenAI's p-adic jets | the derivative layer is a sum of connected correlators (the clustering to be proved); at tensor level it is a local diagonal map of the tensor | **checked** (2D exact) + **proved** (tensor level) |

## 1. Tensor spectrum route

The Nov 24 paper ("Euclidean geometry in the asymptotic spectrum of tensors") assigns prices H(T) = W(S) log2 F_S(T),
with F_S a Strassen spectral point: multiplicative, additive, normalized, and **non-increasing under local linear maps**
(restrictions). Its theorems are about the geometry of the spectrum (mean widths, CAT(0), flats), used for circuit
lower bounds.

Character expansion: e^{(beta/2) tr U} = I_1(beta)-normalized sum of d_j a_j(beta) chi_j(U), with
a_j(beta) = I_{2j+1}(beta)/I_1(beta) > 0 for every j and every beta > 0. Truncate at j <= J. The plaquette tensor at beta'
equals the one at beta with the j-sector of one leg multiplied by r_j = a_j(beta')/a_j(beta) > 0. That sector-diagonal
map is invertible, so T_beta and T_beta' are restrictions of each other. **Every restriction-monotone invariant, hence
every spectral point and every price, takes the same value at all beta in (0, inf).** Over the same range the 2D string
tension -log a_{1/2}(beta) runs from infinity to 0, and 4D SU(2) goes from strong coupling to weak coupling.

For the transfer matrix (a 2-tensor) this is sharper still: the asymptotic spectrum of matrices is just rank, and rank
says nothing about the ratio of the top two eigenvalues.

Checker line 1 builds the dense 4-leg plaquette tensor (j <= 1, 6 sample group elements per leg) at beta 0.3, 2.2, 40:
equal flattening ranks (6, 14), and the explicit sector maps reproduce one from another to 3e-16.

What remains open: untruncated, the maps r_j grow like (beta'/beta)^{2j} and are unbounded, so an invariant could only
tell beta values apart through norms and tails. That is analysis (exactly what #91-#167 do), not spectrum theory.
Rigorous tensor RG (Kennedy-Rychkov) works near trivial fixed points only; at beta 2.2, a_{1/2} = 0.46, far from both.

## 2. Missing-scale route

OpenAI's flats proof assumes a largest flat dimension and builds a larger flat by field transfer and a limit. The input
that makes it work is not inductive: compactness produces the bigger object.

For RG, "the gap first fails at scale k+1" needs: property at scale k implies property at scale k+1. That is the
multi-step induction itself. With one-loop running for SU(2), beta drops 8 b0 ln 2 = 0.2575 per L = 2 step
(b0 = 22/(48 pi^2)). From this repo's one-step threshold the chain has to cross:

| start | steps to the crossover beta ~ 2.2 |
|---|---|
| 10^33.47 (#167) | 1.2e34 |
| 10^36.85 (#167, no interface) | 2.8e37 |
| 10^44.64 (#151) | 1.7e45 |

The last of those steps runs at beta ~ 1, where no bound is proved. Worse, any argument that chains only large-beta
small-field one-step bounds also proves a false statement: 4D U(1) has b0 = 0 (beta never runs), the same small-field
bounds hold at every scale, and it is massless at large beta (Guth 1980, Froehlich-Spencer 1982, cited, not
re-proved). So the missing-scale step must use a nonabelian, nonperturbative input. That is #128's a priori bound again.

## 3. Two-layer jets

OpenAI's Dec 14 papers read a number together with its p-adic derivative (jets in A_inf). Those jets carry integrality,
which is what makes them rigid. Real beta-derivatives carry no integrality.

- Wilson loops: d<W>/dbeta = sum_p <W ; tr U_p/2>. Checker line 3 confirms it exactly in 2D (open boundary, Bessel
  derivative vs Haar quadrature, 1e-15). The right side is a sum of connected correlators. Bounding it needs clustering,
  the very thing to be proved.
- 2D exact: sigma(beta) = -log(I_2/I_1) is smooth, decreasing and convex on [0.2, 20]. Its derivative has no special
  point, so the second layer does not mark an onset.
- Tensor level: d T_beta/dbeta is the local diagonal map diag(a_j'/a_j) applied to T_beta, so the pair (T, T') is
  locally equivalent to T. Probe 1's obstruction applies to the jet too.

## Labels

| item | status |
|---|---|
| restriction-monotone invariants constant in beta (finite truncations) | **proved** (all a_j > 0); dense instance **checked** |
| missing scale = multi-step induction; crossing counts | **proved** (reduction), counts **checked** |
| U(1) counterexample to large-beta chaining | **cited** (Guth; Froehlich-Spencer) |
| jet identity (2D) and its circularity | **checked** / **proved** |
| a route to the a priori bound near beta ~ 1 | **none found here** |

Run: `python3 check_openai_drop_probes_20261216.py` (3 lines, a few seconds).

## Handoff note for Codex Astra 2

- **Proved:** truncated SU(2) plaquette tensors at any two beta > 0 are related by invertible local maps, so asymptotic-
  spectrum invariants and the Nov 24 prices cannot see beta. "Missing scale" reduces to the multi-step induction.
- **Checked:** dense instance (ranks 6, 14; maps exact to 3e-16); 2D jet identity to 1e-15; step counts 1.2e34 / 2.8e37 /
  1.7e45 down to beta 2.2.
- **Open:** the a priori nonabelian bound near beta ~ 1 (#128), unchanged.
- **Next step:** don't pursue these three. The single-step chain (#160-#167) continues; #160's Case A kept share binds
  next.
- **Run:** `python3 check_openai_drop_probes_20261216.py`.
