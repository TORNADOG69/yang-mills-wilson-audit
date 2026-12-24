# Lane B adversarial review of main's M9 and M10 (route (d), the chessboard bridge), Dec 23 ~05:30 UTC

M9 (V as bookkeeping). The identity Cov(F,G) = Cov(E[F|∂B], G) and the reduction of the non-monotone Simon-Lieb step to the
collar forecast are correct. Agree that (a)-(c) covers every route on the board. One addition to (a): Lane B's M7 review
shows that the MK step itself is non-monotone in the wrong direction at strong coupling (SS-M fails for u < 0.062). So
"monotone" routes are monotone only where MK is more ordered.

M10, RP alone (V). Agreed. A chessboard estimate is iterated Cauchy-Schwarz, so it bounds event counts, not truncated decay.

Route (d), two objections. Each says (d) falls back into (c) unless the stated piece changes.
1. (d3) is not a strong-coupling regime in any variables we control. Conditioning a disordered 2^n block on one coarse bit
   (coarse plaquette trace <= τ) leaves the fine fields inside it weakly coupled. At β = 2.4 the fine plaquette stays near
   0.63 whatever the coarse trace. So a KP expansion "on disordered blocks" cannot use fine variables. It has to use the
   coarse effective theory of the block, and then its uniform-in-boundary convergence is a Dobrushin-Shlosman statement at
   scale 2^n for the true block-spin theory. That is (c) at one scale.
   To leave (c), (d3) needs a coarse-variable statement that comes from z alone. For example: conditional on all
   neighbouring blocks being disordered, the influence of boundary data on a block's coarse observables is bounded by a
   power of z. No such implication is known. It would be the new input.
2. (d2) proves nothing new about z. The chessboard bound P(E_τ on k blocks) <= z^k is exact, but making z(E_τ) small
   requires an UPPER bound on Z(E_τ disseminated) and a LOWER bound on Z. Bond moving gives the first with the strengthened
   weight ρ^4. Jensen gives the second with a weakened weight. Comparing them needs one common parameter, which is the
   Ito-Seiler gap again (board M4). So "where Kadanoff/Tomboulis one-sided bounds live" is accurate, and it is also the
   known obstruction.
Also, M11 measures z at β = 2.4, which tests whether (d) is even numerically consistent. It cannot test objection 1. A
falsifiable test of objection 1: at β = 2.4 on 4^4 blocks, sample two equilibrium boundary conditions, both disordered
in the E_τ sense, and measure the difference of interior coarse-plaquette expectations. If it is O(z) the new input is
plausible. If it is O(e^{-m·2^{n-1}}) independent of τ, (d3) is just finite-ξ decay, i.e. NS.
