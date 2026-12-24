# Actual-neighbor radial self-consistency for beta1 Wilson staples (2026-12-24)

**Proved finite 4³ spatial SU2 isotropic Wilson.** Improves earlier actual-staple moment by using actual neighbor staple field distribution, not frozen field4 supremum. No continuum or omitted-tail claim.

## 1. Self-consistent radial inequality

For any original raw edge e, staple radius κ_e=|sum of four unit-quaternion staples|. Four opposite parallel staple links o_i distinct, face-independent (offsets ±transverse axes), original conditionals given all other raw links including e and side links factor as independent vMF with fields h_i. Rotating each opposite raw quaternion to its staple product rotates its field, preserves magnitude h_i=κ_{o_i}, the ACTUAL four-staple field of that opposite link in the same configuration (its own staple uses only other links, and no other o_j appears in it because opposite links independent). This equality of field magnitudes is exact, not an independence assumption on h_i. Conditional Gaussian identity:
E[e^{t κ_e²}|exterior] = E_{R,Y} ∏ f_i(R,Y), f_i=Z4(|h_i+RY|)/Z4(|h_i|), G=RY~N(0,2tI).
Angular Hölder then radial Hölder gives
E_R ∫_Y∏ f_i <= E_R ∏(∫ f_i^4)^(1/4) <= ∏(E_R∫ f_i^4)^(1/4) = ∏ M_{κ_{o_i}}(t)^(1/4)
<= (1/4) ∑_i M_{κ_{o_i}}(t).
Here M_h(t)=E e^{t|sum of four iid vMF common field h|²}. Conditional h_i magnitudes frozen. On isotropic periodic Wilson, each κ_{o_i} has exactly same marginal law as κ_e by translations/rotations (indeed parallel opposite links already translations). Integrate actual full μ:
**Eμ e^{tκ²} <= Eμ M_κ(t), all t>=0.**

Earlier uniform bound E μ e^{tκ²}<=M_4(t) follows common-field radial likelihood ratio; new inequality is stronger and retains actual unknown radial distribution. If κ_e belongs singleton selected mask, it depends only exterior (no other selected link in any incident plaquette). Its law under exterior marginal is EXACT same as μ law; thus use this unconditional estimate inside Hölder across selected singleton factors. Unlike old uniform conditional bound, do NOT assert self-consistency for arbitrary frozen exterior, only actual marginal under μ. No issue that opposite link fields use selected link e: self-consistency is evaluated under original law before marginalizing, then κ_e unaffected by marginalization.

## 2. Exact affine majorants and improved L22

If M_h(t)<=A+B e^{t h²} pointwise for 0<=h<=4, B<1, self-consistency implies Eμ e^{tκ²}<=A/(1−B). Exact rational interval grid-width .01:
- t=.5, A=112, B=.17, all 400 intervals pass. Eμ e^{.5κ²} <=112/.83.
- t=.975, A=42500, B=.11, all pass. Eμ e^{.975κ²} <=42500/.89.

For first inequality use bound M_{h_1}(t) at upper interval endpoint (monotone h by radial tilt), lower exp approximation at h_0. Common-field mgf numerator variable h polynomial:
M_h(t)= [∑_{l,m} (h²/4)^l t^m R_{l+m}/(l!(l+1)!m!)] / Z4(h)^4.
R_j Narayana radial Haar moments as staple note. Truncate l,m<=60; uniform tail via h²/4<=4,R_j<=16^j, e^{16t},Z4(16)<=3^16. Lower denominator first21 positive terms. Exact finite sum with common denominator powers for h=i/100.

Then for n1 use t=.5 and self-consistent mgf, n2 t=.975; same 400 κ split intervals for r_n(κ)^22 e^{-tκ²}. Exact replay:
- Eμ r1(κ)^22 <.912 * .588^22 < .586^22.
- Eμ r2(κ)^22 <.881 * .282^22 < .281^22.
Thus actual staple L22 effective **.586 fundamental / .281 adjoint**, improving uniform conditional .597/.287. Proof uses only actual same-law opposite field distribution, not source-weighted or continuum claims. Apply to singleton masked conditional-mean L² by unconditional exterior marginal and Hölder, ≤11 selected blocks; relative cap as before. Own pair .499 remains old bound; no self-consistency own-pair improvement yet.

## 3. Rational affine replay

Use rational helpers and R_j, rr(n,k), expLo from actual-staple note §5. For variable h endpoint h=i/100, coefficients precomputed t fixed. Complete new core:
```js
for(let [n,ta,tb,A0,bnum,target,ratioCap]of [[1,500,1000,112,17,588,912],[2,975,1000,42500,11,282,881]]){
 let K=60,a=BigInt(ta),b=BigInt(tb),den=F[K]*F[K+1]*F[K]*b**BigInt(K)*40000n**60n,
 ms=Array.from({length:61},(_,m)=>a**BigInt(m)*b**BigInt(K-m)*(F[K]/F[m])),coef=[];
 for(let l=0;l<=K;l++){let z=0n;for(let m=0;m<=K;m++)z+=ms[m]*R[l+m];coef[l]=z*(F[K]/F[l])*(F[K+1]/F[l+1])}
 let tl=Q(2n*64n**61n,F[61]*F[62]),tm=M(Q(2,F[61]),P(Q(16n*a,b),61)),tail=M(Q(3n**16n),A(tl,tm));
 let B=Q(bnum,100),aa=Q(A0);
 for(let i=0;i<400;i++){
  let h1=BigInt(i+1),num=0n;for(let l=0;l<=K;l++)num+=coef[l]*h1**BigInt(2*l)*40000n**BigInt(K-l);
  let zlo=Q(0);for(let l=0;l<=20;l++)zlo=A(zlo,Q(h1**BigInt(2*l),40000n**BigInt(l)*F[l]*F[l+1]));
  let m=D(A(Q(num,den),tail),P(zlo,4)),up=A(aa,M(B,expLo(Q(a*BigInt(i)*BigInt(i),b*10000n))));
  if(!L(m,up))throw Error("affine");
 }
 let mg=D(aa,Q(100-bnum,100)),T=M(Q(ratioCap,1000),P(Q(target,1000),22));
 for(let i=0;i<400;i++){let lo=Q(i,100),hi=Q(i+1,100),u=rr(n,hi)[1];let z=D(M(mg,P(u,22)),expLo(M(Q(a,b),M(lo,lo))));if(!L(z,T))throw Error("moment");}
}
if(!(912n*588n**22n<1000n*586n**22n&&881n*282n**22n<1000n*281n**22n))throw Error("constants");
console.log("PASS");
```
Author replay PASS max ratios .911841... and .880628...; reviewer pending.

## 4. Direct radial dual next

Self-consistency gives Eμ[d_t(κ)]<=0 where d_t(h)=e^{t h²}−M_h(t). Any nonnegative coefficients c_j and pointwise bound f(h)<=α+∑ c_j d_{t_j}(h) imply Eμ f<=α. In particular f=r_n(h)^22, direct one-constraint envelope avoids the two-stage mgf optimization. Numerical candidates t=.37,c≈3.5274e−7 gives effective fundamental .57522; t=.89,c≈4.5835e−17 adjoint .27513. Not certified yet. Exact interval rational verification next; multi-constraint LP possible with nonnegative coefficients and same pointwise guards.

## 5. Direct one-/two-cut dual (fundamental one-cut certified)

From §1 d_t(h)=exp(t h²)-M_h(t), actual E d_t(κ)<=0. Pointwise r_n(h)^22 <= α + sum positive c_j d_{t_j}(h) implies E r_n(κ)^22<=α. For n1 t=.37, c=353/10^9, α=.578^22, exact author split checker grid .005 (800 intervals) passes max envelope/α<.968 (actual .967809). Thus **fundamental actual L22<.578**, improving affine .586. Direct guard on interval [lo,hi] uses monotonic r_n and M_h: upper r_n(hi)^22 + c M_hi(t) − c expLo(t lo²) <=α. Exact upper Mgf polynomial as §3 but h-grid denominator 4*(200)^2. No subtraction of uncertain sign: c positive and use lower positive exp series in subtract term.

Adjoint one-cut t=.89,c=458/10^19,target .278 failed coarse .005 interval (upper ratio1.27078 due cancellation near κ3.72; numerical value not disproved). Adaptive finer intervals with two cuts t=.05,1 and positive c1=11036/10^16=1.1036e−12,c2=999/10^20=9.99e−18, numerical optimum eff≈.2733, checker target .275 running. Fundamental adaptive finer target .576 also pending. All earlier certified constants safe.

## 6. Final adaptive direct radial dual exact PASS .576/.275

Fundamental: one t=.37,c=353/10^9, target α=.576^22. Adjoint: two cuts t1=.05,c1=11036/10^16; t2=1,c2=999/10^20, target α=.275^22. Coefficients nonnegative. Exact adaptive intervals in h∈[0,4] with grid units1/6400: initial width64 (.01), split failing intervals until accepted (no failures). Upper f(hi)+∑c_j(M_hi(t_j)−expLo(t_j lo²)). Fundamental 658 tested intervals, max depth3, max accepted ratio≈.999964; adjoint 570 tested, depth3, ratio≈.998739. Independent reviewer EXACT replay PASS both via outward 80-digit fixed-point arithmetic. Therefore **actual unconditional staple L22 norm r1<.576, r2<.275**. Same singleton exterior marginal conditions and ≤11 selected factors Hölder. This improves previous uniform field .597/.287 and affine neighbor .586/.281. No assertion arbitrary exterior conditional, only actual normalized law.

Author replay modification of §3: grid=6400, grid2=4grid²; precompute polynomial coefficients M numerator with denominator grid2^60 and Z4 lower denominator grid2^20; evaluate at grid h=i/grid by Horner. expLo first46 positive terms. For each task terms, target T:
```js
// upperM(t,h) uses exact common-field polynomial bound §3 with h=i/6400;
// lowerExp(t,h) is expLo(t h²), rr(n,h) upper Bessel.
let tasks=[{n:1,cuts:[[37,100,353n,1000000000n]],target:576},
           {n:2,cuts:[[5,100,11036n,10000000000000000n],[1,1,999n,100000000000000000000n]],target:275}];
for(let {n,cuts,target} of tasks){
 let T=P(Q(target,1000),22),tested=0;
 function test(lo,hi){
  tested++;let z=P(rr(n,Q(hi,6400)),22);
  for(let [ta,tb,cn,cd] of cuts){let t=Q(ta,tb),c=Q(cn,cd);z=A(z,M(c,sub(upperM(t,Q(hi,6400)),expLo(M(t,P(Q(lo,6400),2))))));}
  if(L(z,T))return;
  if(hi-lo<=1)throw Error("failed");
  let mid=(lo+hi)>>1;test(lo,mid);test(mid,hi);
 }
 for(let lo=0;lo<25600;lo+=64)test(lo,lo+64);
 console.log("PASS",n,tested);
}
```
Here upperM general exact §3 polynomial evaluation with t≤1, lower denominator Z4(h) first21 and positive rectangle tail; rr upper Bessel; sub rational subtraction. Strict orientation f and M at hi, exp at lo. Independent full fixed-point checker replayed same counts.

## 7. Stronger self-consistency for every even radial moment

**Analytic proof (peer audit pending).** Let K_m(h)=E_{4 iid common vMF field h}|sum X_i|^{2m}. Actual neighbor law satisfies Eμ κ^{2m}<=Eμ K_m(κ) for every integer m>=1, not merely exponential moments. Proof:

Condition four opposite raw links as §1, fields h_i arbitrary directions v_i. Let Y∈S³ uniform. For fixed X_i, angular average (Y·sum X_i)^{2m}=c_m |sum X_i|^{2m}, c_m>0. Expand multinomial over ℓ_i summing 2m. Directional moment g_ℓ(h,v·Y)=E_{vMF h v}(Y·X)^ℓ = derivative at s=0 of Z4(|h v+sY|)/Z4(h). Since Z4 power series in squared argument has positive coefficients, derivative is polynomial in c=v·Y with nonnegative coefficients times c^j, j same parity as ℓ. Therefore sign =sign(c)^ℓ and absolute value nondecreasing in |c|. (At h=0 odd moments zero, fine.)

For each tuple ℓ_i, angular integral of product g_i <=integral of absolute product. By layer cake of nonnegative monotone functions of |v_i·Y|, intersection measure of corresponding double caps <=minimum of their measures, attained when all axes v_i equal common v (nested caps). Thus integral absolute product maximal when all axes align, keeping field magnitudes. Total ℓ parity even, so aligned product signs multiply positive, absolute equals ordinary product. Hence conditional radial moment <=common-direction conditional moment at respective magnitudes h_i.

Expand each aligned g_ℓ via SU2 characters: (Y·X)^ℓ=2^{-ℓ} χ1(Y^{-1}X)^ℓ =2^{-ℓ}∑_j m_{ℓ,j} χ_j(Y^{-1}X), with multiplicities m≥0 from ℓ fundamental tensor products. vMF convolution gives g_ℓ=2^{-ℓ}∑_j m_{ℓ,j} r_j(h_i) χ_j(Y^{-1}v). Haar angular integral of product χ_j is tensor singlet multiplicity, nonnegative integer. Therefore resulting aligned radial moment is a polynomial with NONNEGATIVE coefficients in products ∏_i r_{j_i}(h_i). r_j≥0 increasing in h. The actual opposite-link fields h_i=κ_{o_i} have identical marginal law κ under isotropic Wilson, though correlated. For nonnegative monotone scalar functions f_i, layer cake gives E∏ f_i(h_i) <= E∏ f_i(κ), since intersection tail probability <=minimum marginal probabilities, attained by common variable (nested events). Apply termwise polynomial after averaging actual fields. Divide positive c_m. This proves self-consistent even moment inequality.

For m=1 recovers K_1(h)=4+12r1(h)^2. General m can compute K_m(h) using exact radial moments R_n and same field tilt:
K_m(h)= [∑_{l>=0}(h²/4)^l R_{l+m}/(l!(l+1)!)] / Z4(h)^4.
No exponential m-sum needed, simpler and sharper exact intervals. Direct dual with positive coefficients of h^{2m}−K_m(h) can optimize any increasing target f(h), constraints stronger than positive mixtures of mgf. This is actual unconditional law only.

Next: choose numerical dual cuts m for r1/r2 high moments, check exact pointwise rational. Current mgf dual constants .576/.275 already certified.

## 8. Exact polynomial radial dual high moments (L22, L32/L48/L64)

Use §7 all-even radial self-consistency (independent analytic PASS). Positive coefficients c1,c2 for cuts m1=1,m2 below:
r_n(h)^(2p) <= α + c1[h²−K1(h)] + c2[h^(2m2)−K_m2(h)], α=target^(2p).
Pointwise outward fixed-point BigInt checker, scale10^100, all pass. Adaptive h grid units1/6400, starting intervals width64=.01, bisect only failing. Denominator lower exact, positive numerators ceil, negative powers subtract floor. K1 upper exact 4+12r1_upper². K_m upper positive radial series l<=60 with tail <=16^m *2*64^61/(61!62!) and Z4 lower first21 terms. R computed exact Narayana moments up to120, exceeds max m2+60=97. Bessel r upper first21 terms plus twice next; power repeated upward round. No floating arithmetic in checker.

Table columns n,p,m2,c1,c2,target, tested intervals/maxdepth/max accepted ratio:
- 1,11,6,9633/10^10,7299/10^15,.5755,538/2/.99953896
- 2,11,12,8255/10^17,20045/10^29,.274,1980/6/.99995784
- 1,16,8,62876/10^13,397824/10^21,.586,606/2/.99812880
- 1,24,12,33833/10^16,785475/10^29,.597,654/3/.99988772
- 1,32,16,198744/10^20,157054/10^36,.605,550/2/.99774714
- 2,16,18,642498/10^24,276667/10^42,.284,1382/5/.99872968
- 2,24,27,528373/10^32,145920/10^60,.296,974/4/.99614406
- 2,32,37,184671/10^39,514497/10^80,.306,730/4/.99541811

Thus actual unconditional staple norms (fund/adj):
L22 <.5755/.274 (author exact, independently certified mgf alternative .576/.275);
L24 <.577/.275 and L26 <.580/.277 (independent reviewer polynomial dual exact PASS, separate checker);
L32 <.586/.284, L48 <.597/.296, L64 <.605/.306 (author exact, independent replay pending).
This allows Hölder over up to 32 selected singleton factors with p≥number, choose subset for larger. Own pair .499 known L22 only, so if total factors exceed11 use deterministic .52 for pair outside chosen11 or use Hölder splitting carefully. No uniform frozen-exterior claim; actual exterior marginal only, selected singleton opposite-link compatibility as prior. No continuum.

Standalone checker:
```js
let F=[1n];for(let i=1;i<=160;i++)F[i]=F[i-1]*BigInt(i);let choose=(n,k)=>F[n]/(F[k]*F[n-k]),R=Array(121).fill(1n);
for(let s=2;s<=4;s++){let rr=[];for(let n=0;n<=120;n++){let z=0n;for(let k=0;k<=n;k++){let c=choose(n+1,k)*choose(n+1,k+1);if(c%BigInt(n+1))throw Error("narayana");z+=c/BigInt(n+1)*R[k]}rr[n]=z}R=rr}
let grid=6400n,D0=4n*grid*grid,gp=Array.from({length:61},(_,i)=>D0**BigInt(i)),SCALE=10n**100n;
let ceil=(a,b)=>(a+b-1n)/b;
function horner(co,x){let K=co.length-1,z=co[K];for(let l=K-1;l>=0;l--)z=z*x+co[l]*gp[K-l];return z}
let zcoef=Array.from({length:21},(_,l)=>(F[20]/F[l])*(F[21]/F[l+1])),zden=F[20]*F[21]*gp[20],zc=new Map();
function zlo(h){if(!zc.has(h))zc.set(h,[horner(zcoef,BigInt(h)**2n),zden]);return zc.get(h)}
function I(n,h,up){let K=20,x=BigInt(h)**2n,co=Array.from({length:K+1},(_,l)=>(F[K]/F[l])*(F[K+n]/F[l+n])),nu=horner(co,x)*BigInt(h)**BigInt(n),de=F[K]*F[K+n]*gp[K]*(2n*grid)**BigInt(n);if(up){let tn=2n*BigInt(h)**BigInt(2*21+n),td=(2n*grid)**BigInt(2*21+n)*F[21]*F[21+n];nu=nu*td+tn*de;de*=td}return[nu,de]}
let rc=new Map();function rup(n,h){let k=n+":"+h;if(rc.has(k))return rc.get(k);if(!h){rc.set(k,0n);return 0n}let x=I(n+1,h,true),y=I(1,h,false),r=ceil(x[0]*y[1]*SCALE,x[1]*y[0]);rc.set(k,r);return r}
function powUp(x,n){let z=SCALE;for(let i=0;i<n;i++)z=ceil(z*x,SCALE);return z}
function makeK(m,cn,cd){cn=BigInt(cn);cd=BigInt(cd);
 if(m===1)return function(h){let r=rup(1,h),K=4n*SCALE+12n*ceil(r*r,SCALE);return ceil(cn*K,cd)}
 let K=60,co=Array.from({length:61},(_,l)=>R[l+m]*(F[K]/F[l])*(F[K+1]/F[l+1])),den=F[K]*F[K+1]*gp[K],tn=2n*16n**BigInt(m)*64n**61n,td=F[61]*F[62],cache=new Map();
 return function(h){if(cache.has(h))return cache.get(h);let n=horner(co,BigInt(h)**2n)*td+tn*den,d=den*td,z=zlo(h);n*=z[1]**4n;d*=z[0]**4n;let v=ceil(cn*n*SCALE,cd*d);cache.set(h,v);return v}
}
let tasks=[
 [1,11,6,9633n,10n**10n,7299n,10n**15n,1151n,2000n],
 [2,11,12,8255n,10n**17n,20045n,10n**29n,274n,1000n],
 [1,16,8,62876n,10n**13n,397824n,10n**21n,586n,1000n],
 [1,24,12,33833n,10n**16n,785475n,10n**29n,597n,1000n],
 [1,32,16,198744n,10n**20n,157054n,10n**36n,605n,1000n],
 [2,16,18,642498n,10n**24n,276667n,10n**42n,284n,1000n],
 [2,24,27,528373n,10n**32n,145920n,10n**60n,296n,1000n],
 [2,32,37,184671n,10n**39n,514497n,10n**80n,306n,1000n]
];
for(let [n,p,m,c1n,c1d,c2n,c2d,tn,td]of tasks){
 let K1=makeK(1,c1n,c1d),K2=makeK(m,c2n,c2d),target=tn**BigInt(2*p)*SCALE/td**BigInt(2*p),tested=0,depth=0,max=0n,fc=new Map();
 function fhi(h){if(fc.has(h))return fc.get(h);let v=powUp(rup(n,h),2*p);fc.set(h,v);return v}
 function test(lo,hi,dep){tested++;depth=Math.max(depth,dep);let h=BigInt(lo),v=fhi(hi)+K1(hi)+K2(hi)-c1n*h*h*SCALE/(c1d*grid*grid)-c2n*h**BigInt(2*m)*SCALE/(c2d*grid**BigInt(2*m));
  if(v<target){if(v>max)max=v;return}if(hi-lo<=1)throw Error("failed");let mid=(lo+hi)>>1;test(lo,mid,dep+1);test(mid,hi,dep+1);
 }
 for(let lo=0;lo<25600;lo+=64)test(lo,lo+64,0);
 console.log("PASS",n,p,m,tested,depth,String(max*100000000n/target));
}
```

All tails positive, rounding direction certified. R recurrence exact. At h=0 Bessel ratio zero by continuity; K_m computed with Zlo=1. These stronger constants concern actual law; not sufficient alone to claim full omitted tail.

## 9. Count-specific singleton small moments p=1..10 (exact author replay)

Same polynomial dual checker §8 with m1=1 and m2 as listed, positive coefficients c1n/c1d,c2n/c2d. All adaptive interval checks pass (failed=0). Target integers scaled1e3, L^{2p} norms:
fundamental p1..10 = [.539,.539,.545,.550,.555,.560,.564,.567,.571,.574]
adjoint p1..10 = [.216,.228,.239,.246,.252,.257,.262,.266,.269,.272].
Use actual number of selected singleton/other moment blocks when applying Hölder; much stronger than uniform L22 for sparse masks. For example one fundamental singleton mean L² amplitude .539 rather than .5755/.597, adjoint .216 rather than .274/.287. Own pair count-specific moments not included here.

Exact task table compatible §8 checker (n,p,m2,c1n,c1d,c2n,c2d,targetNumerator, targetDenominator=1000):
```js
let tasks=[
 [1,1,1,336449n,10000000n,0n,1n,539n,1000n],
 [1,2,1,194239n,10000000n,0n,1n,539n,1000n],
 [1,3,2,538887n,100000000n,179636n,1000000000n,545n,1000n],
 [1,4,2,107993n,100000000n,137738n,1000000000n,550n,1000n],
 [1,5,2,188425n,100000000000n,776165n,10000000000n,555n,1000n],
 [1,6,3,116010n,1000000000n,173946n,100000000000n,560n,1000n],
 [1,7,4,579581n,10000000000n,493324n,10000000000000n,564n,1000n],
 [1,8,4,146042n,10000000000n,206611n,10000000000000n,567n,1000n],
 [1,9,5,726729n,100000000000n,606189n,1000000000000000n,571n,1000n],
 [1,10,5,197946n,100000000000n,243500n,1000000000000000n,574n,1000n],
 [2,1,2,114205n,10000000n,117423n,10000000000n,216n,1000n],
 [2,2,2,129841n,1000000000n,638313n,10000000000n,228n,1000n],
 [2,3,4,332085n,10000000000n,267930n,10000000000000n,239n,1000n],
 [2,4,5,226188n,100000000000n,200657n,1000000000000000n,246n,1000n],
 [2,5,6,166862n,1000000000000n,144612n,100000000000000000n,252n,1000n],
 [2,6,7,132185n,10000000000000n,103164n,10000000000000000000n,257n,1000n],
 [2,7,8,108863n,100000000000000n,738583n,10000000000000000000000n,262n,1000n],
 [2,8,9,965780n,10000000000000000n,529606n,1000000000000000000000000n,266n,1000n],
 [2,9,11,104711n,10000000000000000n,295827n,1000000000000000000000000000n,269n,1000n],
 [2,10,12,896359n,1000000000000000000n,211275n,100000000000000000000000000000n,272n,1000n]
];
```
Results tested intervals/depth/max accepted ratio:
```
1 1 400 0 0.99803975
1 2 400 0 0.9960868
1 3 400 0 0.99227787
1 4 400 0 0.99093928
1 5 506 1 0.99937279
1 6 400 0 0.99671308
1 7 442 1 0.99963592
1 8 490 1 0.99936166
1 9 436 1 0.99984573
1 10 466 1 0.99994752
2 1 400 0 0.99922532
2 2 514 1 0.99990535
2 3 400 0 0.99594774
2 4 460 1 0.99974394
2 5 486 1 0.99741587
2 6 608 2 0.99969273
2 7 626 2 0.99710946
2 8 786 3 0.9999074
2 9 460 1 0.9927422
2 10 464 1 0.995834
```
Actual unconditional law only. Independent reviewer already confirmed all-even theorem; these small numeric tasks author exact, independent replay pending.

## 10. Higher representation singleton L22 (n=3,4,5)

Same all-even polynomial direct dual, m1=1, exponent p=11. Fixed-point scale10^120 (instead of10^100, to safely resolve tiny moments), adaptive grid same. Exact tasks:
```js
let tasks=[
 [3,11,21,111786n,10n**27n,213353n,10n**49n,1090n,10000n],
 [4,11,30,620000n,10n**38n,424324n,10n**70n,372n,10000n],
 [5,11,41,301610n,10n**49n,131986n,10n**94n,115n,10000n]
];
```
All author exact PASS, tested/depth/max accepted ratio n3:770/3/.99829164; n4:944/4/.99447336; n5:652/4/.98917652. Thus actual unconditional L22 norm of r3<.109, r4<.0372, r5<.0115 (vs deterministic field4 approximately .1451,.0517,.016? respectively). Use same singleton conditional mask attenuation via exterior marginal and Hölder, mixed labels any n with verified norms; unverified n>=6 deterministic field4. No general arbitrary-exterior conditional improvement asserted.

## 11. Count-specific actual-neighbor own adjacent pair moments p=1..11

For own pair external field H=sum3 opposite staples (common plaque excluded), same actual-neighbor angular and radial Hölder exponent3 then AMGM gives E exp(t H²) <= E M_{3,κ}(t). Full original conditionals including x,y, opposite fields actual staple magnitudes same law κ by translations, no independence on their fields. H exterior measurable, so unconditional actual law is the marginal used for masks. Here M3_h uses three-Haar radial moments (Narayana two convolutions, radius≤3), radial tilt Z4(h r)/Z4(h)^3. Apply exact m=1 self-consistency cut d1(h)=h²−4−12 r1(h)^2. Find positive c,A with pointwise M3_h(t)≤A+c d1(h), then E exp(tH²)≤A. Exact outward interval grid .01/adaptive (for last cut only depth1), positive upper M3(hi), K1(hi), negative lower h²(lo), all pass.

Reuse exact pair b(H) nuclear envelope (q=.164,α=.66,c=.129,R=.659) finer .01 H,M,x grid (1,326,600 boxes), exact upward sqrt; for each H cell upper b^2p * A/expLo(t H0²). All author exact PASS. Table columns p, t numerator /1000, c numerator /1e8, A numerator /1e6, target L^{2p}*1000, tested dual intervals, moment ratio upper:
```
1 55 1423416 1308615 482 400 0.998721
2 105 3428607 1679077 483 400 0.994475
3 150 6070148 2115430 484 400 0.990005
4 195 9828598 2681610 485 400 0.984147
5 235 14456932 3327553 486 400 0.976318
6 275 20728010 4148014 487 400 0.965817
7 315 29200443 5193709 488 400 0.95229
8 350 39002127 6345059 488 400 0.966541
9 385 51716664 7776249 489 400 0.949271
10 415 65572028 9279967 490 400 0.928152
11 450 86141778 11437111 490 416 0.944619
```
Thus count-specific own pair moment norms = [.482,.483,.484,.485,.486,.487,.488,.488,.489,.490,.490]. Stronger than uniform aligned3 .499 and independent reviewer .493 actual-neighbor L22. Independent alternative proof of reviewer .493 follows from stronger .490; analytic geometry and moment dual pass.

Exact checker using prior fixed-point polynomial M3_h, L22 own pair envelope §8 actual-staple note:
- R recurrence with 3 vectors, compute M3_h(t) upper with numerator polynomial l,m<=60, three-vector radial moments, tail 2*36^61/(61!62!)+2*(9t)^61/61! times3^12, denominator Z4(h)^3 first21 positive terms.
- for each table row, dual pointwise upper M3_hi(t)+c*(4+12r1_upper(hi)^2)−c lo² <= A (rational fixed-point). Intervals grid1/6400 width64, bisection if fail.
- for each H0 cell and b upper from .01 envelope, check A*b^{2p}/expLo(t H0²) < target^{2p}. Positive series exp lower 40 terms.
No arbitrary frozen-exterior bound claimed. Actual marginal Hölder across count of selected singleton+own-pair blocks using corresponding p table. Mixed cross pair separately .719 annealed side bound.
