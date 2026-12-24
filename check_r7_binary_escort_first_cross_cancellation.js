// Exact outward fixed-point verification, no floating decisions.
// Mixed-aspect seed with Schur-convex same-axis defect and h4 lower.
const Q=10n**30n, ce=(a,b)=>(a+b-1n)/b, mul=(a,b)=>ce(a*b,Q);
function assert(x,m){if(!x)throw Error(m)}
function powI(t,n){let a=Q,b=Q;for(let i=0;i<n;i++){a=a*t/Q;b=mul(b,t)}return[a,b]}
function logI(xL,xU,N=16){let lo=0n,hi=0n,pL=Q,pU=Q;for(let j=1;j<=N+1;j++){pL=pL*xL/Q;pU=mul(pU,xU);let l=pL/BigInt(j),u=ce(pU,BigInt(j));if(j<=N)lo+=(j%2?l:-u);hi+=(j%2?u:-l)}return[lo,hi]}
function P(v){let[a,b=""]=v.split(".");return BigInt(a||"0")*Q+BigInt((b+"0".repeat(30)).slice(0,30))}
function rt(x){if(!x)return 0n;let l=0n,h=Q;while(h*h<x*Q)h*=2n;while(h-l>1n){let m=(h+l)/2n;if(m*m>=x*Q)h=m;else l=m}return h}
const mult=[1n,3n,3n,1n],T=[".004344343432517053154477083988",".000405488937516703125848303736",".000016048205453462917207813737",".000001234055225644787632619077"].map(P),E=[".051148124857185963492904138214",".009340834970757978831572805470",".001271267518130953696404137996",".000210740639435686337768388658"].map(P),O=[".126489743705731936996065884291",".068535262572686829537074569098",".019620363204337835278231669718",".007058466"].map(P);
const sum=v=>v.reduce((a,b)=>a+b,0n),Ts=sum(T.map((x,i)=>x*mult[i])),C=rt(sum(T.map((x,i)=>mul(x,O[i])*mult[i]))),eta=O.reduce((a,b)=>a>b?a:b),Hres=P(".000285"),L=P("1.156195");
const total=Ts+mul(Hres,rt(Hres))+3n*mul(C,rt(Hres))+3n*mul(eta,Hres),h3=ce(total*Q*Q*Q,L*L*L);assert(h3<P(".00453"),"conditional omitted HS²");
console.log("conditional ten-family residual .000285 -> h3",String(h3),"PASS");
const seq=[3,4,6,9,13,19,27,38,51,68,136];
const G=10n**12n;const H=Q*453n/100000n;let z=0n;let all=[];
for(let j=0;j<seq.length-2;j++){const [n,m,k]=seq.slice(j,j+3).map(BigInt),a=[],ts=[];let u=z;for(let i=0;i<4;i++){
if(j===0&&i===0){u=ce(k*H,n);a.push(0n);ts.push("combined:"+String(u));continue}
assert(3n*n*u<2n*(m-n)*Q,"log2");
function g(ti){let t=ti*(Q/G),[nl,nu]=powI(t,Number(n)),[ml,mu]=powI(t,Number(m)),[lnL,lnU]=logI(nl,nu),[lmL,lmU]=logI(ml,mu);return m*lnL-n*lmU;}
let lo=0n,hi=G;while(hi-lo>1n){let mid=(hi+lo)/2n;if(g(mid)>n*u)hi=mid;else lo=mid;}
const t=hi*(Q/G);assert(g(hi)>n*u,"g");
const [ml,mu]=powI(t,Number(m)),[kl,ku]=powI(t,Number(k)),[lmL,lmU]=logI(ml,mu),[lkL,lkU]=logI(kl,ku);

let ai=ce(k*lmU,m)-lkL;ai=ce(ai,10n**18n)*10n**18n;a.push(ai);ts.push(String(hi));u=ce(k*u,m)+ai;}
z=a[3];all.push(ts);console.log(seq.slice(j,j+3),String(z));}
assert(z<232n*Q/10000n,"dyadic threshold");console.log("first cross cancellation h3=.00453 PASS",JSON.stringify(all));