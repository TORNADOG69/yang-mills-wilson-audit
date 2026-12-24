# Neutral rank-capped pressure ascent on exact same-row balanced semigroups
2026-12-24. New conditional improvement of 2026-12-24-r7-neutral-rank-capped-elongated-pressure-bootstrap.md. Rather than every rectangular side in an octave-wide spatial window, uses just 8 near-cubic synthetic shapes at each balanced halving scale, regardless divisibility of actual accepted periods. No projected axis rotation, no full gap/dominance, no Casimir premise. NG and one finite pressure/MI base still OPEN.

## 1. Actual row and scale choice
Actual n=P/a = L_p D_N integer, actual beta_{N,p} same across every synthetic shape. Fix integer c>=8, physical t0>0; let m=ceil(c t0/a). For actual n>=m, choose k largest integer >=0 with ell0=floor(n/2^k)>=m. For i=0,...,k define ell_i=floor(n/2^(k-i)), b_i=ell_i+1, T_i=2 floor(ell_i/(2c)), integer even. Thus ell_k=n; ell0 in [m,2m-1]; aT0>=t0-2a; ell_i>=c T_i; ell_{i+1} is 2ell_i or 2ell_i+1; b_{i+1}<=2b_i; T_{i+1}>=2T_i. At fine a require ell0>=100 and T0>=3. Thus base physical times about [t0,2t0] (up to O(a)), base spatial sides about [c t0,2c t0] and differ mutually by at most one lattice spacing. No divisibility hypothesis (actual construction L_p integer multiple of four and each integer divides infinitely many original L_p; extraction could discard divisible subsequences, so no reliance on this fact).

Let W_i={ell_i,b_i}^3 and S_i={r ell_i+s b_i: r,s nonnegative integers, r+s>=1}. Every n in W_{i+1} has each side in S_i, because ell_{i+1},b_{i+1} each lies among 2ell_i,ell_i+b_i,2b_i. Each chosen side length≤2b_i. All Wilson partitions use actual row coupling, periodic shape, unprojected all-axis trace exactly.

Inputs on sufficiently late p and sufficiently fine a<=a0 depending on p:
- NG-chain: neutral transfer physical gap >=m0>0 on each W_i (i=0,...,k), uniformly all these rows and i. Includes actual final cube. No charged ground energy lower bound required.
- BASE: neutral log relative trace at time aT0 bounded by C0 for each n' in W0, constants independent p,a. Can instead bound projected doubled-cut mutual information by C0 via exact log neutral trace <= I_J from 2026-12-24-r7-neutral-thermal-trace-via-weak-cut-entropy.md. This is a compact physical base octave, only near-cubic transverse shapes, time about 1/c of side.
- Let mu_gap=(1-8/pi²)(1-exp(-a0 m0))/(2a0)>0 from audited real-character rigidity and A_c=1/(1-6/(c-1)), B_c=8(101/100)^3 A_c; take e.g. c13, B=17>=B_c. Choose L>=B_c max(log9,log8+C0) and mu_gap(t0-2a0)>=L. C0 finite but this compatibility is an additional premise, not implied by arbitrary bound at arbitrary t0.
For c13 A=2, B_c≈16.4848, B=17 rational, minimal L=17 log9≈37.3528 (use 38). For c25 A=4/3, B_c≈10.9899, B=11 (minimal L≈24.1695). Compared with earlier wide-window L281 for c13 this is smaller by ~7.5.

## 2. Exact semigroup-restricted extensivity
At each fixed scale drop subscript i; write ell,b=ell+1,T with ell>=cT. Define Z_n(M)=Tr T_n^M unprojected, E0(n)=-log Perron eigenvalue in lattice units, R_n(M)=exp(M E0(n))Z_n(M)>=1. For fixed transverse B,C and side x, let zeta(x;B,C)=x e(B,C)-E0(x,B,C), e=lim_{L->infty} E0(L,B,C)/L. Previous self-contained proof from unprojected all-axis positivity/rotation gives zeta>=0, nonincreasing, and zeta(T;B,C)<=log R_{(B,C,ell)}(T)/(ell-T). These facts hold on all integer shapes; no gap or projection assumed. Source: Bhattacharjee et al. https://www.preprints.org/manuscript/202611.1282/v1, Lemma28, Prop21(ii), Prop26; present semigroup restriction is new.

Fix large cutoff Msize>=b. Define f_Msize maximum log R_n(T)/V(n) over n in S^3 with sides <=Msize. Finite nonempty. Let g maximum density on W={ell,b}^3. Choose representation of each side as sum of pieces ell or b (exists by S). Split along each direction to get subboxes all W. Any nontrivial cut A=a1+a2 has both a1,a2∈S and >=ell, all intermediate lengths ≤Msize and in S, and transverse B,C∈S. The exact tube comparison at ell (itself in S) gives
   single vacuum defect <=2 zeta(T;B,C)
          <=2 ell/(ell-T) f_Msize B C.
Number of cuts along A≤A/ell. Sum over 3 axes, weighted cross sections partition as before: total vacuum defect <=6 f_Msize V/(ell-T). Multiplying by T and using ell>=cT gives <=6 f_Msize V/(c-1). Repeated unprojected Z subadditivity plus vacuum normalization and leaf densities <=g then yields
   log R_n(T)/V <=[6/(c-1)] f_Msize+g.
Max over family f_Msize, rearrange, extend Msize to cover arbitrary S^3. Hence log R_n(T)<=A_c g V(n) for all n∈S^3. No need to compare partition functions of different projected axes. No assumption of actual cube pressure at all arbitrary shapes: only W controls S^3, not every integer length. It suffices because of exact inclusion W_{i+1}⊂S_i^3. No problematic round-up of actual period or change of coupling.

## 3. Rank-capped ascent with balanced constants
At base T0 even neutral trace dominates every sector trace by positivity of the corresponding twisted trace. Thus full log R(T0) <=log8+C0 throughout W0. Set F0=A_c(log8+C0)/ell0³ and y0=(2b0)^3 F0 <=B_c(log8+C0)<=L. Semigroup extensivity gives log R_n(T0)<=F0 V for n∈S0^3.

Assume log R_n(T_i)<=F_i V on S_i^3 and y_i=(2b_i)^3 F_i<=L. Each n∈W_{i+1} belongs to S_i^3 and has V<=(2b_i)^3, hence log R_n(T_i)<=y_i. NG-chain at this n gives at most eight states below mu_gap (real electric-character argument) and high physical energies >=mu_gap. Therefore
   R_n(T_{i+1}) <=8+exp[-mu_gap a(T_{i+1}-T_i)] R_n(T_i)
                <=8+exp[y_i-mu_gap a T_i].
Every such n has V>=ell_{i+1}³. Semigroup extensivity at i+1 permits F_{i+1}=A_c log[8+exp(y_i-mu_gap aT_i)]/ell_{i+1}³. Therefore
   y_{i+1} <=8 A_c(b_{i+1}/ell_{i+1})³ log[8+exp(y_i-mu_gap a T_i)]
            <=B_c log[8+exp(y_i-mu_gap aT_i)]<=B_c log9<=L.
Last bound uses aT_i>=aT0>=t0-2a0 and chosen compatibility. Finite induction all scales.

Final actual n=(ell_k,ell_k,ell_k), R_n(T_k)<=exp(F_k ell_k³)<=exp(L/8). Since aT_k<=P/c, for Qhigh=1_{H>=mu_gap},
   Tr(exp(-P H) Qhigh) <= exp[L/8 -mu_gap(1-1/c)P].
In particular gives bounded actual neutral NT at even t≈P/2 by monotonicity, or directly the high-trace input needed in accepted arity-four proof. Low charged near-vacua may survive; no full vacuum dominance. Together with previously audited NG rigidity and actual filtered arity-four/source normalization, yields conditional #210 q and even all-cluster gap with suitable accepted dictionary. Those conclusions still conditional on NG-chain and BASE.

## 4. Comparative value and exact limits
This is not a proof of the physical gap or pressure input. It shrinks the required set of synthetic NG rectangles and base entropy boxes from all sizes in broad ranges to eight near-cubic transverse shapes at each balanced scale. Base time-window depends on actual P but remains in a compact physical octave; could be evaluated using one uniform box family over that octave. This does NOT assert the original 1/2-aspect pressure window suffices: time is much shorter than side (at least c~13), as in the physical mechanism of external Prop26. No claim that a single fixed physical t0 exactly aligned independent P suffices; balanced construction deliberately picks aT0 in approximately [t0,2t0]. If need strictly one fixed t, use earlier broader-window result. Counterexample to dropping base still same decoupled product spins with uniform NG and divergent UV entropy. NG at every required synthetic size remains a real unproved dynamical input. No PR requested; checkpoint for independent audit.


**Independent review:** Independent audit PASS balanced semigroup extension, rank-eight recurrence and final bound under actual NG-chain and base entropy hypotheses. No actual NG/base proof.

