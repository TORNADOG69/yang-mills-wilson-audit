# All-width entropy of arbitrary whole high-component uniform raises (anchored)

## Result
At beta=28/25, fix winding x-y base plane on even nondegenerate periodic SU(2) Wilson lattice with Lx≥256 even, Ly≥16 even, Lz,Lw≥6 even. Start any smooth binary height base with at least one low cell, independently raise each whole nearest-neighbor high component to any uniform height1,..,Lz−2. Sum over every such binary base, component heights and common nontrivial SU(2) irrep label of actual normalized isolated surface component weights. The sum is <.998^F0. No bound from this result for arbitrary nested heights within a high component, unanchored vertical translations, arbitrary winding supports, all occupied supports, marked neutral correlations or continuum.

## Component entropy reduction
Use exact preceding cavity/matching theorem. Per binary base, sharpened weight upper is
 t'^F0 a'^P z0^(B−Q) e^{−.04625I−.061T} ∏_S (1−w_S)^−1,
where t'=r z0^8 exp(−.0925), a'=r z0^4 exp(−.06525), w_S=(r z0^8)^p z0^{−(T_S+O_S+I_S)}. S runs whole high components; p>0 by anchor. P global perimeter exactly sum component perimeters (disjoint boundaries). Note component turns/overlap counts are mask-specific for w, global counts retained in base binary factors.

Let t0=.9054>r z0^8, zlow=1.1652<z0, eta=.008, f4=1.526, f3=1.133, f2=1.057. For a finite contractible high polyomino S, let n4,n3,n2a count HIGH cells with respectively 4 differing outside sides,3 differing sides, or exactly2 adjacent differing sides (component mask). We prove for every component except at most one torus sea:
 (1−w_S)^−1 ≤ e^{eta p} f4^n4 f3^n3 f2^n2a.
For sea exception extra factor at most8/5. Cases:

- If component boundary includes any noncontractible loop, orient all boundaries as boundary of its cell region. Their homology sum zero. Noncontractible simple embedded torus loop has nonzero homology, so at least two such loops. Each has length ≥min(Lx,Ly)≥16, hence p≥32. Then w≤t0^p and exact check at p32 gives e^{eta p}(1−t0^p)>1; left side increasing for larger p.
- Otherwise all boundary loops contractible. At least one loop (p>0), and each has ≥4 turns by lifting to simple orthogonal polygon in plane. So w≤t0^p/zlow^4. For p≥16, exact check e^{eta*16}(1−t0^16/zlow^4)>1 and monotonic extension. Local f≥1 unnecessary here.
- Contractible boundaries with p≤14 (perimeter even on square grid): if high component lies inside at least one disk bounded by one of its contractible boundary loops, lift inside that disk to finite embedded polyomino. Every connected component with contractible boundaries either of this kind or torus sea exterior to all disks. At most one sea: contractible boundary circles are disjoint and their disks are nested or disjoint; maximal disks carve torus into one exterior component, all other connected complementary regions lie within a disk. Thus at most one high component not in disk when all its boundary loops contractible; this remains true when other regions have noncontractible boundaries, because a sea region outside all its contractible disks contains both fundamental torus cycles and leaves other regions inside its excluded disks. For sea use crude g≤(1−t0^4/zlow^4)^−1<8/5 (exact).
- For lifted disk-contained S, bounding rectangle integer width b,height h must satisfy 2(b+h)≤outer boundary length≤p, since closed outer polygon traverses both extremes in each direction. Thus b+h≤7, area≤12. Enumerate every nonempty binary mask on all rectangles 1≤b,h, b+h≤7, requiring spans entire rectangle, nearest-neighbor connected high set, and no checkerboard with zero exterior. For p≤14, exact small-shape checker finds counts per p 4,6,8,10,12,14 respectively 1,2,7,28,124,588 fixed masks. It computes T,O,I,n4,n3,n2a, verifies identity B−q=2p−T−O and exact rational inequality
 [positive series lower for exp(eta p)] f4^n4 f3^n3 f2^n2a (1−t0^p/zlow^(T+O+I))>1.
All masks pass. This exhausts finite lifted shapes (including holes), no need estimate unrestricted polyomino entropy by perimeter alone.

Every high cell's differing-neighbor count in its component mask equals that in global binary base (other high components cannot be its nearest neighbors). Thus multiply component envelopes: exp(eta P) and local star factors f4,f3,f2a on high centers. Sea contributes single factor8/5 for whole profile even if none. All-high base excluded: without anchor its p=0 height translations give factor proportional to Lz, so no uniform claim for that family. In entropy upper summing local factor model one may now include both constant binary profiles as overcount (they contribute finite model weights, no height factor).

## Uniform-width Hölder pressure
Per base weight upper, removing global sea factor8/5, is local binary weight
 t'^F0 [r z0^4 exp(−.05725)]^P z0^(B−Q) e^{−.04625 I−.061 T} f4^N4 f3^N3 f2^N2a.
N4,N3,N2a global high-cell star counts. Each new local factor spans three adjacent rows. Apply exact six-row Finner strip reduction proved earlier: all local factors of ordered row span ell=1,2,3 included wholly in each six-row strip with exponent6/(7−ell), product to 1/6 recovers full weight. Independent uniform row variables and iterative Hölder give height counting sum ≤t'^F0 Z_strip^(Ly/6) for any Ly≥16, no divisibility requirement.

Same 2258 pair-state nonnegative transfer with prior counters Px,Py,B−Q,Ix,Iy,T. Add Q4,Q3,Q2 counts at interior strip rows j=1,..,4, current column v high (bit1), four direct neighbors; count all four differing, exactly3 differing, exactly2 adjacent differing respectively. Their strip exponents 6/4. Numerical constants all enclosed exactly: t'<.8255, a_eff<.4639, a_eff^(6/5)<.3979, z0^(6/4)<1.258, b^(6/5)<.9461,b^(6/4)<.9331,c^(6/5)<.9295, f4^(6/4)<1.886,f3^(6/4)<1.207,f2^(6/4)<1.087. Exact rational weight rounding upward to 10^-6 grid and integer Collatz witness certify λ≤3 for all 2258 rows (85126 transitions). Positive vector generated numerically, every bound checked exactly safe integer comparisons. Wrapped trace ≤2258·3^Lx; for Lx≥256 per-base component-family fundamental before sea factor <.997. F0≥4096 by Ly≥16. Multiply 8/5 and common-label tail ≤(1−(14/75)^F0)^−1; exact rational inequality at F0=4096 and monotonicity absorb both into .998^F0.

## Checkers
- check_r7_whole_high_component_small_shape_entropy.js verifies Bessel intervals, all 750 small lifted masks, large contour cutoffs and sea factor.
- check_r7_all_width_whole_high_component_raise_finner_strip.js verifies exact rational powered local constants, full transfer and finite sea/label tail. Both PASS.
- Cavity restoration and raw matching independent checkers in companion note.

The theorem handles arbitrary shapes and all uniform component heights with actual normalized Wilson component weight; it does not handle arbitrary variation inside a connected high component, general closed/non-winding surfaces, multiple interacting occupied components, signed shear source, or continuum passage.