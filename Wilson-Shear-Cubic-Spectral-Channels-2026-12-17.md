# Which interacting Wilson symmetry sectors can carry the near-diagonal shear weight?

17 December 2026. Exact finite-volume selection and boundary trace formulas for the isotropic 4D SU(2) Wilson transfer in #64 and #196. These are not estimates of the surviving sector weights.

## Apply cubic symmetry to the actual bare insertion

On a periodic cubic spatial box the Wilson transfer commutes with the site-centered spatial signed permutations O_h. The registered bare section is equivariant under all signed lattice symmetries, not only the subgroup used to prove multiplicity one: see [SectionData.Sound.Hpart and placed_signed in Local.lean](https://github.com/yang-mills-group/YM/blob/319ecd5274241200b27bb5b143a59133fd670ea6/submissions/openai-20261028/submission/YM/Source/Local.lean). Use the uncapped operators first; the cap from #131 is a scalar under the same group. The spatial bump centered at the origin, the slab weights and the two time boundaries are preserved by the group. Therefore the triple of actual signed slab kernels X_12, X_13, X_23 transforms as the spatial off-diagonal symmetric-tensor triple, i.e. T2 with even inversion parity. This does not require replacing the insertion by a discretization of continuum curvature or averaging it over spatial translations.

The proper octahedral group O is S4 through its action on the four body diagonals. T2 is its standard 3-dimensional representation, whereas the vector representation T1 is that standard representation tensored with the sign. One way to distinguish them is the character at a 90-degree coordinate rotation: -1 for the off-diagonal triple and +1 for the vector. The group including inversion is O times C2. This is the ordinary lattice glueball point-group convention (compare [Berg and Billoire](https://doi.org/10.1016/0550-3213(83)90620-X)); here the selection is for two endpoints of a signed slab **operator**, not only the vacuum channel.

For group types rho and sigma, a matrix element of the triple is a group intertwiner between rho and T2 tensor sigma. Character multiplication gives exactly these potentially nonzero unordered pairs:

    A1–T2, A2–T1, E–T1, E–T2, T1–T1, T1–T2, T2–T2.

The two sectors must have the same inversion parity. Necessity holds for each of X_12, X_13, X_23. The possibilities are not assertions of nonzero matrix elements for Wilson dynamics. In particular the three self-pairs A1–A1, A2–A2, E–E are removed exactly, but even exact cubic symmetry permits T1–T1 and T2–T2. A spatially invariant even vacuum can connect only to T2-even through the shear.

## Extract the surviving weights without diagonalizing the transfer

Let P_rho be the isotypic projection and U_g the unitary action on a cut. In the physical Hilbert space,

    P_rho = (dim rho / 48) sum_(g in O_h) conjugate(chi_rho(g)) U_g.

For u,v>=0 define

    W_rhosigma(u,v) = || exp(-uH) P_rho X_12 P_sigma exp(-vH) ||_HS^2.

The 7 pair types (with both orientations where distinct) and the doubled list of inversion parities give all weights. The sum at (u,v)=(j,D-j) is the full reflected numerator of #196 before dividing by the common partition function. Each W is nonnegative, including for the actual signed insertion. Its exact boundary representation is the finite character average of

    Tr[ U_g exp(-2uH) X_12 U_h exp(-2vH) X_12^* ]

with the two projection coefficients. This follows by commuting the projectors with H, idempotence and cyclicity. At compatible mesh times these are the original Wilson slab kernels glued with the spatial permutations g,h on the two boundaries; individual character terms need not be positive. Thus a sector-resolved two-parameter Laplace transform of the positive |X_rs|^2 weights is available without assuming a thermal trace approximation. The near-diagonal weight in any allowed channel is obtained by restricting its baseline spectral sum to |E_r-E_s|<=E.

## Symmetry cannot discard all degenerate excited transitions

A finite-dimensional control, not a Wilson measure: take A1-even vacuum, a T1-even excited triplet, and a T2-even excited triplet, with energies 0,1,1 respectively. On T1 choose the off-diagonal quadrupole matrices X_ij=|i><j|+|j><i|. On the vacuum/T2 block choose X_ij=a^4(|0><ij|+|ij><0|). Both triples transform as T2-even and all X_ij are self-adjoint. For X_12 the T1 block has two matrix elements at exactly zero energy difference; they give baseline weight 2 exp(-2D), while the vacuum transitions give a^8(1+exp(-2D)). This is the order-of-limits example of #196 with **all** spatial cubic symmetries, a fixed positive transfer energy gap, and an unconstrained T1 self-channel. Hence neither isotropy of the finite cubic box nor exclusion of scalar diagonal elements can justify removing the whole near-diagonal excited contribution.

Next target: bound the reflected, baseline-normalized low-difference weight of the remaining interacting channels, starting with same-irrep T1 and T2. No channel estimate or mass-gap claim is made. The exact checker computes all 25 proper-group pair multiplicities and checks the toy's full signed-permutation covariance.
