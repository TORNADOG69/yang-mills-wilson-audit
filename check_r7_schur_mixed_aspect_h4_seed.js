// Exact outward fixed-point verification, no floating decisions.
// Mixed-aspect seed with Schur-convex same-axis defect and h4 lower.
const Q=10n**30n, ce=(a,b)=>(a+b-1n)/b, mul=(a,b)=>ce(a*b,Q);
function assert(x,m){if(!x)throw Error(m)}
function powI(t,n){let a=Q,b=Q;for(let i=0;i<n;i++){a=a*t/Q;b=mul(b,t)}return[a,b]}
function logI(xL,xU,N=16){let lo=0n,hi=0n,pL=Q,pU=Q;for(let j=1;j<=N+1;j++){pL=pL*xL/Q;pU=mul(pU,xU);let l=pL/BigInt(j),u=ce(pU,BigInt(j));if(j<=N)lo+=(j%2?l:-u);hi+=(j%2?u:-l)}return[lo,hi]}
const seq=[3,4,6,9,14,21,32,48,72,144];
const ts=[[16461148,19885610,24350286,30409317],[30409418,34368228,39106399,44949556],[44949657,49072462,53842275,59534845],[59534946,62743486,66294562,70315677],[70315778,72865419,75643895,78738610],[78738711,80518843,82418086,84478348],[84478449,85714265,87014783,88400815],[88400916,89786111,91245055,92817999]];
let z=Q*52n/10000n;for(let j=0;j<ts.length;j++){const [n,m,k]=seq.slice(j,j+3).map(BigInt),a=[];let u=z;for(let i=0;i<4;i++){const t=BigInt(ts[j][i])*10n**22n;const [nl,nu]=powI(t,Number(n)),[ml,mu]=powI(t,Number(m)),[kl,ku]=powI(t,Number(k));const [lnL,lnU]=logI(nl,nu),[lmL,lmU]=logI(ml,mu),[lkL,lkU]=logI(kl,ku);assert(3n*n*u<2n*(m-n)*Q,"log2");assert(m*lnL-n*lmU>n*u,"lower g");const [unused,pu]=powI(t,Number(k-m));assert((m-n)*Q>=(k-n)*mul(Q+mu,pu),"Schur derivative");let ai=ce(k*lmU,m)-lkL;ai=ce(ai,10n**20n)*10n**20n;a.push(ai);u=ce(k*u,m)+ai;}z=a[3];console.log(seq.slice(j,j+3),String(z));}
assert(z<12n*Q/1000n,"dyadic threshold");
function P(x){let[a,b=""]=x.split("."); return BigInt(a||"0")*Q+BigInt((b+"0".repeat(30)).slice(0,30))}
function sqrtUpper(x){let l=0n,h=Q;while(h*h<x*Q)h*=2n;while(h-l>1n){const m=(h+l)/2n;if(m*m>=x*Q)h=m;else l=m}return h}
let h=P(".00415"),M=P(".05"),L=P("1.156195"),E=P(".00318"),A=P(".002480499"),co=P(".016342190"),eta=P(".102829"),E_A=P(".032888");
let hsq=mul(h,h);assert(4n*h*(M+hsq) < 3n*P(".0052")*(M+hsq)+3n*h*h,"h4 sharpened z strict");
assert(2n*h<4n*M/3n,"increasing");
const root=sqrtUpper(E);let trace=A+mul(E,root)+3n*mul(co,root)+3n*mul(eta,E);
let target=(L*L*L/(Q*Q))*h/Q;assert(trace<target,"trace cube cap");
let EAroot=sqrtUpper(E_A),Etotal=mul(EAroot+root,EAroot+root);assert(Etotal*Q*Q<M*L*L,"h2 cap");
console.log("PASS",String(z),String(trace),String(target));

