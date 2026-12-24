# Actual annealed staple moment and relative band contraction for finite D12 masks (2026-12-24)

**PROVED finite 4³ spatial Wilson beta=1 actual normalized law. No continuum mass-gap claim.** This strengthens local masks via actual staple distribution, not another deterministic max-field bound.

## 1. Four opposite links and actual exterior marginal

For any selected singleton raw edge e in a face-separated block mask, all four incident plaquettes meet no other selected raw link (by singleton in conflict graph). Its staple field magnitude κ_e=|sum four unit quaternion staples|. Each staple has one opposite raw link parallel to e at transverse offset ±one, plus two perpendicular side links. The four opposite links are distinct, mutually share no plaquette (transverse offsets pairwise distance at least two on side4), and none selected. Side links are all exterior and different direction from opposite set. Conditional on all other original raw links, opposite links have independent vMF laws on S³ with fields≤4; fixed left/right quaternion factors rotate each to its staple quaternion without changing field magnitude. Thus κ_e is sum length of four independent arbitrary vMF quaternions in this full conditional. Under marginal exterior law after integrating selected blocks, the conditional law of four opposite links is a mixture of these original independent conditionals, so any uniform moment estimate survives. No independence asserted between staple fields for different selected singletons.

## 2. Common-aligned extremizer for exponential radial moments

Let X_1,...,X_4 independent unit quaternions with vMF fields h_i in R⁴, |h_i|<=4, S=sum X_i. For t>=0, use Gaussian G∼N(0,2t I_4): e^{t|S|²}=E_G e^{G·S}. At fixed Gaussian radius R, direction Y uniform S³. Then integrand averaged over X,Y is ∫∏ f_{h_i}(Y), f_h(Y)=Z4(|h+RY|)/Z4(|h|) positive. Hölder bounds by ∏(∫f_{h_i}^4)^{1/4}. Each ∫f_h^4 equals E_{four iid same h} Z4(R |S|). Under Haar independent base, S isotropic; common-field joint tilt exp(h·S) yields radial density tilt Z4(|h||S|)/Z4(|h|)^4. For h'>h>=0 ratio Z4(h' r)/Z4(h r) increasing in r, because derivative log ratio h' r1(h' r)−h r1(h r)>=0. Thus common-field radius stochastically increases with field magnitude by likelihood ratio. Z4(R r) increasing. Therefore each L4 angular integral is <=common |h|=4 value. Integrating Gaussian radius proves uniform
E e^{tκ²} <= E_{four iid vMF aligned field4} e^{tκ²}.
This is mgf domination, not claimed general moment ordering.

## 3. Exact high-moment certificate

Let R_j=E_{4 Haar iid}|S|^{2j}. From E Z4(z|S|)=Z4(z)^4, coefficient identity
R_j=j!(j+1)! [x^j](sum_{l>=0} x^l/[l!(l+1)!])^4.
Equivalently start R_j=1 for one quaternion and convolve three times with Narayana integers C(j+1,k) C(j+1,k+1)/(j+1), k=0..j. Common-field mgf at4:
M(t)= [sum_{l,m>=0} 4^l t^m R_{l+m}/(l!(l+1)!m!)] / Z4(4)^4.
Compute exact positive finite sum l,m<=60; tail by R_j<=16^j, each one-dimensional tail ≤2 next term, and e^{16t},Z4(16)≤3^16 for t<=1. Denom lower Z4(4) first21 terms. Then for n=1,2
E r_n(κ)^22 <= M(t) sup_{k∈[0,4]} r_n(k)^22 e^{-t k²}.
Take t=.49 for fundamental, .98 adjoint. Exact intervals k width .01; monotonic r_n upper at right via Bessel series, exp^{-t k²} upper at left via reciprocal of 41-term positive exp series. Rational replay:
fundamental upper /(.600^22) <.865; adjoint upper/(.290^22)<.728. Exact comparisons .865*.600^22 <.597^22 and .728*.290^22<.287^22. Thus uniform L^22 norms:
(E r1(κ)^22)^(1/22)<.597; (E r2(κ)^22)^(1/22)<.287.
This uses actual marginal Wilson staple distribution, not uniform worst field. For any mask with P<=11 singleton links, Hölder with P factors and L^p monotonic:
E ∏ r_{n_e}(κ_e)^2 <= ∏ (.597 if n=1, .287 if n=2)^2.
No relation between different κ_e needed. Applies under the actual exterior marginal after integrating selected independent blocks as §1. For pointwise substitution mean of a mode, own pair blocks cost amplitude .52; thus conditional-mean L² norm² <=D_n *.597^(2s) *.287^(2a) *.52^(2p) (s fundamental singles,a adj singles,p own pairs). Covariance factor1 for fully independent label masks. For mixed blocks, same singleton factors depend on exterior; retain them in Cauchy across tensor covariance terms, use uniform mixed cap, then Hölder as above. Uniform pair constants unchanged.

## 4. Exact relative conditional-mean contraction

For fixed PW band n, radial vMF stabilizer fixes one-dimensional zonal function χ_n(v^{-1}x). Averaging stabilizer is orthogonal projection under vMF density (and Haar); expectation functional vanishes on nonzonal part. Thus optimal squared ratio |Eρ f_n|²/Eρ|f_n|² is (n+1)^2 r_n(κ)^2 / M_n(κ), with M_n=sum_{l=0}^n(2l+1)r_{2l}. Numerator zonal mean; denominator zonal squared via Clebsch–Gordan. Exact 800 split interval checker κ width .005:
η_1<.86 (upper approx .85557527), η_2<.47 (.46112013).
Tensorize over independent singleton blocks, with own paired blocks conditional mean functional norm≤1 by Jensen. Integrating actual exterior yields per-label E|mean F_n|² ≤ B_n *.86^s *.47^a (B_n actual full second moment bound, theta3.187/dumbbell1.658). For ownership masks, take minimum with §3 D_n moment upper SEPARATELY for each q/owner choice before geometric averaging. This is stronger than capping by B_n alone, especially few selected links at high overlap.

## 5. Exact replay core

Rational helpers Q,A,M,D,L,P use reduced BigInt fractions. Bessel I(n,k) first21 terms plus twice next as upper. Complete independent code:

```js
let gcd=(a,b)=>b?gcd(b,a%b):a,Q=(a,b=1n)=>{a=BigInt(a);b=BigInt(b);let g=gcd(a<0n?-a:a,b);return[a/g,b/g]},A=(x,y)=>Q(x[0]*y[1]+y[0]*x[1],x[1]*y[1]),M=(x,y)=>Q(x[0]*y[0],x[1]*y[1]),D=(x,y)=>Q(x[0]*y[1],x[1]*y[0]),L=(x,y)=>x[0]*y[1]<y[0]*x[1],P=(x,n)=>Q(x[0]**BigInt(n),x[1]**BigInt(n));
let F=[1n];for(let i=1;i<=130;i++)F[i]=F[i-1]*BigInt(i);let choose=(n,k)=>F[n]/(F[k]*F[n-k]);
let R=Array(121).fill(1n);
for(let s=2;s<=4;s++){let rr=[];for(let n=0;n<=120;n++){let z=0n;for(let k=0;k<=n;k++){let c=choose(n+1,k)*choose(n+1,k+1);if(c%BigInt(n+1))throw Error("narayana");z+=c/BigInt(n+1)*R[k]}rr[n]=z;if(z>BigInt(s)**BigInt(2*n))throw Error("moment")};R=rr}
let zlo=Q(0);for(let l=0;l<=20;l++)zlo=A(zlo,Q(4n**BigInt(l),F[l]*F[l+1]));
function mgf(a,b){a=BigInt(a);b=BigInt(b);let K=60,den=F[K]*F[K+1]*F[K]*b**BigInt(K),num=0n;
 let ls=Array.from({length:K+1},(_,l)=>4n**BigInt(l)*(F[K]/F[l])*(F[K+1]/F[l+1]));
 let ms=Array.from({length:K+1},(_,m)=>a**BigInt(m)*b**BigInt(K-m)*(F[K]/F[m]));
 for(let l=0;l<=K;l++)for(let m=0;m<=K;m++)num+=ls[l]*ms[m]*R[l+m];
 let tl=Q(2n*64n**61n,F[61]*F[62]),tm=M(Q(2,F[61]),P(Q(16n*a,b),61));let tail=M(Q(3n**16n),A(tl,tm));return D(A(Q(num,den),tail),P(zlo,4));
}
function I(n,t){let q=Q(1);for(let i=1;i<=n;i++)q=M(q,D(t,Q(2*i)));let s=q;for(let j=1;j<=20;j++){q=M(q,D(M(t,t),Q(4*j*(j+n))));s=A(s,q)}q=M(q,D(M(t,t),Q(4*21*(21+n))));return[s,A(s,M(Q(2),q))]}
function rr(n,t){if(!t[0])return[Q(0),Q(0)];let x=I(n+1,t),y=I(1,t);return[D(x[0],y[1]),D(x[1],y[0])]}
function expLo(x){let q=Q(1),s=q;for(let j=1;j<=40;j++){q=M(q,D(x,Q(j)));s=A(s,q)}return s}
for(let [n,a,b,target,ratioCap] of [[1,49,100,600,865],[2,98,100,290,728]]){
 let m=mgf(a,b),T=M(Q(ratioCap,1000),P(Q(target,1000),22));
 for(let i=0;i<400;i++){let lo=Q(i,100),hi=Q(i+1,100),u=D(M(P(rr(n,hi)[1],22),m),expLo(M(Q(a,b),M(lo,lo))));if(!L(u,T))throw Error("staple");}
}
if(!(865n*600n**22n<1000n*597n**22n&&728n*290n**22n<1000n*287n**22n))throw Error("constants");
for(let n of [1,2])for(let i=0;i<800;i++){
 let lo=Q(i,200),hi=Q(i+1,200),u=rr(n,hi)[1],den=Q(1);
 for(let l=1;l<=n;l++)den=A(den,M(Q(2*l+1),rr(2*l,lo)[0]));
 let z=D(M(Q((n+1)**2),M(u,u)),den);if(!L(z,Q(n===1?86:47,100)))throw Error("relative");
}
console.log("PASS");
```

Aggregate replay with stronger capped mask scores in progress. This note establishes actual local mechanisms only.

## 6. Arbitrary singleton count and immediate compatible class improvement

If a mask has s fundamental, a adjoint singleton links of which any 11 can be chosen, set k=min(11,s+a), a0=min(a,k), s0=k−a0 (adjoint priority because smaller ratio). Bound unchosen factors by deterministic field4 maxima and then Hölder on chosen k, giving
E∏ r_{n_e}(κ_e)^2 <= .287^(2a0) .597^(2s0) .342^(2(a−a0)) .659^(2(s−s0)).
Higher spin singles n>=3 may use deterministic r_n(4). Conditions as §§1–3, side≥4 even periodic geometry. No moment claim for pair blocks. Relative B*.86^s*.47^a valid any independent singleton count.

Immediate exact recomputation of earlier row10 compatible-mask histogram (same selected masks, no new optimization needed): per label w=min(D*.597^(2s)*.287^(2a)*.52^(2p), B*.86^s*.47^a), theta D12 B3.187, dumbbell D16/3 B1.658. Use rooted count64/10 as prior. Sum λw<=.001081661296218; entire compatible-mask ordered pair HS² (factor1) <1.17e−6 (exact rational upper approx 1.1699911597357227e−6), previous repaired deterministic version4.187e−6. This still only counts pairs admitting jointly private independent selected masks, no blanket row10 claim. Reuse histogram and rational code §5 in private-fundamental-pair-mask note, replace per-mask attenuation factor by this min (D already included), square total without factor4. 

## 7. Exact weighted disjoint re-use (no second raw incidence needed)

Old vertex-disjoint odd-q parity enumeration (§7 private-pair mask note) recorded histogram keys (theta,charge χ,A,S,P), exponent sums over four q. Old rounded per-label weight t_old*3D/3e8 with t_old=ceil(1e8*(.342^(2A)*.659^(2S)*.52^(2P))^(1/4))+1. New geometric squared attenuation using same masks (no reoptimization/cap) improves by ratio
ρ = (.597/.659)^(S/2) (.287/.342)^(A/2).
Round upward q=ceil(ρ*1e6)+1, check fourth-power exact. Then new weight <=old rounded weight * q/1e6. For same-sector pair, decompose ratio product q_i q_j <=cut² + max(q_i q_j−cut²,0), cut=580000. The first term uses exact old disjoint upper W_old (all sectors factor1), excess upper by all pairs of histogram classes, ignoring disjointness. This is valid positive correction and requires no new pair incidence. Exact 261 histogram groups, global weights using 64/10; code:
```js
let rows=[],r=.659**2,a=.342**2,p0=.52**2,scale=1000000n;
// hist is prior raw parity-geometric score histogram, key theta:chi:A:S:P
for(let key in hist){
 let n=BigInt(hist[key]),[th,chi,A,S,P]=key.split(":").map(Number);
 let rho=(.597/.659)**(S/2)*(.287/.342)**(A/2),q=BigInt(Math.ceil(Number(scale)*rho)+1);
 let rn=597n**BigInt(2*S)*287n**BigInt(2*A),rd=659n**BigInt(2*S)*342n**BigInt(2*A);
 if(q**4n*rd<rn*scale**4n)throw Error("ratio");
 let w=BigInt(Math.ceil(1e8*(a**A*r**S*p0**P)**.25)+1)*BigInt(th?36:16);
 if(n*64n%10n)throw Error("count");rows.push({chi,q,w:w*n*64n/10n});
}
let cut=580000n,cor=0n;
for(let i of rows)for(let j of rows)if(i.chi===j.chi){let d=i.q*j.q-cut*cut;if(d>0n)cor+=d*i.w*j.w}
if(cor!==37067612153588706815484478399240470528n)throw Error("correction");
let W=923873065431895542314901504n*cut*cut+cor;
let num=39226n**2n*2402n**20n*W,den=1000000n**2n*10000n**20n*300000000n**2n*scale**2n;
if(!(num*1000000000n<2431n*den))throw Error("disjoint bound");
```
W=347858511364878367250217344344840470528; new exact upper all vertex-disjoint row10 pairs <2.431e−6 (approx 2.4309063830e−6). No relative cap used, so full recomputation may improve. This is a 2.65× improvement over previous all-sector factor1 disjoint bound. Same strategy can reweight ownership histograms if marked exponent sums retained. Full exact marked census was interrupted by hosted runtime replacement; restart with lighter marked batching.

## 8. Own adjacent fundamental pair annealed attenuation <.499

For a selected pair block of two raw fundamental links sharing a plaquette, h in conditional density exp(h·x+g·y+x^T R y) comes from three other plaquettes incident x. Their three opposite raw links are mutually face-independent, exterior (block partner belongs only common plaquette, excluded), and cannot be selected elsewhere due face separation. Side links exterior fixed in full conditioning. Hence H=|h| radial mgf dominated by sum of THREE iid aligned field4 quaternions, via §2 with angular Hölder exponent3. Radial moments use Narayana convolution twice, R_j≤9^j. Common-field Mgf t=.4 exact upper≈11.279057, numerator l,m<=60 tail using 36^l and 9t, e^{12}<3^12, denom Z4(4)^3.

The previously audited pair nuclear bound (q=.164,α=.66,c=.129,R=.659) gives conditional ||E xy^T||_* ≤ b(H)=sup_{M≤R,|x0|≤M} [same formula as private pair §2] depending on H. Exact rational interval grid H,M,x0 width .02 (168300 boxes) upper b(H) per H cell. Use upward integer sqrt (adjust until square>=S), divide rational lower denominator. Compare b_upper(Hcell)^22 Mgf(.4)/expLo(.4 H0²). Exact all cells guard upper /.500^22 <.948 (actual ratio upper≈.947119), and exact .948*.500^22<.499^22. Therefore E ||E xy^T||_*^22 <.499^22 under actual exterior marginal. L22 Hölder jointly across singleton and own-pair blocks (total P≤11) now gives .597 fund singleton/.287 adj singleton/.499 own fundamental pair. No across-block staple independence assumed. Mixed cross-pair covariance stays uniform .546; own pair expectation not used for mixed pair.

Exact checker modifications to §5:
- compute R for 3 quaternions only (s=2..3), mgf(t=2/5) denom Z4(4)^3, tail 2*36^61/(61!62!)+2*(9t)^61/61! times3^12.
- use exact H interval bound from pair-mask note §4, but numerator sqrt upper integer ceil rather than fixed b=.52. For each H cell take max over M,x cell and compare rational moment:
```js
function sqrtUp(x){if(x<=0n)return 0n;let z=BigInt(Math.ceil(Math.sqrt(Number(x))));while(z*z<x)z++;while((z-1n)*(z-1n)>=x)z--;return z}
let q=164n,c=129n,a=660n,d=1000n,Rm=659n,count=0;
for(let H0=0n;H0<3000n;H0+=20n){let H1=H0+20n,best=Q(0);
 for(let M0=0n;M0<Rm;M0+=20n){let M1=M0+20n;if(M1>Rm)M1=Rm;
  for(let x0=-M1;x0<M1;x0+=20n){let x1=x0+20n;if(x1>M1)x1=M1;
   let hxmax=(x1>=0n?H1:H0)*x1,hxmin=(x0>=0n?H0:H1)*x0;
   let denom=4n*d**3n+c*(H0*H0+d*d+2n*hxmin),inner=H1*H1*d*d+2n*a*hxmax*d+a*a*M1*M1;
   if(inner<0n)inner=0n;
   let extra=4n*q*q*d**4n+4n*q*hxmax*d**3n+4n*q*a*M1*M1*d**2n;if(extra<0n)extra=0n;
   let S=M1*M1*inner+extra,base=(d-2n*q)*d*d-a*M0*M0;
   let b=Q(base+sqrtUp(S),denom);if(L(best,b))best=b;count++;
  }
 }
 let v=D(M(P(best,22),mgf),expLo(Q(2n*H0*H0,5n*d*d)));
 if(!L(v,M(Q(948,1000),P(Q(500,1000),22))))throw Error("pair moment");
}
if(count!==168300||!(948n*500n**22n<1000n*499n**22n))throw Error("constant");
```
Here mgf is rational 3-vector t=.4 upper defined above; checker fully executed. Integer sqrt adjustment certifies despite floating initial estimate. Earlier compatible/vertex-disjoint bounds and ongoing capped aggregate intentionally retain conservative .52 pair.

## 9. Extended fundamental moments

Same exact mgf checker and .01 κ interval splitting with exponent24 and26 instead of22; t=525/1000 for p12, t=56/100 for p13. Use exp lower first46 terms (even tighter). Exact author replay proves ||r1(κ)||_{L24}<.598 (max ratio upper .973362), ||r1(κ)||_{L26}<.600 (ratio upper .938882). Thus masks up to13 singleton links can use effective .600 fundamental if needed; adjoint may retain L22 chosen11 + deterministic remaining. These are finite actual staple marginal bounds, not claims for other geometry.

## 10. Own pair relative cap improvement

For an own adjacent fundamental pair block, condition one of its selected variables x on the other y. The mode is fundamental-band in x, its full conditional field ≤4. Apply relative η1<.86, then Cauchy/Jensen over y. Thus the pair's conditional expectation functional relative squared norm on the bilinear subspace ≤.86 (not just ≤1). Tensorize across independent selected singleton/own pair blocks. Improved relative cap is B*.86^(fundamental singles + own fundamental pairs)*.47^adjoint singles. Current capped census uses ηpair=1 conservative, so replay with this refinement can improve sparse-mask/high-overlap classes.

## 11. Own adjacent pair high moments L32/L48/L64

Exact same common aligned3 field mgf and nuclear envelope b(H) as §8, finer rational interval width .01 in H,M,x (1326600 boxes), exact integer upward sqrt. For each H interval, take max rational b_upper over M,x; then for p=16,24,32 compare M3_4(t)*b_upper^(2p)/expLo(t H0²). Rational checker uses t=.55,.77,.97, exp lower first46 terms. Tail mgf same positive 60×60 sum and sum3 Haar moments, bound e^{9t},Z4(12)<=3^12. Author exact PASS:
- own pair L32 <.498 (p16,t=.55,max upper/.498^32=.929233...)
- L48 <.500 (p24,t=.77, ratio .883023...)
- L64 <.502 (p32,t=.97, ratio .787578...).
This remains uniform actual marginal via opposite-link conditional mixture. Independent reviewer analytic audit §8 already passed; high numeric replay pending. Apply Hölder over total selected singleton+own pair blocks ≤p with their L^{2p} constants. For larger masks choose subset with high-moment constants, deterministic .659/.342/.52 for remaining.

Replay modification §8: replace increments20 by10 for all H0,M0,x0 loops, H1=H0+10,M1=M0+10,x1=x0+10. Store max rational b(Hcell) via exact numerator/denom comparisons, use exact integer sqrtUp. Then for tasks [p,t_num,t_den,target] = [16,55,100,498],[24,77,100,500],[32,97,100,502], compute three-vector mgf(t) as before, assert every cell:
```js
let v=D(M(P(b,2*p),mgf),expLo(Q(BigInt(t_num)*H0*H0,BigInt(t_den)*1000000n)));
if(!L(v,P(Q(target,1000),2*p)))throw Error("pair high moment");
```
All 1326600 b boxes exact. Reviewer also independently derived stronger actual-neighbor own pair L22<.493 using M3κ direct dual; see separate note.
