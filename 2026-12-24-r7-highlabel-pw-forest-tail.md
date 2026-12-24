# High-label conditional Peter–Weyl bound, forest compression and D=12 tail fragment (2026-12-24)

**Scope. PROVED:** finite 4³ spatial SU(2) Wilson law at beta=1, actual normalized measure. No continuum, no full omitted-tail covariance assertion. The kinetic eigenvalues on gauge-invariant Peter–Weyl labels are lambda_n=product_e r_{n_e}(1), r_j(k)=I_{j+1}(k)/I_1(k). For each admissible multi-label n, mode multiplicity d(n)=product_v dim Inv(tensor of the incident irreps) and total degree D=sum n_e. Haar-orthonormal vectors of this label span F_n. Spatial weighted centered Gram block is G_nm=sqrt(lambda_n lambda_m) Cov_mu(F_n,F_m), with actual normalizing partition function included in mu.

## 1. Exact conditional PW attenuation

Each raw spatial link has conditional density rho_k(u)=exp(k Re Tr(u)/2)/normalized Z(k) after a left/right staple rotation, with 0<=k<=4. For a single PW irrep band n, let f(u)=Tr(C* D_n(u)), d_n=n+1. Then

E_rho |f|² <= M_n(k) E_H |f|²,
M_n(k)=sum_{l=0}^n (2l+1) r_{2l}(k).

This is sharp for centered rho, since equality is attained by a scalar C (character). Proof: expand central rho as sum_m d_m r_m chi_m. In D_n tensor conjugate D_n, Clebsch–Gordan summands V_{2l} are multiplicity one; Schur integrates chi_{2l} against the representation to P_l/d_{2l}. Thus E_rho|f|²=sum_l r_{2l} Tr[P_l(C* tensor C^T)]. By HS Cauchy–Schwarz on P_l and tensor factors X=C* tensor I, Y=I tensor C^T,

|Tr(P_l XY)| <= sqrt[Tr(P_l XX*)Tr(P_l Y*Y)] = (2l+1)||C||_F²/d_n.

Both partial traces of P_l are scalar by Schur. Haar norm is ||C||_F²/d_n. Rotating the staple preserves the band, so bound uniform. Adjacent Bessel ratio I_{j+1}(k)/I_j(k) increases in k>0 (integral representation as the mean cosine of an exponential tilt of (1-t²)^(j-1/2) dt; derivative its variance). Hence M_n(k) increases. Bessel recurrence telescopes the infinite sum M_infty(k)=k I_0(k)/(2I_1(k)), with continuous k=0 value 1.

Exact series bounds: M_1(4)<2.026, M_2(4)<2.285, M_3(4)<2.315, M_infty(4)<2.317. In particular for n>=1 M_n(4)<=2.026^n. These replace a one-link maximum density ~11 by exact same-band norm inflation at most 2.317. The bound holds for vector-valued f by summing coordinates.

Cross band n,m, same proof in D_n tensor conjugate D_m gives

|E_rho f_n conjugate g_m| <= Gamma_nm(k)||f_n||_H||g_m||_H,
Gamma_nm=sum_{j=|n-m|,step 2}^{n+m} (j+1)r_j(k).

The partial traces now are d_j/d_n and d_j/d_m, giving the stated norm. This is an upper bound, not asserted optimal for n != m. In particular Gamma_n0=(n+1)r_n is weaker than the exact normalized matrix Fourier moment on a private link; matrix mean equals r_n times representation of staple direction. When several selected raw edges share no plaquette, their Gibbs conditionals given exterior factor exactly, so cross-band operators tensorize there. Do not multiply cross-band Gamma over adjacent dependent edges, since earlier integration can introduce dependence in the other edge.

## 2. Actual fixed-label conditional Gram bound by maximum weighted forest

Choose a spanning forest of support, greedily maximizing sum n_e on forest edges. Once frozen, gauge-fix forest links to identities, independently on each connected support. Gauge-invariance and Haar invariance show that evaluating on chord holonomies alone is isometric for the whole fixed-label gauge invariant subspace. Each chord remains exactly in its original PW band. (Gauge rotation depends on forest links but not chords.) Thus full basis diagonal bound at every point:

||F_n(U)||² <= product_{chords} (n_e+1)^2 =: D_n.

Indeed it is the diagonal of an orthogonal subspace projection in the product of full chord bands; each full band diagonal is d_n².

For a scalar arbitrary linear combination f of F_n, condition all variables except one chord; apply the conditional vMF same-band bound from §1. The result is an integral under Haar for that chord and the *marginal actual Wilson measure* on every remaining original link. For the next chord, conditional law under this marginal is a mixture of original full conditionals and has the same bound by averaging. Sum squares or keep the preceding Haar variables as fixed parameters. Repeat. Conditional on frozen forest and exterior, integration over all chords with product Haar gives exactly the original Haar norm of f, independent of forest values. Therefore

E_mu |f|² <= B_n ||f||_H², B_n=product_{chords} M_{n_e}(4).
0<=Cov_mu(F_n,F_n)<=B_n I,
||G_nn||_HS²<=d(n) lambda_n² B_n²,
Tr G_nn<=d(n) lambda_n B_n.

No spatial partition lower estimate or unphysical independent-disorder assumption. Removing means lowers a positive covariance. For a set of labels S, whole self HS² <= (sum_{n in S} d(n)lambda_n B_n)² by positive semidefiniteness, which includes off-diagonal blocks but can be loose. No inference from sum of diagonal block HS² alone to full HS².

## 3. Private-edge cross bound and four-color mask

If I consists of links no two sharing a plaquette and lying in symmetric difference of the supports n,m, conditional expectation of product basis vectors integrates every private matrix to r_{n_e or m_e}(k) times unitary matrix at staple direction. Norm bound follows by applying the evaluation diagonal D_n,D_m to the resulting two substituted configurations:
||E_mu F_n F_m*||_HS <= sqrt(D_n D_m) product_{I} r_{label}(4).
Means product has the same bound, integrating private links belonging to each separately. Centered covariance thus gains factor at most 2. If means vanish by center charge, factor 1. Different center sectors have exactly zero covariance.

An exact 4-coloring of raw links on 4³ (or any even side 3D torus) gives independent masks. In F2² take b_12=01,b_13=10,b_23=11 symmetric; a_1=00,a_2=10,a_3=11. Color positive link i at x by a_i+sum_{j!=i}(x_j mod2)b_ij. Opposite sides of ij plaquette differ by b_ij; the colors of adjacent sides are in different cosets of span b_ij (the difference's variation from third coordinate is b_ik+b_jk=b_ij, and fixed a_i+a_j is outside the span). Hence all four sides receive distinct colors. Choosing maximal attenuation mask gives squared bound factor product_{symdiff} r_{label}(4)^(1/2). Effective fundamental private weight r_1(1) sqrt(r_1(4))<.195 (<1/5); this alone does not control common support, chords or the entire mode sum.

## 4. Degree 12 non-simple higher-label enumeration

PROVED finite combinatorial count with exact integer replay. Any connected admissible SU(2) label graph has a cyclically nonbacktracking circuit using each edge exactly n_e times: vertex spins admit a perfect pairing of half-strands of distinct edge types by the triangle/polygon parity conditions; routes form circuits, and when two circuits meet at a vertex one can switch pairs without equal edge type (if both original pairs distinct, at least one alternate matching stays distinct). Repeat merges. Conversely such a circuit ensures admissibility. Enumerate all cyclically NB closed walks of length 12 rooted at origin, retain those repeating at least one unoriented edge and deduplicate by multiplicity vector. Exclude pure higher-spin simple cycles (support E=V and all n_e equal). For each rooted label use exact SU(2) local Clebsch–Gordan recursion; Kruskal maximum label forest. Rooted multiplicity to total periodic count factor 64/V by transitive translation double-counting, independent of stabilizers.

Rooted walks 7,654,590; repeated 1,245,870; distinct repeated labels 358,205; pure higher-spin simple loops excluded 255. Group table columns n-list sorted descending, chord list sorted descending, dimension, vertices, rooted count:

3222111 21 1 6 360
22221111 21 2 7 630
222111111 11 1 8 7440
2211111111 111 2 8 2880
2211111111 11 1 9 50220
3111111111 111 1 8 240
21111111111 111 3 9 1620
222111111 111 1 7 560
2211111111 111 1 8 2520
21111111111 11 1 10 278100
21111111111 111 2 9 12960
22221111 11 1 7 420

Total supports 2,363,840 and invariant modes 2,507,840. Rational Bessel bounds r1<.2402, r2<.039226, r3<.004844 from standard series (first 31 terms, upper add twice next term). With M values in §1 exact rational group arithmetic gives

Sum fixed-label diagonal HS² blocks <3.17e-8 (actual rational upper approx 3.1686570842e-8).
Trace upper for entire non-simple higher-spin D12 family <.267399 (too large for target).
But subfamily with n>=3 consists only of rows 1 and 6: 5760 supports/modes, whole trace <.000278; hence ENTIRE self HS² of n>=3 non-simple D12 subspace <7.73e-8, even with internal cross-label blocks. Does NOT bound cross with n=2 or degree other than 12.

## 5. Arbitrary-degree fixed-label diagonal far tail by exact Ihara determinant

For any proper nonempty vertex subset on even 4³, at least six boundary edges: if all three directions have mixed coordinate loops then each contributes at least two crossings; if some direction has no mixed loop, membership invariant there and any mixed loop replicates four times. Thus induced edges <=3V-3 for V<64. Full vertex set has 192 edges and rank 63. Hence every graph edge subset has forest rank >=(21/64) number of edges, componentwise. Layer-cake Kruskal gives weighted forest >=21D/64. Chord weight <=43D/64, so B_n²<=2.026^(86D/64).

Series gives r1(1)>.24. For j>=2, I_{j+1}(1)/I_j(1)<=1/[2(j+1)] (termwise series comparison) <=r1(1)/sqrt(j); last inequality follows max sqrt(j)/(2(j+1)) for j>=2 occurs j=2 and <.24. Hence r_n²<=r1^(2n)/n!. Consequently effective fugacity r1² 2.026^(86/64)<.15; this last inequality can be checked by rational powers 64.

At every vertex invariant multiplicity is bounded by count of pairings of incident labelled half-strands of distinct edge types: the SL2 invariant spanning theorem (pairwise epsilon contractions) and symmetrization on each edge kills same-edge pairings. Multiply over vertices, divide by product n_e! from previous kinetic bound. This is exactly the unoriented nonbacktracking circuit multiset expansion: assign edge strand labels, pair locally, read out cyclic NB circuits; dividing relabeling gives inverse automorphism weights. Its generating function is exp(sum_{k>=1} Tr(H^k) s^k/(2k)) = det(I-sH)^(-1/2), H Hashimoto on oriented raw edges. This counts all components including disconnected. Includes possible reverse identification/symmetry correctly via dihedral automorphism weights; loops have no immediate reversal. Ihara-Bass formula for 6-regular 4³ gives determinant

(1-s²)^128 product_{j=0}^6 [1-2(j-3)s+5s²]^[1,6,15,20,15,6,1]_j.

This follows adjacency eigenvalues 2(cos k1+cos k2+cos k3), each one-dimensional multiplicity [1,2,1]; triple convolution [1,2,1]^*3=[1,6,15,20,15,6,1]. At rational s=19/100 gas <2.265 (square and exact rational compare). Each degree D>=100 can be bounded using (.15/.19)^D <=(15/19)^100. Therefore

sum_{D>=100} sum_n ||G_nn||_HS² <= (15/19)^100 *2.265 < 1.3e-10.

This is uniformly over every fixed label in actual finite beta1 Wilson Gram, including disconnected, **NOT** the full omitted-tail Gram HS². Cross-label estimate still required, particularly same support/close labels and common support causing high covariance. This proof neither solves isotropic partition target nor B1 physical seed.

## 6. Entire ultra-high-degree subspace (not just fixed-label diagonal)

The actual 3D Wilson density relative to all raw-link Haar is pointwise <=e^192 because 192 spatial plaquettes, each action <=1, and normalized Z>=exp(E_H S)=1 by Jensen. This also bounds the centered covariance operator C on the full orthonormal gauge-invariant basis by e^192 I. Let Λ_>=L be diagonal kinetic weights restricted to every label of degree>=L. Then positive G_>=L=Λ_>=L^1/2 C_>=L Λ_>=L^1/2 <= e^192 Λ_>=L. Ordered eigenvalues or positive trace monotonicity give ||G_>=L||_HS²<= e^384 Tr Λ_>=L². Now use §5 loop-gas bound without B_n, effective fugacity r1²<.058, s=.19:

||G_>=L||_HS² <= e^384 *2.265*(29/95)^L.
For L=350, exact e<87/32, rational replay proves bound <6.2e-14. This includes all cross-label blocks internal to D>=350, even disconnected. Cross blocks with a retained set R obey ||G_R,>=350||_HS²<=||G_RR||_HS ||G_>=350||_HS by PSD block factorization and Schatten Hölder. Thus finite degree cutoff 349 is safe if the lower-degree Gram is controlled; it does not supply the missing D=12–349 bound.

## 7. Reproduction record

The following JavaScript (no packages) reproduced the complete §4 table in the hosted exact integer/BigInt enumeration. The arithmetic group certification below used reduced BigInt rational fractions. This script is reproducible as a standalone Node program, with text replaced by console.log if desired.

```js
let N=64,E=192;
let out=Array.from({length:N},()=>[]),edge=[];
for(let u=0;u<N;u++)for(let j=0;j<3;j++){
 let sh=2*j,v=(u&~(3<<sh))|((((u>>sh)&3)+1)%4<<sh);
 let e=edge.length;edge.push([u,v]);out[u].push([v,e]);out[v].push([u,e]);
}
let dist=u=>[0,2,4].reduce((s,j)=>s+Math.min((u>>j)&3,4-((u>>j)&3)),0);
let weights=Array.from({length:E},(_,e)=>1n<<BigInt(4*e)),occ=new Uint8Array(E),keys=new Set(),walks=0,rep=0;
function dfs(u,depth,first,last,key,repeats){
 if(dist(u)>12-depth)return;
 if(depth==12){if(u==0&&first!=last){walks++;if(repeats){rep++;keys.add(key);}}return;}
 for(let [v,e]of out[u])if(e!=last){
  let old=occ[e]++;dfs(v,depth+1,depth?first:e,e,key+weights[e],repeats||old>0);occ[e]--;
 }
}
dfs(0,0,-1,-1,0n,false);
let groups={},dim=n=>{let p=[1];for(let v of n){let q=[];for(let a=0;a<p.length;a++)if(p[a])for(let b=Math.abs(a-v);b<=a+v;b+=2)q[b]=(q[b]||0)+p[a];p=q}return p[0]||0};
let excluded=0;
for(let key of keys){
 let es=[],at=Array.from({length:64},()=>[]);
 for(let e=0;e<E;e++,key>>=4n){let n=Number(key&15n);if(n){es.push([n,e]);for(let u of edge[e])at[u].push(n)}}
 let v=at.filter(a=>a.length).length;
 if(es.length==v&&es.every(([n])=>n==es[0][0])){excluded++;continue;}
 let d=at.reduce((p,a)=>p*dim(a),1);if(!d)throw Error("dim");
 es.sort((a,b)=>b[0]-a[0]);
 let parent=Array.from({length:N},(_,u)=>u),find=u=>{while(parent[u]!=u){u=parent[u]}return u};
 let chords=[];for(let [n,e]of es){let [u,w]=edge[e].map(find);if(u==w)chords.push(n);else parent[u]=w}
 let id=[es.map(x=>x[0]).join(""),chords.join(""),d,v].join(":");groups[id]=(groups[id]||0)+1
}
console.log({walks,rep,keys:keys.size,excluded,groups});
```

Rational Bessel and totals replay with positive denominators; all checks returned true.

```js
let gcd=(a,b)=>b?gcd(b,a%b):a;
let Q=(a,b=1n)=>{a=BigInt(a);b=BigInt(b);let g=gcd(a<0n?-a:a,b);return [a/g,b/g]};
let A=(x,y)=>Q(x[0]*y[1]+y[0]*x[1],x[1]*y[1]);
let M=(x,y)=>Q(x[0]*y[0],x[1]*y[1]), D=(x,y)=>Q(x[0]*y[1],x[1]*y[0]);
let P=(x,n)=>{let a=Q(1);while(n--)a=M(a,x);return a}, L=(x,y)=>x[0]*y[1]<y[0]*x[1];
function I(n,t){let q=Q(1);for(let i=1;i<=n;i++)q=M(q,Q(t,2*i));let s=q;
 for(let k=1;k<=30;k++){q=M(q,Q(t*t,4*k*(k+n)));s=A(s,q)}
 q=M(q,Q(t*t,4*31*(31+n)));return [s,A(s,M(Q(2),q))];
}
function R(n,t){return D(I(n+1,t)[1],I(1,t)[0])}
let rs=[Q(1),Q(2402,10000),Q(39226,1e6),Q(4844,1e6)],ms=[Q(1),Q(2026,1000),Q(2285,1000),Q(2315,1000)];
let ok=x=>{if(!x)throw Error("failed")};
ok(L(Q(24,100),D(I(2,1)[0],I(1,1)[1])));
for(let n=1;n<=3;n++){let m=Q(1);for(let l=1;l<=n;l++)m=A(m,M(Q(2*l+1),R(2*l,4)));ok(L(R(n,1),rs[n]));ok(L(m,ms[n]));}
ok(L(M(Q(2),D(I(0,4)[1],I(1,4)[0])),Q(2317,1000)));
let groups=[["3222111","21",1,6,360],["22221111","21",2,7,630],["222111111","11",1,8,7440],["2211111111","111",2,8,2880],["2211111111","11",1,9,50220],["3111111111","111",1,8,240],["21111111111","111",3,9,1620],["222111111","111",1,7,560],["2211111111","111",1,8,2520],["21111111111","11",1,10,278100],["21111111111","111",2,9,12960],["22221111","11",1,7,420]];
let tr=Q(0),diag=Q(0),tr3=Q(0),count=0,modes=0;
for(let [ns,ch,dim,v,c] of groups){ok(c*64%v===0);let N=c*64/v;
 let lam=ns.split("").reduce((p,n)=>M(p,rs[+n]),Q(1)),B=ch.split("").reduce((p,n)=>M(p,ms[+n]),Q(1));
 let a=M(Q(N*dim),M(lam,B)),b=M(Q(N*dim),P(M(lam,B),2));
 tr=A(tr,a);diag=A(diag,b);if(ns.includes("3"))tr3=A(tr3,a);count+=N;modes+=N*dim;
}
ok(count===2363840&&modes===2507840);
ok(L(diag,Q(317,10000000000n)));ok(L(tr3,Q(278,1000000)));ok(L(P(tr3,2),Q(773,10000000000n)));
let r=rs[1],b=ms[1];
ok(L(M(P(r,128),P(b,86)),P(Q(15,100),64)));
let det=P(Q(10000-361,10000),128);
for(let j=0;j<=6;j++)det=M(det,P(Q(10000-2*(j-3)*1900+5*361,10000),[1,6,15,20,15,6,1][j]));
ok(L(Q(1),M(det,P(Q(2265,1000),2))));
ok(L(M(Q(2265,1000),P(Q(15,19),100)),Q(13,100000000000)));
ok(L(M(M(P(Q(87,32),384),Q(2265,1000)),P(Q(29,95),350)),Q(62,1000000000000000n)));
console.log("PASS");
```

## 8. D12 same raw support cross blocks (proved with exact replay)

Group the §4 labels by bitmask of nonzero raw edges, in addition to the previous type. The complete rooted histogram has 339255 distinct raw supports, 2,225,920 after 64/V translation count. Every support has labels of a single row type (same dimension, multiplicities and chord-label list); label count m<=4. The histogram (row index from §4, m, V, number of rooted supports) is:

1 2 6 180
2 2 7 315
3 1 8 6240
4 2 8 1440
5 2 9 14580
6 1 8 240
7 1 9 1620
8 4 7 140
9 2 8 960
10 1 10 278100
11 1 9 12960
9 1 8 600
5 1 9 21060
3 3 8 400
12 1 7 420

For PSD Gram blocks, ||G_nm||_HS²<=||G_nn||_HS ||G_mm||_HS, via contraction factorization and Schatten Hölder. Since each support has only one row type, total of all m² blocks on it is <=m² dim lambda² B². Multiplying histogram by 64/V gives **sum of all same-support blocks, including distinct labels of same support, <3.415e-8** (rational upper approx 3.4140364936667843e-8). Distinct support cross blocks not controlled. To reproduce histogram, in §7 first script add support BigInt bitmask (set bit e for every nonzero n), store dictionary from support to group-id counts, then histogram of arrays of length 12 plus vertex count. Exact arithmetic is same rational loop but each histogram row contributes count *64/V *m²*dim*(lambda B)².

## 9. Exact theta and dumbbell mode shortcut

Majority D12 higher-label supports (row 10, 1,779,840 labels) have a single doubled edge and degree-two vertices except its two trivalent endpoints. Suppression of degree-two vertices gives exactly either theta (three parallel paths between endpoints, with doubled shared path) or dumbbell (two fundamental loops joined by the doubled path). Both have unique intertwiner mode.

For theta, write A,B for fundamental paths and E for adjoint-shared path, quaternion coordinates a,b,e; orientations chosen same endpoints. The normalized spin-network mode (sign irrelevant) is

F=(2/sqrt(3))(chi_1(A E^-1) chi_1(B E^-1) - 1/2 chi_1(A B^-1))
 =(2/sqrt(3)) a^T (4 e e^T-I)b.

Indeed product fundamental traces has norm 1 under full Haar; shared path singlet projection gives 1/2 chi_1(A B^-1) with norm squared 1/4; residual is exactly only adjoint path, orthogonal residual norm squared 3/4, normalized as stated. Each of the path products is Haar independent under full link Haar. Its pointwise squared magnitude <=12 (matrix op norm 3); better than generic forest evaluation 16. For a private adjoint edge the vMF conditional mean is exactly r_2(k) times evaluation at staple direction. Haar conditional over shared path gives E_H,F²=8/9+4(a·b)²/9, averaging a,b to one.

If there exist raw links on the two fundamental paths which share no plaquette, condition all other raw links. Conditional A,B independent vMF after fixed rotations, with second-moment quaternion matrix Q_a=(1-r_a)I/4+r_a u u^T, r_a=r_2(k_a), similarly Q_b. With T=4ee^T-I, Tr T²=12, ||T||²=9, exact conditional second moment is (4/3)Tr(T Q_b T Q_a). Bound by alignment u,v to maximal singular direction:
E F² <= 1+2(r_a+r_b)+7 r_a r_b <3.187 (r_2(4)<.342).
This is strictly smaller than generic B=M_1(4)²~4.105.

For row 10 theta the independence geometry always holds: shared edge has adjacent endpoints, so other two paths have length at least three (no triangles, no parallel multiedges) and disjoint interiors. Choose an interior Q edge, which shares no vertex with P. Any conflict with a P edge must be via opposite parallel sides of a plaquette. The Q edge cannot be opposite to both of two adjacent distinct P edges: they have different axes, or if same axis different coordinate intervals. Thus at least one of two adjacent P edges is independent of chosen Q edge.

For dumbbell, A and B are fundamental loop holonomies at opposite connector endpoints. Their quaternion imaginary vectors transform in adjoint representation, and the unique mode is F=(4/sqrt(3)) a_vec^T R_E b_vec, R_E in SO(3). Haar gives vector covariance I_3/4, hence E_H F²=1; pointwise F²<=16/3. Fundamental loop supports have disjoint vertices; choose any Q loop edge and two adjacent P loop edges, the same opposite-side argument gives an independent private pair. After conditioning all other raw links, the quaternion vector-moment submatrices are Q_a=(1-r_a) I_3/4+r_a u_vec u_vec^T, similarly Q_b, with vector norms<=1. Then (16/3)Tr(Q_a R_E Q_b R_E^T) <= 1+(r_a+r_b)/3+(11/3)r_a r_b <1.658 at r_a,r_b<.342. Thus both topologies satisfy B<3.187 for ALL row10 labels without numerical geometry assumptions.

Replacing B by rational 3187/1000 in row10, exact group arithmetic improves all same-support blocks total to <2.67e-8 (approx 2.6649951167e-8), fixed-label diagonal total <2.42e-8 (approx 2.4196157072e-8). Distinct support cross blocks still open.
