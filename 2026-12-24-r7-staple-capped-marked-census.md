# Staple-moment capped ownership census, finite beta1 4³ (2026-12-24)

**Partial finite D12 row10 actual Wilson composite.** Uses new exact .597/.287 singleton L22 staple mean, relative η1=.86 η2=.47, old own pair .52 (conservative vs newer .499), actual theta B3.187/D12, dumbbell B1.658/D16/3. No full omitted-tail or continuum claim.

## 1. Exact mask scoring with per-assignment cap

Given valid same-label selected private mask with a adjoint singleton, s fundamental singleton, p own fundamental pair, actual conditional-mean L² upper
score=min(D*.597^(2s)*.287^(2a)*.52^(2p), B*.86^s*.47^a).
All cross masks independent after ownership, covariance factor1. Choose best mask under eligible-edge set using exact **log grid**: γ=199/200. For every legal triplet and mode type, find integer d>=0 satisfying B γ^d >= exact score > B γ^(d+1), exact rational comparison. Thus larger d gives stronger certified upper, even if not exact optimum; choose maximum d over legal submasks via subset-DP. For each marked vertex subset S and chosen shared-edge exclusion R, iterate four odd directional parity masks q and all owner subsets T⊂S. Allowed edges q minus R minus incident links at vertices T (nonowner); counterpart owner complement T' appears in same assignment average. Geometric mean of certified scores ≤B γ^floor(sum d/(4*2^|S|)). Round up to integer w/10^8 by exact integer ceil (not 3e8; D,B included already). Translation invariant under odd q permutations. Old all-interior scheme takes R=all support edges inside S, actual shared-edge refine may take exact common raw R instead.

Canonical cache 1722 abstract topology/face-conflict/odd-q types over 278100 rooted row10 labels. Max score-grid decrement 2323; weight cache θ/dumbbell 508/429. Mask grid loses at most ~1% through two floor operations, exact certified.

## 2. Exact k1 full marked intersection

Use rooted marks S={origin} as previous, sum over all residual subsets U⊂V\S with (-1)^|U| via exact full inclusion-exclusion (not Bonf truncation). Same winding sector only; all sectors factor1. Rooted (S,V,χ) groups 106080. Global factor64/k exact. Integer W1=30899571034292118488201472; multiply λ_upper²/(100000000)^2, λ=.039226*.2402^10. Upper 1.943392666991738e−6 <1.944e−6. Previous ownership bound6.55e−6; improvement >3.3×. Add disjoint vertex reweight2.431e−6 from actual-staple note §7, subtotal k0–1 <4.375e−6.

## 3. Coarse exact high-overlap fallback k4–7

For each label and k, take maximum w_n(S) over all mark subsets S⊂V_n size k (not only root), equivalently minimum dbar. Then any exact overlap k weighted covariance upper ≤B_n B_m times ratio ρ_nρ_m with ρ=γ^min_dbar. Round ratio up to q/10^6 exact. Aggregate rooted hist keys theta,dumbbell flag, winding charge, min_dbar; counts groups for k4,5,6,7 respectively 537,399,223,88. Global label factor64/10. Use prior exact PSD weighted overlap census C_k (B weights 3187/1658 scaled1000). For each k, bound ratio product ≤cut² + positive excess, where excess all same-charge pairs over hist ignoring overlap. Exact ratio integer scale10^6; optimize cut on grid5000. Results:

k  cut  W_total  bound (multiply λ_upper²/(10^9)^2)
4  345000  51055312633605263658550738944  3.2110646478879885e-5
5  495000  49678858284335464736390873088  3.124494148710148e-5
6  685000  40992485419548501289069658112  2.578174806300878e-5
7  880000  17514937991190449356800000000  1.1015817021252157e-5

These improve PSD fallback k4/5 by factors~8 and4, but still far too loose for full budget because taking max over all marks and correction ignoring actual overlap. Exact high marked census with .499 pair is pending, no result yet.

## 4. Replay core and exact guards

Reuse row10 rooted NB enumeration and topology canonicalization from shared-vertex note. For canonical es[11], vs[10], inc[i] is bitmask endpoints in vs index; conflict masks as prior; qs sorted odd directional eligible masks. Rates exact grid for each mode type:

```js
let rates=[new Int16Array(2*11*6),new Int16Array(2*11*6)],bc=[1658n,3187n],dc=[[16n,3n],[12n,1n]],bpow=new Map();
function gpow(d){if(!bpow.has(d))bpow.set(d,[199n**BigInt(d),200n**BigInt(d)]);return bpow.get(d)}
for(let th=0;th<2;th++)for(let a=0;a<=1;a++)for(let p=0;p<=5;p++)for(let s=0;s+2*p<=10;s++){
 let [dn,dd]=dc[th],bn=bc[th],bd=1000n;
 let n1=dn*597n**BigInt(2*s)*287n**BigInt(2*a)*52n**BigInt(2*p),d1=dd*1000n**BigInt(2*(s+a))*100n**BigInt(2*p),n2=bn*86n**BigInt(s)*47n**BigInt(a),d2=bd*100n**BigInt(s+a);
 let [n,d]=n1*d2<n2*d1?[n1,d1]:[n2,d2];
 let approx=Math.min(Number(dn)/Number(dd)*(.597**2)**s*(.287**2)**a*(.52**2)**p,Number(bn)/1000*.86**s*.47**a);
 let k=Math.max(0,Math.floor(Math.log(approx/(Number(bn)/1000))/Math.log(.995)));
 function ge(k){let[u,v]=gpow(k);return bn*u*d>=n*bd*v}
 while(k&&!ge(k))k--;while(ge(k+1))k++;if(!ge(k)||ge(k+1))throw Error("rate");
 rates[th][(a*11+s)*6+p]=k;
}
function wt(th,d){let[u,v]=gpow(d),n=bc[th]*u*100000000n,den=1000n*v;return Number((n+den-1n)/den)}
// for fixed canonical support th, conflict masks[], eligible qs[4], endpoint inc[11]:
let memo=new Int16Array(2048).fill(-1);memo[0]=0;
function best(mask){
 if(memo[mask]>=0)return memo[mask];let a=mask&1,valid=!(a&&(masks[0]&mask)),np=0,pa=0;
 if(valid){np=pop[mask]-a;for(let i=1;i<11;i++)if((mask>>i)&1){let d=pop[masks[i]&mask];if(d>1){valid=false;break}pa+=d}}
 let br=valid?rates[th][(a*11+np-pa)*6+pa/2]:0;
 for(let x=mask;x;x&=x-1){let b=x&-x,rb=best(mask^b);if(rb>br)br=rb}
 memo[mask]=br;return br;
}
let iv=new Uint16Array(1024),is=new Uint16Array(1024);
for(let S=1;S<1024;S++)for(let i=0;i<11;i++){if(S&inc[i])iv[S]|=1<<i;if((S&inc[i])===inc[i])is[S]|=1<<i}
function dbar(S,R){let sum=0,k=pop[S];for(let q of qs)for(let T=S;;T=(T-1)&S){sum+=best(q&~(R|iv[T]));if(!T)break}return Math.floor(sum/(4*(1<<k)))}
// all-interior score w=wt(th,dbar(S,is[S])); refined exact-R score w0=wt(th,dbar(S,R)).
```

For high fallback, histogram min dbar over all size-k marks. For each group i with rooted count n, global integer PSD weight w_i=bc[th]*n*64/10. q_i=ceil(γ^min_dbar*10^6) exact. For fixed k, W0 previous exact weighted PSD overlap aggregate. Correction cor=sum same-charge i,j w_i w_j max(q_i q_j−cut²,0). Final W=W0*cut²+cor. This is valid because exact overlap k only included in first term; positive correction all pairs overcount. Use table cut and W above.

Exact final bound guards:
```js
let lamN=39226n**2n*2402n**20n,lamD=1000000n**2n*10000n**20n;
if(!(30899571034292118488201472n*lamN*1000000000n<1944n*lamD*100000000n**2n))throw Error("k1");
for(let[W,T]of [[51055312633605263658550738944n,32111n],[49678858284335464736390873088n,31245n],[40992485419548501289069658112n,25782n],[17514937991190449356800000000n,11016n]])if(!(W*lamN*1000000000n<T*lamD*1000000000n**2n))throw Error("high");
```

For exact mark k2 actual common edge refinement: mark S={u,v}; interior edge set each label either empty or one edge. Calculate weight w0 assuming R=empty (even if label has interior edge), w1 assuming R=interior edge. Aggregate exact intersection S by full inclusion-exclusion as prior in four channels [all w1, all w0, both-edge-support w0, both-edge-support w1]. Refined R total = all-w0 exact minus both-edge-w0 exact plus both-edge-w1 exact. No subtraction of upper bounds: exact sums for chosen upper weights, nonnegative actual pair majorant. In progress at checkpoint. k3 R refine analogous multiple shared interior edge subsets, not yet run. 
