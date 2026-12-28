# X81: electric flux sectors in twisted SU(2) on T^3 (small L)

Source read: van Baal, "QCD in a finite volume", hep-ph/0008206, arxiv.org/pdf (Sec. 3.1, 3.4, Fig. 11). Read through a fetch tool that summarises. Its quotes are short and exact, but they come second-hand. arxiv.org e-print download was refused by this session's proxy, so the TeX was not grepped. Eq. (49) (the fractional CS number formula) was not in what the tool returned. 't Hooft NPB153 (1979) and CMP81 (1981) are not on arXiv and were not opened. No lattice papers were checked.

## Verdict
Your first guess is correct. The twist makes the momentum fractional, and it depends on both e and m.

- Eq. (39), READ-AT-SOURCE: |Psi(x+Ln)>_{m,e} = exp(i n.P L)|Psi(x)>_{m,e}, with **P = pi (e x m)/L** (mod 2pi/L). The text calls this a Poynting vector.
- Eq. (38), READ-AT-SOURCE: the colour modes carry fractional momenta r^(a) = (e^(a) x m)/2 in the Fourier expansion (37). e^(a) is the colour unit vector.
- Eq. (40), READ-AT-SOURCE, m = (1,1,1) with Omega_k = i tau_k: E_e = pi |e^(a) x m|/L = **pi sqrt2 / L** for one unit of flux.
- Eq. (32), READ-AT-SOURCE: Omega_k^+ Omega_l^+ Omega_k Omega_l = exp(2 pi i eps_klj m_j / N).
- Eq. (20), READ-AT-SOURCE: Psi(h_k h_1^nu A) = exp(2 pi i e.k/N) exp(i theta nu) Psi(A). This is where the fractional Pontryagin/CS number enters. It sits on the theta side, not the momentum side. Both effects are present.
- The fractional winding of a twisted gauge transform, nu(h_k) = 1/2 when k.m is odd, is READ-AT-SOURCE (Fig. 11 caption). The general form nu = -k.m/N mod 1 ('t Hooft 1981) is FROM-MEMORY.
- Sec. 3.4 says "P_j = 0 whenever m_j != 0 (mod N)". In context this is about the vacuum A=0. It is not about flux states, since for e=(1,0,0) Eq. (39) gives P_2 != 0. That reading is mine.

## Degenerate sectors at small L
**m = (1,1,1)**, READ-AT-SOURCE (Sec. 3.4, Eq. (44)):
- One unit of flux, e.g. e=(1,0,0), has E = pi sqrt2/L.
- Two units, e.g. e=(0,1,1), "is perturbatively degenerate with this". R_2 = 1 + O(g^2).
- Three units, e=(1,1,1)=m, "is entirely due to instanton effects". R_3 = 0 + O(exp(-4pi^2/g^2)).

So 6 of the 7 nonzero sectors are lifted kinematically to |P| = pi sqrt2/L. This is consistent with e x m != 0 mod 2 exactly when e != 0 and e != m (my check). Only e = m stays degenerate with the vacuum, up to fractional-instanton tunnelling.

**m = (0,0,1)**, READ-AT-SOURCE: "energies of electric flux with e_1 and/or e_2 non-trivial are perturbatively lifted"; "states that differ only by the e_3 quantum number are degenerate". So the degenerate pair is e=0 and e=(0,0,1)=m, and the other 6 are lifted.
- Eq. (39) gives e x m = (e_2, -e_1, 0). It is nonzero exactly when e_1 or e_2 is nonzero (my check).
- No energy value for this m was read. Eq. (40)'s sqrt2 is specific to m=(1,1,1). For m=(0,0,1) the colour momenta differ (my computation): (0,1/2,0), (1/2,0,0), (1/2,1/2,0) in units of 2pi/L. So |P| >= pi/L.

## Flat connections
READ-AT-SOURCE: A=0 is the candidate classical vacuum. It is isolated, with no zero-momentum modes, "of zero classical energy despite the presence of magnetic flux".
- Constant gauge transforms h_k preserve A=0 iff k.m = 0 (mod N), Eq. (36) and the text after it.
- When k.m is odd, h_k maps A=0 to a second vacuum with nu = 1/2. Fig. 11 caption: "two isolated vacua, separated by a barrier with height 34.148/Lg^2".

So there is one flat connection up to periodic gauge transforms. It appears as **two centre-related copies**, related by a twisted h_k with k.m odd and fractional CS number 1/2. The e.m-type quantum number (e.k/2 with k.m odd, Eq. (20)) labels the symmetric and antisymmetric combinations. Their splitting is the e=m flux energy, of order exp(-8pi^2/(N g^2)).

Each copy is unique for SU(2) with m != 0 ('t Hooft). This uniqueness is FROM-MEMORY.
