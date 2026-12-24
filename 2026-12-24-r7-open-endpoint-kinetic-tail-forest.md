# Deterministic open endpoint kinetic truncation via weighted forest deletion (2D 4×4 reference)

Status: proposed exact proof and integer walk replay; independent audit requested. This is an endpoint-vector approximation mechanism, NOT a bound on the remaining full neutral nonplanar covariance. It removes a global Gibbs density obstacle in truncating actual transfer-local B_Gu.

On the 2D spatial 4×4 reference plane, normalized independent link kinetic K has eigenvalues ∏_e r_{n_e}(1) on SU2 edge-label blocks. Let H_{uv} be L² Haar matrix-valued functions F with covariance F(gU)=D_1(g_u)F(U)D_1(g_v)^{-1}, u≠v, normalized matrix norm |F|²=Tr(F*F)/2. SU2 fundamental representation D_1. A path transporter D_α is in H_{uv}, and squared norm pointwise 1. Let D=Σ n_e electric degree.

## 1. Pointwise diagonal bound using weighted gauge tree
For a fixed edge labeling n and its nonzero support graph, choose maximum-weight spanning forest with edge weights n_e. Gauge-fix all forest edges to identity with root in each component. Haar change of variables to forest transports and chord holonomies preserves product Haar; F's covariance law changes its endpoint matrices only by unitaries, so L² norm and pointwise norm unchanged. Gauge-fixed F depends only on chord holonomies, and for each chord e remains in its original Peter-Weyl band n_e (gauge transformation uses only forest variables). The entire fixed-label covariant subspace embeds isometrically into matrix-valued chord PW product space. Pointwise diagonal of its orthonormal basis sum therefore ≤ pointwise diagonal of full product space, namely 4∏_{chords}d_{n_e}² (dimension4 matrix space; each full PW band of dim d_n² has constant diagonal d_n² by unitary matrix coefficient identity).

Every nonempty proper vertex subset S of 4×4 torus has ≥4 boundary edges: if at least2 mixed rows, each has≥2 horizontal boundary edges; exactly1 mixed row implies a mixed column unless impossible, yielding ≥2 vertical edges too; if no mixed rows and both full/empty rows exist, every column mixed. Thus induced internal edge count≤2|S|−2 for proper S. Full graph E=32,V=16, ratio E/(V−1)=32/15. For every edge subset, each connected component copies this inequality (proper component ≤2, full ≤32/15); forest rank≥15/32 edge count. Applying greedy maximum-weight graphic forest and layer cake over edge weight thresholds yields forest weight≥15D/32, so total chord degree≤17D/32. Since d_n=n+1≤2^n and r_n(1)≤(.25)^n termwise Bessel,
 sum_{basis at n}λ_n² |φ(X)|² ≤4 [4^(17/32)/16]^D <4(.131)^D.
No global μ density sup, uniform in all gauge configurations X.

## 2. Count labelings by one open NB path and rooted NB cycles
A nonzero covariant label block admits invariant tensors at all vertices with one extra fundamental stub at each endpoint. SU2 invariant pairing theorem (epsilon pairings projected to symmetric tensors) implies there exists a pairing of individual cable strands at every vertex with no pair of strands from the same edge (such pairs vanish by symmetry). The two external stubs join one open nonbacktracking walk u→v; remaining paired strands form closed nonbacktracking walks, including seam. A decomposition determines every label by number of cable traversals. Overcount all labelings by all such open walks plus ordered list of rooted oriented closed NB walks. Let A_v(z)=Σ_{l≥1} a_l(v) z^l, where a counts NB walks 0→v. Let C(z)=Σ trace(B_NB^l) z^l, B_NB 64×64 directed-edge NB adjacency. Total count generating function bounded coefficientwise by F_v(z)=A_v(z)/(1−C(z)); use ordered sequences (overcount safe, no primitive orbit division). Pointwise K² diagonal tail on H_uv degree≥D0 bounded by 4 Σ_{l≥D0} [z^l]F_v(z) (.131)^l.

## 3. Exact integer walk replay and rational tail
Used integer directed edges (u,v) of 4×4 torus; transition (u,v)→(v,w), w≠u. Compute a_l by initial row vector selecting four directed edges from 0, multiply NB adjacency l−1 times, sum endpoints at v. Compute c_l=trace B_NB^l by integer matrix recurrence. Then f_l=a_l+Σ_{k=1}^{l−1}c_k f_{l−k}. All counts to degree40 executed BigInt. First c_4=192,c_6=1536,c_8=14400,c_10=111360,c_12=1076928,c_14=9563904. Adjacent v=1: a_1=1,a_3=3,a_5=39,a_7=381,a_9=3261. Diagonal v=5 and collinear distance2 v=2: a_2=2,a_4=12,a_6=126,a_8=1080,a_10=9882 (equal by this count, both included).
At z=.2, rational partial sums through40: C<.460631, A_adj<.243970, A_diag/col<.111608. Crude remaining bounds c_l≤64·3^l, a_l≤4·3^(l−1) give tails <1.284e−7 and <2.674e−9. Hence F_v(.2)<.5 for all three endpoints. For l>40 at z=.131 tail in four-times generating function <2(.655)^41<5.847e−8. Exact finite partial sums at z=.131 (integer common denominator 1000^40, upward round 1e−12), plus this tail, give diagonal bounds:
 D≥12: adjacent .000417745, diagonal/col .000386760;
 D≥16: adjacent .000042314, diag/col .000040666;
 D≥20: adjacent .000004379, diag/col .000004268;
 D≥22: adjacent .000001436, diag/col .000001419.
These are actual pointwise upper bounds on sum λ²|φ(X)|², not just unweighted trace or asymptotic extrapolation.

## 4. Application: actual B_G u endpoint vector tail
For temporal neutral loop with path α on far Y endpoint, near path β on X, reference u=√M/√z_s, M normalized 2D plaquette action, one-step B_Gu equals M(X)^(1/2)/(λ0√z_s) times trace contraction of D_β(X) with K(M D_α)(X) (orientation dagger as appropriate, temporal gauge absorbed). Tr bound ≤2 matrix norm. The covariant kinetic Fourier tail K_{≥D} on F=M D_α has pointwise matrix norm ≤||M||₂√(diagonal tail) by Hilbert Cauchy-Schwarz because ||F||₂=||M||₂. Multiplication by √M and normalized integration cancels z_s exactly. Thus ||(B_Gu)_{tail}||₂≤2||M||₂√(diag tail)/λ0.
Exact 2D partition formula gives ||M||₂²=[c0(2)/c0(1)^2]^16 Σ_n r_n(2)^16, with c0(1)>1.1303,c0(2)<1.59064 (positive Bessel series), r_n(2)≤(.5)^n; hence ||M||₂<5.775. λ0≥1 by constant trial. Degree≥20 discarded error <2(5.775)√.000004379<.025, uniformly for endpoint separations1, diagonal2, collinear2. Degree≥22 error <.014. This is much sharper than global-density tail and independent of archived 3D arithmetic for the truncation itself. A future deterministic computation can certify the low-band endpoint Gram (coefficients of M D_α via 2D character contractions) plus this controlled tail and ψ−u error. Still need actual connected same/adjacent temporal neutral frames, not yet proved.

## Integer replay (self-contained JS, no dependencies)
```js
const assert = (b,msg)=>{if(!b) throw Error(msg)};
const id=(x,y)=>(x+4)%4+4*((y+4)%4), edges=[];
for(let x=0;x<4;x++)for(let y=0;y<4;y++){
  const u=id(x,y); for(const [a,b] of [[1,0],[-1,0],[0,1],[0,-1]]) edges.push([u,id(x+a,y+b)]);
}
const adj=edges.map(([u,v])=>edges.map(([s,t],i)=>s===v&&t!==u?i:-1).filter(i=>i>=0));
const N=40,A=Array.from({length:N+1},()=>[0n,0n,0n]),C=Array(N+1).fill(0n);
let a=edges.map(([u,v])=>u===0?1n:0n);
let mat=Array.from({length:64},(_,i)=>Array.from({length:64},(_,j)=>i===j?1n:0n));
for(let L=1;L<=N;L++){
  if(L>1){let b=Array(64).fill(0n);for(let i=0;i<64;i++)for(const j of adj[i])b[j]+=a[i];a=b}
  A[L]=[1,5,2].map(v=>a.reduce((s,c,i)=>s+(edges[i][1]===v?c:0n),0n));
  let next=Array.from({length:64},()=>Array(64).fill(0n));
  for(let i=0;i<64;i++)for(let j=0;j<64;j++)if(mat[i][j])for(const k of adj[j])next[i][k]+=mat[i][j];
  mat=next; C[L]=mat.reduce((s,row,i)=>s+row[i],0n);
}
const F=Array.from({length:N+1},()=>[0n,0n,0n]);
for(let L=1;L<=N;L++)for(let p=0;p<3;p++){
  F[L][p]=A[L][p];for(let k=1;k<L;k++)F[L][p]+=C[k]*F[L-k][p];
}
const den=1000n**40n;
const sum=(xs,start,base)=>{let s=0n;for(let l=start;l<=40;l++)s+=xs[l]*BigInt(base)**BigInt(l)*1000n**BigInt(40-l);return s};
assert(sum(C,1,200)*1000000n<460631n*den,'C(.2) partial');
assert(sum(A.map(row=>row[0]),1,200)*1000000n<243970n*den,'A adjacent');
for(let p=1;p<3;p++)assert(sum(A.map(row=>row[p]),1,200)*1000000n<111608n*den,'A distance 2');
// Tail 64*(3/5)^41/(2/5)<1.284e-7; path tail (4/3)*(3/5)^41/(2/5)<2.674e-9.
assert(64n*3n**41n*5n*10000000000n<1284n*5n**41n*2n,'cycle remainder');
assert(4n*3n**41n*5n*1000000000000n<2674n*3n*5n**41n*2n,'path remainder');
// F(.2)<.5 by bounds in text. Beyond degree 40 four-times tail <2*(131/200)^41.
assert(2n*131n**41n*1000000000000n<58470n*200n**41n,'scaled remainder');
const check=(D,p,upper_pico)=>assert(4n*sum(F.map(row=>row[p]),D,131)*1000000000000n+58470n*den<BigInt(upper_pico)*den,'final diagonal tail');
for(let p=0;p<3;p++){
 check(12,p,p===0?417745000:386760000);
 check(16,p,p===0?42314000:40666000);
 check(20,p,p===0?4379000:4268000);
 check(22,p,p===0?1436000:1419000);
}
console.log('open-sector NB pointwise tail rational checks pass');
```

## Strengthened diagonal: remove external matrix dimension factor and use actual r₁
After tree gauge, the open support component contains both external endpoint stubs (central parity forces this); residual common root gauge acts on the matrix external space by conjugation, decomposing as spin0⊕spin1, each multiplicity one. Other support components have trivial external representation. In scalar chord PW product space decompose into residual root-gauge irreps with multiplicities. Invariant matrix-valued functions correspond to each matching scalar irrep copy; if its orthonormal scalar basis is Y_{l,m}, normalized invariant tensor has matrix norm² at X equal to (1/d_l)Σ_m |Y_{l,m}(X)|². Sum over matched copies ≤ full scalar-space diagonal. Thus fixed-label evaluation bound is ∏_{chord}d_n², without factor4. Divide all prior diagonal tail bounds by4, endpoint error by2.
Also r_n(1)≤r₁(1)^n directly: adjacent ratio q_ν(t)=I_{ν+1}/I_ν obeys q'=1−q²−(2ν+1)q/t, starts q_ν>q_{ν+1} at small t; at first crossing derivative difference 2q/t>0 makes crossing impossible. Thus adjacent ratios decrease with ν and r_n product of n ratios each ≤r₁. Combined weight w=4^(17/32)(.2402)^2<.121 (equivalently compare 4^17(.2402)^64 <(.121)^32). For a tail starting at D, previous upper computed at .131 can further be multiplied by (.121/.131)^D. Both improvements are pointwise and archive-independent; independent audit pending.

Independent audit PASS initial exact integer replay and multiplicity-free residual conjugation refinement: End(V_1/2)=V0⊕V1, each scalar chord irrep copy gives diagonal norm (1/d_j)Σ_m|φ|², bounded by scalar PW evaluation diagonal. Divide conservative factor4 tail by4, endpoint error by2 (degree≥20 <.0121, ≥22 <.007). Further low-degree enumerations require separate review. No full neutral covariance Gram conclusion.

