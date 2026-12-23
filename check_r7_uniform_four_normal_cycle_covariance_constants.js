// Exact numerical ingredients for nearest-group restoration at beta=28/25
const gcd=(a,b)=>{if(a<0n)a=-a;while(b){let r=a%b;a=b;b=r}return a||1n};const F=(a,b=1)=>{a=BigInt(a);b=BigInt(b);let d=gcd(a,b);return [a/d,b/d]},plus=(a,b)=>F(a[0]*b[1]+b[0]*a[1],a[1]*b[1]),sub=(a,b)=>F(a[0]*b[1]-b[0]*a[1],a[1]*b[1]),mul=(a,b)=>F(a[0]*b[0],a[1]*b[1]),div=(a,b)=>F(a[0]*b[1],a[1]*b[0]),pow=(a,n)=>F(a[0]**BigInt(n),a[1]**BigInt(n)),gt=(a,b)=>a[0]*b[1]>b[0]*a[1];
const fac=n=>{let t=1n;for(let k=1;k<=n;k++)t*=BigInt(k);return t};const beta=F(28,25);
function I(n,x){const x2=div(pow(x,2),F(4));let term=div(pow(div(x,F(2)),n),F(fac(n))),sum=term;for(let k=1;k<=14;k++){term=div(mul(term,x2),F(k*(n+k)));sum=plus(sum,term)}term=div(mul(term,x2),F(15*(n+15)));return {lo:sum,hi:plus(sum,div(term,sub(F(1),div(x2,F(16*(n+16))))))}}
const r=F(267,1000),rl=F(266,1000),tau=F(14,75);if(!gt(r,div(I(2,beta).hi,I(1,beta).lo))||!gt(div(I(2,beta).lo,I(1,beta).hi),rl))throw Error('r interval');
function delta(n){let q=pow(tau,n),one=sub(F(1),q);let ss=plus(plus(div(mul(q,plus(F(1),q)),pow(one,3)),div(mul(F(4),q),pow(one,2))),div(F(4),one));return mul(pow(r,n),ss)}
const d3=F(78,1000),d4=F(21,1000);if(!gt(d3,delta(3))||!gt(d4,delta(4)))throw Error('cycle tail');
function sq(n,m){let q=pow(tau,2*m),one=sub(F(1),q),series=plus(plus(div(F(n*n),one),div(mul(F(2*n),q),pow(one,2))),div(mul(q,plus(F(1),q)),pow(one,3)));return mul(pow(mul(r,pow(tau,n-2)),2*m),series)}
// Bound individual norm products by upward decimal enclosures.
const p1=F(589,100000),p2=F(21,100000),p3=F(107,100000);
if(!gt(pow(p1,2),mul(sq(3,1),sq(2,3)))||!gt(pow(p2,2),mul(sq(2,1),sq(3,3)))||!gt(pow(p3,2),mul(sq(2,2),sq(3,2))))throw Error('L2 cross');
if(!gt(F(61,10000),plus(p1,p2))&&!((F(61,10000)[0]*plus(p1,p2)[1])===(plus(p1,p2)[0]*F(61,10000)[1])))throw Error('adj tail');
if(!gt(F(22,10000),mul(F(2),p3)))throw Error('opp tail');
const num=plus(sub(mul(F(2),r),mul(F(2),pow(r,2))),mul(F(2),pow(r,3)));
if(!gt(F(4295,10000),num)||!gt(F(2),mul(F(9),pow(r,2))))throw Error('poly');
const lm=sub(F(1),div(plus(F(4295,10000),F(144,10000)),F(979,1000)));
if(!gt(mul(F(476,1000),lm),F(260,1000)))throw Error('gain');
console.log('PASS uniform four-normal covariance .260 group gain');