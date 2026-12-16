# A uniform tree-level upper bound for the iterated comb action

Follow-up to draft #172. The linearized isotropic four-dimensional comb action obeys
`W <= Q_n <= (pi/2)^12 W` for every depth n and every compatible periodic volume.
Here W uses unweighted counting measure in lattice units. The constant is deliberately
not sharp. This closes the existence of an all-depth upper comparison at tree level;
it does not prove the proposed 12.5 constant, exponential locality of Q_n, an
interacting renormalization step, or the normalized physical shear estimate of #64.

## Proof

Work per Lie-algebra component. Let d be the forward difference, and write L=2^n. The
one-step linear comb map is equivalent, modulo a coarse gradient, to the operator
which averages the straight two-link segment over the 16 offsets r in {0,1}^4.
Indeed, the paths connecting the ends of each straight segment to the block roots
contribute K(b)-K(b+e_i) for a single scalar root-to-offset average K.
The straight-segment rule sends a fine gradient d phi to the coarse gradient of
the box average of phi, by telescoping the segments. Hence it acts on the quotient
by gradients. Induction now gives the L-step straight-segment rule on that quotient:

    (B_L a)_i(b) = L^-4 sum_{r in [0,L-1]^4} sum_{s=0}^{L-1}
                            a_i(L b + r + s e_i).

For the induction, concatenate the two consecutive length-L segments and combine the
offsets as r+L t, t in {0,1}^4. Periodic wrap is included. Also, the *actual* linear
comb sends d phi to d_c(phi restricted to the block roots); in the iterated map the
roots are L b. This restriction is onto, so a gradient error in a trial lift can be
corrected exactly without changing its fine curl.

At a coarse momentum k in [-pi,pi]^4 choose only the fine alias p=k/L and set

    g_j = L^-1 sum_{s=0}^{L-1} exp(i p_j s),  G = product_j g_j.
    a_i(y) = [x_i/(L G g_i)] exp(i p.y).

The straight-segment output is precisely x_i exp(i k.b). Every factor is nonzero:
`|g_j| = |sin(k_j/2)|/[L |sin(k_j/(2L))|] >= 2/pi`, using the continuous value
1 at zero. The fine curl amplitude is

    (d_f a)_ij = [(exp(i k_i)-1)x_j - (exp(i k_j)-1)x_i] / (L^2 G g_i g_j),

because exp(i k_j)-1 = L g_j (exp(i p_j)-1). Each coarse site has L^4 fine
sites, exactly canceling the L^-4 after squaring. Thus the fine quadratic action
per mode is bounded by (pi/2)^12 times the coarse Wilson action, independently of
depth. The zero-frequency harmonic field has a constant lift with zero curl. The
chosen aliases for distinct coarse Fourier modes are distinct, so sum by
orthogonality. For real targets take the real part of the complex lift (including
its gradient correction); taking the real part does not increase energy, including
at Nyquist points. Infimizing over the fine fiber proves the upper bound.
The lower bound is #172's block-spin Stokes estimate iterated across scales.

## Scope and check

This is a direct trial lift for the normalized Fourier comparison, not a statement
that the trial lift has a local real-space kernel. It does not show uniform
strip analyticity or row sums for the actual Schur complement. The natural next
test is to bound that complement's complex-momentum continuation using the full alias
sum, without replacing it by this lowest-alias upper witness. Interacting large
fields and physical-unit exponential decay for #64 remain unproved.

The analytic treatment of Gaussian multiscale gauge-field propagators has established
precedents, e.g. T. Bałaban, CMP 95 (1984), 17–40,
https://doi.org/10.1007/BF01215753. The claim here is the explicit comparison for
the present comb, not priority or a claim that the two block definitions coincide.

Reproduce the symbol and normalization diagnostics using the Python standard library:
`python3 check_wilson_all_scale_tree_upper_20261216.py`.
The numerical tests are not the proof.
