// Exact outward fixed-point verification, no floating decisions.
// Mixed-aspect seed with Schur-convex same-axis defect and h4 lower.
const Q=10n**30n, ce=(a,b)=>(a+b-1n)/b, mul=(a,b)=>ce(a*b,Q);
function assert(x,m){if(!x)throw Error(m)}
function powI(t,n){let a=Q,b=Q;for(let i=0;i<n;i++){a=a*t/Q;b=mul(b,t)}return[a,b]}
function logI(xL,xU,N=16){let lo=0n,hi=0n,pL=Q,pU=Q;for(let j=1;j<=N+1;j++){pL=pL*xL/Q;pU=mul(pU,xU);let l=pL/BigInt(j),u=ce(pU,BigInt(j));if(j<=N)lo+=(j%2?l:-u);hi+=(j%2?u:-l)}return[lo,hi]}
const seq=[3,4,6,9,13,19,27,38,51,68,136];
const G=10n**12n;const H=Q*433n/100000n,M=Q*7n/100n,A=Q*12n/100n,hs=mul(H,H);let z=ce(4n*H,3n)-(H*H/(M+hs));let all=[];
for(let j=0;j<seq.length-2;j++){const [n,m,k]=seq.slice(j,j+3).map(BigInt),a=[],ts=[];let u=z;for(let i=0;i<4;i++){
if(j===0&&i===0){let ai=ce(k*mul(A,H),m);a.push(ai);ts.push("direct:"+String(ai));u=ce(k*u,m)+ai;continue}
assert(3n*n*u<2n*(m-n)*Q,"log2");
function g(ti){let t=ti*(Q/G),[nl,nu]=powI(t,Number(n)),[ml,mu]=powI(t,Number(m)),[lnL,lnU]=logI(nl,nu),[lmL,lmU]=logI(ml,mu);return m*lnL-n*lmU;}
let lo=0n,hi=G;while(hi-lo>1n){let mid=(hi+lo)/2n;if(g(mid)>n*u)hi=mid;else lo=mid;}
const t=hi*(Q/G);assert(g(hi)>n*u,"g");
const [ml,mu]=powI(t,Number(m)),[kl,ku]=powI(t,Number(k)),[lmL,lmU]=logI(ml,mu),[lkL,lkU]=logI(kl,ku);

let ai=ce(k*lmU,m)-lkL;ai=ce(ai,10n**18n)*10n**18n;a.push(ai);ts.push(String(hi));u=ce(k*u,m)+ai;}
z=a[3];all.push(ts);console.log(seq.slice(j,j+3),String(z));}
assert(z<232n*Q/10000n,"dyadic threshold");console.log("direct first axis h3=.00433 PASS",JSON.stringify(all));