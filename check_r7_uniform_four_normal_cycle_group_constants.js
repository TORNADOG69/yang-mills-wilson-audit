// Exact numerical ingredients for nearest-group restoration at beta=28/25
const gcd=(a,b)=>{if(a<0n)a=-a;while(b){let r=a%b;a=b;b=r}return a||1n};const F=(a,b=1)=>{a=BigInt(a);b=BigInt(b);let d=gcd(a,b);return [a/d,b/d]},plus=(a,b)=>F(a[0]*b[1]+b[0]*a[1],a[1]*b[1]),sub=(a,b)=>F(a[0]*b[1]-b[0]*a[1],a[1]*b[1]),mul=(a,b)=>F(a[0]*b[0],a[1]*b[1]),div=(a,b)=>F(a[0]*b[1],a[1]*b[0]),pow=(a,n)=>F(a[0]**BigInt(n),a[1]**BigInt(n)),gt=(a,b)=>a[0]*b[1]>b[0]*a[1];
const fac=n=>{let t=1n;for(let k=1;k<=n;k++)t*=BigInt(k);return t};const beta=F(28,25);
function I(n,x){const x2=div(pow(x,2),F(4));let term=div(pow(div(x,F(2)),n),F(fac(n))),sum=term;for(let k=1;k<=14;k++){term=div(mul(term,x2),F(k*(n+k)));sum=plus(sum,term)}term=div(mul(term,x2),F(15*(n+15)));return {lo:sum,hi:plus(sum,div(term,sub(F(1),div(x2,F(16*(n+16))))))}}
const r=F(267,1000),rl=F(266,1000),tau=F(14,75);if(!gt(r,div(I(2,beta).hi,I(1,beta).lo))||!gt(div(I(2,beta).lo,I(1,beta).hi),rl))throw Error('r interval');
function delta(n){let q=pow(tau,n),one=sub(F(1),q);let ss=plus(plus(div(mul(q,plus(F(1),q)),pow(one,3)),div(mul(F(4),q),pow(one,2))),div(F(4),one));return mul(pow(r,n),ss)}
const d3=F(78,1000),d4=F(21,1000);if(!gt(d3,delta(3))||!gt(d4,delta(4)))throw Error('cycle tail');
const m2=F(288,1000),aw=F(537,1000),mean=F(32,100),abs=F(565,1000);
if(!gt(m2,sub(F(1),div(mul(F(3),rl),beta)))||!gt(pow(aw,2),m2))throw Error('base moments');
if(!gt(mul(mean,sub(F(1),d4)),plus(r,mul(d3,aw))))throw Error('edge mean');
if(!gt(mul(pow(abs,2),sub(F(1),d4)),mul(m2,plus(F(1),d3))))throw Error('edge abs');
const denom=plus(F(9,4),plus(mul(mul(F(3,2),beta),mean),mul(mul(F(2),beta),plus(F(1,2),mul(F(1,4),abs)))));
if(!gt(mul(F(119,1000),div(F(9),denom)),F(253,1000)))throw Error('group gain');
console.log('PASS uniform four-normal cycle conditional group .253 log gain');