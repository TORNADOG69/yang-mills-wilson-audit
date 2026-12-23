# Additional actual cavity recovery from nearest-transition groups

## Statement
Use a smooth binary SOS component C (no checkerboard, nondegenerate even ambient torus), full actual Wilson lattice beta=1.12, and the earlier R,C,Q decomposition and diagonal graph G (N edges), count R4 of alternating horizontal exterior plaquette rows. Let K be any matching of raw C edges such that no horizontal size-four transition row contains two opposite selected edges. Let S be their endpoints. Let G'=G induced on vertices outside S, with N' edges, and let I be any forest of G', M edges. Then
 Z_R/Z_full ≤ Z_C^−1 z0^(|D\\C|−|Q|−M) exp[βr²(N'−M)+βr^4 R4 − .14 |K|],
where z0=2I1(beta)/beta and r=I2(beta)/I1(beta). This is a new actual denominator bound for every smooth binary C; it does not establish a full support sum or source correlation.

In particular choose K from eligible C edges with both endpoints diagonal degree zero. Then G'=G unchanged. With E_good their number, one can choose |K|≥E_good/10, yielding the preceding forest restoration times exp(−.014 E_good). One can instead average over ten color-class choices of all C edges (not restricted to zero diagonal degree), using their respective G' and forest sizes. This offers a local variational upper pressure, not yet evaluated.

## Ten matching classes

Raw C vertices lie in the x,y,z coordinate three-space at fixed w=0. C raw edges have directions x,y,z only. Fix positive orientation of each raw edge. For x-directed edges color by parity of starting x and y (4 classes); for y-directed edges parity of starting y and x (4 classes); for z-directed edges starting z parity (2 classes). All ambient periods even ensure colors periodic. Within a class no adjacent parallel edges share vertices by alternating starting parity; edges of differing direction are in differing classes. For any horizontal square, two opposite x edges differ y parity, and two opposite y edges differ x parity. Thus no class contains both opposite edges of a horizontal size-four row. Restrict to any eligible edge subset; largest class has ≥1/10 its edges. For full C, E=2F, so average class size F/5.

## Group selection, orientation and exact Haar normalization

Every omitted p whose transition row equals endpoints u,v of selected raw C edge e has exactly one C link, namely e. Indeed size-two row is from one or three C edges, or two adjacent C edges; the latter is a diagonal pair, not nearest neighbor. Three C edges have their missing non-C link as endpoint pair, so cannot be selected C edge. Nondegenerate raw lattice gives unique nearest edge for a given endpoint pair. Select ALL omitted p with row e. There are exactly the two w± normal plaquettes among them (C w=0, no other C links on them); there are at most four total because each C edge in a smooth closed surface has exactly two of the six incident elementary plaquettes already in C. No Q shares this row (Q all-on-C has zero row).

Orient the plaquette trace so the common C link has matrix A_e from u to v. Under C-only gauge g, selected p trace is 1/2Tr(g_u A_e g_v^−1 B_p) with B_p outside path product fixed at original fields. Sum over p in its group is trace of same product with quaternion matrix B=Σ_p B_p (real quaternion space), norm b=|B|≤4. Integrating independent Haar at either endpoint gives z0(beta b)=2I1(beta b)/(beta b), with z0(0)=1. All selected groups are disjoint endpoint pairs, and are disjoint from vertices of selected diagonal forest I. Thus their full selected exponential expectation is exactly z0(beta)^M ∏_{e∈K} z0(beta b_e) conditional on original retained fields. Tilt by these factors: each diagonal forest component retains earlier path law and simultaneous center flip; each nearest group is an independent two-vertex law invariant under joint center flip. Other isolated vertices Haar.

## Omitted-row conditional mean

As previously, an omitted diagonal edge entirely in G' has mean zero if endpoints in distinct tree components, otherwise |Ew|≤r² by path length≥2. An omitted diagonal edge touching selected nearest endpoint has mean zero because its two same-parity endpoints cannot be the two vertices of one selected nearest group (opposite parity); they are in independent components. Thus penalty uses N'−M only.

Any remaining size-two nearest transition row joins opposite parities. It cannot lie within a diagonal forest component, and if it joins the endpoints of a selected nearest group it would have been selected already. Hence center flip gives zero.

Any size-four row is a horizontal non-top square with opposite C edges, as proven in forest proof. If any vertex belongs to selected nearest group whose other vertex lies outside its four vertices, center flip gives zero. If a selected nearest group wholly inside row, it must be one of its two opposite C links. The other pair of row vertices have opposite parities and cannot belong to a diagonal component together. They cannot form another selected nearest pair by hypothesis. So a component center flip again gives zero. In all remaining cases the old bound |Ew|≤r^4 applies by two independent parity forest paths, each length≥2 (the alternate row has no selected diagonal edge joining its opposite corners). Conditional Jensen yields omitted exponential expectation ≥exp[−βr²(N'−M)−βr^4 R4] under the selected tilted gauge law.

## Uniform actual group normalization

Fix selected edge e and one endpoint v. In the actual positive base law μ_{R+C+Q}, condition on all raw fields except the two outgoing w+ and w− links from v. These links cannot occur together on an elementary plaquette (w period≥6). Their conditional densities are independent vMF on S³, each with parameter β times a staple vector from retained R plaquettes. Each outgoing link has six possible staples in xyz directions; for every C link incident at v, the corresponding w-normal plaquette touches C link and is removed from R. It cannot belong to C or Q, both containing only C links. So ≤6−deg_C(v) retained staples. Every smooth binary surface mesh has raw graph degree at least three at each surface vertex: incident plaquettes form a simple circular link, with at least three distinct raw outward directions (two would force two plaquettes of same corner on a simple nondegenerate lattice). Thus parameter ≤3β.

For a vMF quaternion U with parameter length t, mean norm r(t)=I2(t)/I1(t); this is increasing (derivative of aligned mean is variance). Therefore centered squared norm E|U−EU|²=1−r(t)²≥1−r(3β)². Each of the two w± group terms uses its corresponding outgoing link at v exactly once (possibly inverse), and no other group term uses either link. Conditional on rest, each term is a real orthogonal transformation of its quaternion variable, retaining centered variance; the two terms independent. Thus
 E[|B|² | rest] ≥ 2(1−r(3β)²).
This holds for arbitrary other same-row terms, with no assumption of favorable alignment, independent original exterior staples, or Wilson loop sign.

Bessel recurrence I1(t)−I3(t)=4 I2(t)/t and positive-series bound I3/I2≤t/6 imply r(t)≥t/(4+t²/6). Since log z0'(t)=r(t), integrate:
 log z0(t)≥ 3 log(1+t²/24)≥6(t²/24)/(2+t²/24).
Setting t=βb and b≤4 gives log z0(beta b)≥ [β²/(8+(8/3)β²)] b². At beta28/25, rational Bessel bounds establish r(3β)<.605, hence
 E log z0(beta b) ≥ [β²/(8+(8/3)β²)] 2(1−.605²) > .14.
Average full conditional gauge-restoration product over original base law and apply Jensen to sum log z0(beta b_e). No joint independence of groups under original retained fields needed. This proves advertised restoration.

## Further local pressure formulation
The forest of any induced graph G' may be chosen size M≥Σ_{v outside S} d'(v)/(d'(v)+1), by random-order forest proof. The combined logarithmic recovery is
 Σ [log z0+βr²] d'/(d'+1) −βr² N' +.14 |K|−βr^4 R4.
The best among empty matching or ten whole color classes is valid for each C. The zero-degree matching variant saves an independent factor exp(−.014 E_good) without any change to previous forest contraction constants. All geometric quantities are finite-range local. Full binary entropy still unresolved; no claim for marked sign ratio or continuum.