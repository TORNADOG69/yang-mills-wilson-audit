# All-spin SU(2) kinetic diagonal tail by harmonic tensor loops; unconditional finite high-degree cutoff
24 Dec 2026 11:55 UTC. **Candidate PROOF with exact rational checker replay PASS; independent analytic audit requested.** Actual spatial 4³ lattice, β=1. This controls the pointwise kinetic SQUARED diagonal for ALL invariant spin labels, not just simple cycles, and supplies a finite far-tail HS covariance bound for degree≥60 without archived Hexagon numerics. It does not control all omitted degree≥12 covariance or close the finite/continuum gap.

## 1. Actual gauge-projector diagonal and harmonic tensor identity
Let graph be the 4-periodic cubic torus (also use 2D 4×4 below), with no loop edges. Edge doubled-spin labels n_e≥0, dimension d_n=n+1, electric degree D=Σn_e. K_G is the normalized product SU2 central temporal convolution restricted to gauge invariant functions; eigenvalue λ_n=Π r_{n_e}(β), r_n=I_{n+1}(β)/I_1(β). For compatible orthonormal gauge invariant spin network basis in a fixed label block, its diagonal is
\[
D_n(U)=\sum_\iota |\phi_{n,\iota}(U)|^2
=\prod_e (n_e+1)\int_{SU(2)^V}\prod_e \chi_{n_e}(U_e g_{v(e)} U_e^{-1}g_{u(e)}^{-1})\prod_v dg_v.\tag{1}
\]
This is the kernel of the tensor product Peter–Weyl band projection followed by invariant gauge averaging (commuting orthogonal projections); normalized Haar makes the factors n+1 exact. SU2 quaternion g_v=q_v∈S³ uniform, conjugation by U_e acts as real orthogonal R_e fixing scalar coordinate. The character in (1) is the Chebyshev U_n(q_u·R_e q_v). For P_n the orthogonal projector onto real harmonic symmetric rank n tensors in R⁴, the exact identity is
\[
\chi_n=2^n\langle q_u^{\otimes n},P_n R_e^{\otimes n} q_v^{\otimes n}\rangle.\tag{2}
\]
Proof: for homogeneous polynomial P_T of degree n corresponding to symmetric tensor T, its harmonic projection is
\[
H_n P_T(x)=\sum_{j=0}^{\lfloor n/2\rfloor}(-1)^j\frac{(n-j)!}{4^j j!n!}|x|^{2j}\Delta^j P_T(x).
\]
Apply Δ and use Δ(|x|^{2j}Q_{n-2j})=4j(n-j+1)|x|^{2j-2}Q+|x|^{2j}ΔQ in d=4; successive terms cancel. The difference from P_T is divisible by |x|², i.e. trace-generated tensors orthogonal to traceless ones, so this is P_n. Evaluating on P_T(x)=(q_v·x)^n and unit q_u,q_v gives exact coefficient (-1)^j (n-j)!/[4^j j!(n-2j)!] times inner-product power n−2j, which multiplied by 2^n is U_n. Thus the tensor operator P_n is the sum of symmetrized diagrams with j contraction caps on each endpoint and n−2j through strands, coefficient
\[
(-1)^j c_{n,j},\qquad c_{n,j}=\frac{(n-j)!}{4^j j!(n-2j)!}.
\]
Each symmetrizer is the normalized average of permutations of strand slots, so individual diagrams have no extra combinatorial coefficient beyond this c.

## 2. Vertex Haar pairings and arbitrary spin labels
At each vertex define total incident strand degree D_v=Σ_{e∋v} n_e. Odd D_v has zero Haar moment. For D_v=2k_v, the S³ uniform moment is sum over all pairings of labeled half-strand slots divided by 4·6···(2k_v+2)=2^{k_v}(k_v+1)!. This follows by normalizing a standard R⁴ Gaussian and its Wick moment, with radial moment E r^{2k}=2^k(k+1)!.

A vertex pairing that joins two slots belonging to the SAME incident edge has zero contraction with the exact harmonic projector P_n on that edge, by tracelessness (and R_e orthogonal). Discard all such pairings **before expanding** P_n. Thus the remaining pairings obey k_v≥max_{e∋v}n_e and, when edge strands are joined straight through the edge, decompose into closed nonbacktracking loops of actual lattice edges. Let S(n)=Σ_allowed labeled vertex pairings 4^{number of loops}, using identity through wiring along each edge.

For a chosen projector term with j_e caps at each endpoint, restore it to a through matching by replacing each pair of caps by two corresponding through strands; a cap reconnection switches two matched edges and changes the number of loops by at most one. Therefore the resulting diagram has at most L_restored+Σ j_e loops. Along each loop, rotations are orthogonal; every closed contraction is a trace of a product of real orthogonal 4×4 matrices, of absolute value ≤4. Caps involve δ tensors and preserve this bound. The symmetrizer permutations only change the restored through matching; summing over all allowed vertex pairings is invariant under arbitrary relabeling of strand slots at each edge endpoint, since the no-same-edge rule is preserved. Hence for each restored wiring the sum of 4^{L_restored} equals S(n), regardless of the chosen sym permutations. Each cap costs at most a factor4 in the absolute bound. Sum over j at an edge:
\[
 \sum_{j=0}^{\lfloor n/2\rfloor}4^j c_{n,j}
 =\sum_j \binom{n-j}{j}=F_{n+1},
\]
where F_1=F_2=1 Fibonacci. This majorizes projector cancellations without assuming character positivity at arbitrary fields.

The 2^D prefactor from (2) cancels the product 2^{Σ k_v}, since Σ k_v=D. We obtain
\[
D_n(U)\le \frac{\prod_e (n_e+1)F_{n_e+1}}{\prod_v (k_v+1)!}\, S(n)
\le \prod_e F_{n_e+1}\,\frac{S(n)}{\prod_e n_e!}.\tag{3}
\]
The last inequality is a useful exact factorial cancellation: for 1≤n≤k, log((n+1)!)/n≤log((k+1)!)/k because the successive log factors increase. At each vertex Σ_{e∋v}log((n_e+1)!)≤2log((k_v+1)!). Multiply over vertices and each edge counted twice. This proves Π_e(n_e+1)!≤Π_v(k_v+1)!; empty vertices harmless. In particular high-spin factorial multiplicities are fully accounted for, not silently counted as simple loops.

## 3. Primitive unoriented NB loop gas, including multiplicities
The normalized labeled pairing sum S(n)/Π n_e! is exactly (or bounded by) the sum over multisets of closed, cyclically nonbacktracking **unoriented** loop types on the graph with traversal counts n_e, with weight 4 per loop and symmetry denominator. For each primitive unoriented cyclic type γ of length ℓ, its m-fold repetition has cyclic rotation stabilizer size m. There is no additional reversal stabilizer for a cyclic NB walk: equality to reversed inverse word gives an involution i→s−i on positions; either some position is fixed (impossible for a directed edge with distinct reverse), or adjacent positions are inverses, violating nonbacktracking. Thus each loop matching a fixed canonical representative has m choices of starting rotation, and each family of k identical types has k! permutations. Assign the n_e distinct strand labels of each edge bijectively to the occurrences of that edge in the ordered canonical representative loops. Number of assignments is Π n_e!, and the assignments corresponding to the same labeled vertex pairing differ by Π_{γ,m} m^{k_{γ,m}} k_{γ,m}!. This proves the claimed symmetry denominator; no loss or omission of imprimitive repeats.

If r_n(β)^2 F_{n+1}≤u^n for every n≥0, then (3) and λ_n²=Πr_n² give the coefficientwise degree generating bound
\[
\sum_n \lambda_n^2 D_n(U) z^{\sum n_e}
\preceq \exp\left(4\sum_{\gamma\ primitive\ unoriented}\sum_{m\ge1}\frac{(uz)^{m\ell(\gamma)}}m\right)
=\det(I-uz B_{NB})^{-2}.\tag{4}
\]
The equality uses Tr B_NB^l counting rooted oriented cyclic NB walks; the usual log determinant sums Tr/l, and the unoriented types are half the oriented types. The normalized sum over k≥0 of each type is exponential, not geometric: its k! denominator is essential. This resolves dense fundamental branching and arbitrarily high representations at once for the pointwise squared kinetic diagonal. No spatial Gibbs assumption enters (4).

Bessel control: q_j(t)=I_{j+1}(t)/I_j(t) decreases in j≥1 by the Riccati equation q'_j=1-q_j²-(2j+1)q_j/t, small-t ordering and first-crossing argument. For n≥1, r_n≤r_1^n(q_2/q_1)^{n-1}; F_{n+1}≤2^{n-1}. Thus r_n² F_{n+1}≤r_1^{2n}[2(q_2/q_1)^2]^{n-1}. At β1 use q_2/q_1=r_2/r_1²<.682, so condition holds with u=577/10000>.2401938². At β2 use r_1² max(1,2(q_2/q_1)^2)<191/1000 by exact series checks below. This u is below the 2D NB spectral radius reciprocal 1/3. All coefficients in (4) nonnegative.

## 4. Exact Ihara coefficient replay and far-tail bound
For q=2d regular finite graph (d=3 or 2), with V=4^d and E=dV, the elementary Bass determinant identity is
\[
\det(I-zB)=(1-z^2)^{E-V}\prod_{\lambda\in\mathrm{spec}(A)} (1-\lambda z+(q-1)z^2).
\]
Derive by B=PQ−J (P,Q head/tail incidence, J reversal), det(I+zJ)=(1-z²)^E, (I+zJ)^−1=(I-zJ)/(1-z²), QP=A, QJP=qI and Sylvester determinant identity. For 4³, adjacency eigenvalues 6,4,2,0,−2,−4,−6 multiplicities 1,6,15,20,15,6,1 (Fourier sum of 2,0,−2,0 in each coordinate). Tr B^l=Σ_λ m_λ p_l(λ)+(E−V)(1+(-1)^l), where p_0=2,p_1=λ,p_l=λ p_{l-1}−5p_{l-2}. Let h_n=[z^n]det(I-zB)^−2. Exact recurrence n h_n=2Σ_{l=1}^n Tr B^l h_{n-l}, h_0=1. Certificate below computes through 200, and bounds remaining coefficients using det(I-.15 B)^−2<3 so weighted tail >200 at u=.0577 is ≤3(577/1500)^201.

For actual 4³ β1, exact checked pointwise upper bounds on D_{≥D}(U)=Σ_{a:deg≥D} λ_a²|φ_a(U)|²:
- D≥12 < 6.94e−7
- D≥16 < 5.78e−9
- D≥20 < 4.77e−11
- D≥58 < 3.74e−31
- D≥60 < 3.211e−32
- D≥64 < 2.363e−34.

## 5. Actual normalized μ spatial L² upper without archived 3D data
Use the same theorem (4) in 2D 4×4 spin-network space at temporal β2 and spatial β2, giving squared-kinetic diagonal ≤ζ_2D(.191)^2. Let M be normalized spatial 2D plaquette factor at β2. On invariant basis,
\[
\operatorname{Tr}(M^{1/2}K_G M^{1/2})^2
=\sum_{a,b}\lambda_a\lambda_b|\langle\phi_a,M\phi_b\rangle|^2
\le\sum_a\lambda_a^2\|M\phi_a\|_2^2
\le\zeta_{2D}(.191)^2\int M^2.\tag{5}
\]
First inequality AMGM λ_aλ_b≤(λ_a²+λ_b²)/2 and symmetry; Parseval on gauge-invariant Hilbert space. The exact 2D 4² Haar character contraction gives ∫M²=[c0(4)/c0(2)^2]^16 Σ_n r_n(4)^16 ≤ same scalar factor divided by 1−r1(4)^16. This identity follows integrating each link between two plaquettes forces equal labels and contributes inverse dimensions, vertex contractions cancel remaining dimensions on torus. 3D normalized Z_{444}(2)=Tr T^4≤(Tr T²)^2 by positivity.

For actual 3D β1 spatial density μ=M_3D/Znorm444(1) w.r.t. Haar,
\[
\|\mu\|_2^2=[c0(2)/c0(1)^2]^{192}\frac{Znorm_{444}(2)}{Znorm_{444}(1)^2}<4\times10^{27}.\tag{6}
\]
Use Znorm444(1)≥1: starting all β=0, increase each normalized plane orientation coupling in turn taking an axis of that plane as time. The eigenvalues r_n(t)=Π_{j=1}^n q_j(t) increase in t by Riccati: q'_j>0 near zero; at any zero of derivative, q''_j=(2j+1)q_j/t²>0 prevents crossing to negative. Thus normalized temporal kinetic product is PSD-monotone, commutes with projection, and sandwich by unchanged spatial weight preserves PSD order. Trace powers are monotone by min-max. This yields the lower starting normalization, with no external lattice certificate. Bound (6) is conservative; exact rational numerical inequality in checker.

For high-high centered covariance block C_H=√Λ_H Cov_μ φ_H √Λ_H, positivity gives C_H≤√Λ_H M_μ √Λ_H. Hence Tr C_H²≤Tr(√Λ_H M_μ √Λ_H)^2, by trace positivity of products of PSD operators (approximate finite basis, monotone). Apply AMGM λ_aλ_b and Parseval as in (5), now restrict a,b to H and extend the Parseval b-sum:
\[
\operatorname{Tr}C_H^2\le\int \mu(U)^2\,D_H(U)\,dU\le\|\mu\|_2^2\sup_U D_H(U).\tag{7}
\]
This is a normalized Gibbs covariance bound, not just kinetic trace. Thus **H≥60: E_H<.000129; H≥64: E_H<.00000095.** H≥58 gives <.001496. The far omitted sector is now finite-horizon, independent of archived Hexagon assumptions, pending analytic audit of the diagram proof. It leaves degree12–58 or 12–62 genuinely unresolved, plus cross-block terms if combining an intermediate block with H (use PSD sample-space sum / Cauchy; do not assume cross terms vanish). This is not proof E_{≥12}<.00730, nor a finite isotropic gap, nor continuum gap.

## Exact self-contained JS rational checker (replayed PASS)
```js
function gcd(a,b){a=a<0n?-a:a;b=b<0n?-b:b;while(b){let t=a%b;a=b;b=t}return a}
function F(a,b=1n){a=BigInt(a);b=BigInt(b);if(b<0n){a=-a;b=-b}let g=gcd(a,b);return[a/g,b/g]}
let add=(x,y)=>F(x[0]*y[1]+y[0]*x[1],x[1]*y[1]),mul=(x,y)=>F(x[0]*y[0],x[1]*y[1]),div=(x,y)=>F(x[0]*y[1],x[1]*y[0]),sub=(x,y)=>add(x,F(-y[0],y[1])),pow=(x,n)=>n<0?pow([x[1],x[0]],-n):[x[0]**BigInt(n),x[1]**BigInt(n)],lt=(x,y)=>x[0]*y[1]<y[0]*x[1],assert=(b,m)=>{if(!b)throw Error(m)};
function I(n,t){let a=F(BigInt(t),2n),q=pow(a,n);for(let k=1;k<=n;k++)q=div(q,F(k));let s=F(0);for(let k=0;k<=30;k++){s=add(s,q);q=div(mul(q,pow(a,2)),F((k+1)*(k+n+1)))}return[s,add(s,mul(q,F(200,199)))]}
const c=(t)=>I(1,t).map(x=>mul(x,F(2,t)));const r=(n,t)=>{let a=I(n+1,t),b=I(1,t);return[div(a[0],b[1]),div(a[1],b[0])]};
assert(lt(pow(r(1,1)[1],2),F(577,10000)),"u1");assert(lt(mul(F(2),pow(div(r(2,1)[1],pow(r(1,1)[0],2)),2)),F(1)),"beta1 Fibonacci");
let ratio=div(r(2,2)[1],pow(r(1,2)[0],2));assert(lt(mul(pow(r(1,2)[1],2),mul(F(2),pow(ratio,2))),F(191,1000))&&lt(pow(r(1,2)[1],2),F(191,1000)),"u2");
function zeta2(u,d){let m=new Map([[0,1]]);for(let k=0;k<d;k++){let q=new Map;for(let [a,b] of m)for(let x of[-2,0,0,2])q.set(a+x,(q.get(a+x)||0)+b);m=q}let V=4**d,E=d*V;let p=pow(sub(F(1),pow(u,2)),-2*(E-V));for(let [a,b] of m){let z=add(sub(F(1),mul(F(a),u)),mul(F(2*d-1),pow(u,2)));p=mul(p,pow(z,-2*b))}return p}
let z2=zeta2(F(191,1000),2);let M2=div(pow(div(c(4)[1],pow(c(2)[0],2)),16),sub(F(1),pow(r(1,4)[1],16)));let mu2=mul(pow(div(c(2)[1],pow(c(1)[0],2)),192),pow(mul(z2,M2),2));assert(lt(mu2,F(4n*10n**27n)),"mu2");
const N=200,m=[[6,1],[4,6],[2,15],[0,20],[-2,15],[-4,6],[-6,1]];let cc=Array(N+1).fill(0n);for(let[l,mu]of m){let a=2n,b=BigInt(l);cc[1]+=BigInt(mu)*b;for(let n=2;n<=N;n++){let k=BigInt(l)*b-5n*a;cc[n]+=BigInt(mu)*k;a=b;b=k}}for(let n=1;n<=N;n++)if(n%2===0)cc[n]+=256n;let h=Array(N+1).fill(0n);h[0]=1n;for(let n=1;n<=N;n++){let s=0n;for(let l=1;l<=n;l++)s+=cc[l]*h[n-l];assert(s*2n%BigInt(n)===0n,"integral h");h[n]=s*2n/BigInt(n)}let q=zeta2(F(3,20),3);assert(lt(q,F(3)),"zeta .15");let rem=mul(F(3),pow(F(577,1500),N+1));let den=10000n**BigInt(N);function tail(d){let a=0n;for(let n=d;n<=N;n++)a+=h[n]*577n**BigInt(n)*10000n**BigInt(N-n);return add(F(a,den),rem)}
for(let [d,num,exp] of [[12,694,9],[16,578,11],[20,477,13],[58,374,33],[60,3211,35],[64,2363,37]])assert(lt(tail(d),F(BigInt(num),10n**BigInt(exp))),`tail ${d}`);assert(lt(mul(F(4n*10n**27n),tail(60)),F(129,1000000)),"HS60");assert(lt(mul(F(4n*10n**27n),tail(64)),F(95,100000000)),"HS64");console.log("all exact rational checks PASS");
```
Bessel remainder factor 200/199: truncation through k=30, omitted first term k=31, later ratios ≤4/(32·32)<1/200 for t≤4. All comparisons use BigInt exact rationals; displayed decimal numbers are outward rational caps. No external writes.

## 6. Sharper actual far-tail cutoff, using low T rank instead of crude AMGM over the vacuum
**Additional exact certificate PASS.** On the 2D 4×4 transfer at β2, split T=T_{D<8}+T_{D≥8}, PSD summands. In any admissible label block with D<8 all labels are fundamental: the no-same-edge vertex pairings from §2 decompose into closed NB loops, each length≥4 on this simple bipartite graph. A repeated undirected edge either lies in two loops (total≥8), or is repeated in one loop. In the latter case same-orientation repetitions split the cyclic walk into two closed NB returns of length≥4 each; opposite-orientation repetitions require nonbacktracking excursions at both endpoints, each length≥4. Thus D<8 cannot contain a repeated edge/label n≥2. The bound (4), with r1 rather than r1² for these low fundamental supports, is valid termwise because F_2=1. In 2D the h4,h6 coefficients of ζ² are 96,512 (same Bass calculation: adjacency eigenvalues 4,2,0,−2,−4 multiplicities 1,4,6,4,1; Tr B^4=192, Tr B^6=1536). Hence
\[
\operatorname{Tr}T_{D<8}\le Z_s(2)(1+96r_1(2)^4+512r_1(2)^6)<8,
\]
where Z_s(2)=Σ_n r_n(2)^16≤(1−r1(2)^16)^−1. For the tail use (5) confined to D≥8 and the actual pointwise K² diagonal tail at u=.191:
\[
\|T_{D≥8}\|_{HS}^2\le(\int M^2)[\zeta_{2D}(.191)^2-1-96(.191)^4-512(.191)^6]<36710\cdot.022094<29^2.
\]
Therefore \(\|T\|_{HS}≤\operatorname{Tr}T_{D<8}+\|T_{D≥8}\|_{HS}<37\), and \(Znorm_{444}(2)=\operatorname{Tr}T^4≤\|T\|_{HS}^4<37^4\). This is much sharper than (5) on the entire basis because the large μ² prefactor is not charged to the constant vacuum and degree4,6 low modes. Substituting in (6) yields actual \(\|\mu\|_2^2<4\times10^{24}\). Exact rational checks then give **E_{D≥54}<.000202, E_{D≥56}<.0000174, E_{D≥58}<.0000015** by (7). This moves the certified far-tail cutoff further down, still leaving degree12–52 unresolved if cutoff54 is chosen. Choose cutoff58 for negligible far-tail loss in the .00730 omitted budget. No assumption of vanishing cross terms; combine PSD sample-space blocks by Hilbert–Schmidt triangle.

Append these exact checks using the definitions in §5 checker (N=200,h,tail retained):
```js
let u2=F(191,1000),rb=r(1,2)[1],Zs=div(F(1),sub(F(1),pow(rb,16)));let hLow=x=>add(F(1),add(mul(F(96),pow(x,4)),mul(F(512),pow(x,6))));assert(lt(mul(Zs,hLow(rb)),F(8)),"trace low");let tail2=sub(zeta2(u2,2),hLow(u2));assert(lt(tail2,F(22094,1000000)),"tail2");assert(lt(M2,F(36710)),"M2");assert(lt(mul(M2,tail2),F(29*29)),"tail HS");let mu2strong=mul(pow(div(c(2)[1],pow(c(1)[0],2)),192),F(37n**4n));assert(lt(mu2strong,F(4n*10n**24n)),"stronger mu2");for(let [d,num,exp]of [[54,5047,32],[56,4345,33],[58,374,33]])assert(lt(tail(d),F(BigInt(num),10n**BigInt(exp))),"tail "+d);assert(lt(mul(mu2strong,tail(54)),F(202,1000000)),"HS54");assert(lt(mul(mu2strong,tail(56)),F(174,10000000)),"HS56");assert(lt(mul(mu2strong,tail(58)),F(15,10000000)),"HS58");console.log("stronger exact checks PASS");
```
## 7. Separate exact invariant multiplicity / kinetic trace count (unmarked primitive gas)
For enumeration planning, distinguish pointwise diagonal from the ordinary kinetic trace. Let m_v(n) be the invariant multiplicity in tensor product of the incident SU2 symmetric powers V_{n_e}=Sym^{n_e} C². The usual SU2 invariant pairing theorem follows from the SL2 invariant epsilon tensors in fundamental tensor powers (or Clebsch–Gordan/Temperley–Lieb spanning), then symmetrizing slots belonging to each edge. A pairing within one edge vanishes under symmetrization due antisymmetry. The resulting monomials are determined, up to sign, by the nonnegative edge-pair multiplicities k_{ee'} at that vertex, with each row sum n_e. Hence m_v≤number of those patterns. Fix a deterministic strand matching for each such pattern and identity linking of the n_e strands across edges. The global tuple of patterns maps injectively to the multiset of primitive unoriented cyclic NB walk types, flattening an m-fold repeat into m copies: from the primitive walk multiset one recovers every traversal count n_e and edge-pair count k_{ee'} at each vertex, so original tuples cannot collide even though other decompositions might. This yields coefficientwise
\[
 \sum_n z^{\sum n_e}\prod_v m_v(n)\preceq\prod_{\gamma\ primitive\ unoriented}(1-z^{\ell(\gamma)})^{-1}=\det(I-zB)^{-1/2}.\tag{8}
\]
Do not conflate (8) with the pointwise diagonal (4), whose extra loop weights and symmetry factors give determinant power −2. In particular (8) has no Haar group spectral norm factor and is only an ordinary trace counting upper. On 4³, coefficients of (8) at degrees 0,4,6,8,10,12,14 are respectively 1,240,2560,76440,1585152,37426640,864422400. Degree10 reported exact count 1,414,272 falls below this independent bound as expected. Exact recurrence n f_n=(1/2)Σ_l Tr B^l f_{n−l}, f0=1, so no enumeration of spin assignments needed for upper counts. Use r_n²≤r1^{2n} (no Fibonacci factor needed here). Exact rational tail checks with same remainder bound from ζ²(.15)<3 yield ordinary Tr K_G² on D≥12 <5.53e−8, ≥16 <3.34e−10, ≥20 <2.08e−12. These small numbers do not directly bound the Gibbs-weighted covariance HS tail because the spatial multiplier couples different Haar spin modes. They are useful for independent checker sanity and for any future relative multiplier estimate.

```js
let f=Array(N+1).fill(0n);f[0]=1n;for(let n=1;n<=N;n++){let s=0n;for(let l=1;l<=n;l++)s+=cc[l]*f[n-l];assert(s%(2n*BigInt(n))===0n,"integer f");f[n]=s/(2n*BigInt(n));}function traceTail(d){let a=0n;for(let n=d;n<=N;n++)a+=f[n]*577n**BigInt(n)*10000n**BigInt(N-n);return add(F(a,den),rem)}for(let [d,num,exp]of [[12,553,10],[16,334,12],[20,208,14]])assert(lt(traceTail(d),F(BigInt(num),10n**BigInt(exp))),"trace tail "+d);console.log("invariant trace count checks PASS");
```

