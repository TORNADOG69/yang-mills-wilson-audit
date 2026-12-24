// Exact outward fixed-point verification, no floating decisions.
// Mixed-aspect seed with Schur-convex same-axis defect and h4 lower.
const Q=10n**30n, ce=(a,b)=>(a+b-1n)/b, mul=(a,b)=>ce(a*b,Q);
function assert(x,m){if(!x)throw Error(m)}
function powI(t,n){let a=Q,b=Q;for(let i=0;i<n;i++){a=a*t/Q;b=mul(b,t)}return[a,b]}
function logI(xL,xU,N=16){let lo=0n,hi=0n,pL=Q,pU=Q;for(let j=1;j<=N+1;j++){pL=pL*xL/Q;pU=mul(pU,xU);let l=pL/BigInt(j),u=ce(pU,BigInt(j));if(j<=N)lo+=(j%2?l:-u);hi+=(j%2?u:-l)}return[lo,hi]}
const seq=[3,4,6,9,13,19,27,38,52,68,136];
const ts=[[16571503,20027327,24538206,30671208],[30671309,34678361,39482549,45423379],[45423480,48964154,52991062,57677131],[57677232,60835879,64364540,68397524],[68397625,70759031,73331364,76183578],[76183679,77976733,79909023,82023956],[82024057,83283198,84623118,86065914],[86066015,86910843,87801141,88746906],[88747007,90216750,91817804,93631816]];
let z=Q*53n/10000n;for(let j=0;j<ts.length;j++){const [n,m,k]=seq.slice(j,j+3).map(BigInt),a=[];let u=z;for(let i=0;i<4;i++){const t=BigInt(ts[j][i])*10n**22n;const [nl,nu]=powI(t,Number(n)),[ml,mu]=powI(t,Number(m)),[kl,ku]=powI(t,Number(k));const [lnL,lnU]=logI(nl,nu),[lmL,lmU]=logI(ml,mu),[lkL,lkU]=logI(kl,ku);assert(3n*n*u<2n*(m-n)*Q,"log2");assert(m*lnL-n*lmU>n*u,"lower g");const [unused,pu]=powI(t,Number(k-m));assert((m-n)*Q>=(k-n)*mul(Q+mu,pu),"Schur derivative");let ai=ce(k*lmU,m)-lkL;ai=ce(ai,10n**20n)*10n**20n;a.push(ai);u=ce(k*u,m)+ai;}z=a[3];console.log(seq.slice(j,j+3),String(z));}
assert(z<2254n*Q/100000n,"dyadic threshold");assert(4304n*2254n*Q<100n*100000n*Q,"q<1");console.log("PASS q<.971");
