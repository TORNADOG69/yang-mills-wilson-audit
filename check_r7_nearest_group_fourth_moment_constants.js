// Exact numerical ingredients for nearest-group restoration at beta=28/25
const gcd=(a,b)=>{if(a<0n)a=-a;while(b){let r=a%b;a=b;b=r}return a||1n};const F=(a,b=1)=>{a=BigInt(a);b=BigInt(b);let d=gcd(a,b);return [a/d,b/d]},plus=(a,b)=>F(a[0]*b[1]+b[0]*a[1],a[1]*b[1]),sub=(a,b)=>F(a[0]*b[1]-b[0]*a[1],a[1]*b[1]),mul=(a,b)=>F(a[0]*b[0],a[1]*b[1]),div=(a,b)=>F(a[0]*b[1],a[1]*b[0]),pow=(a,n)=>F(a[0]**BigInt(n),a[1]**BigInt(n)),gt=(a,b)=>a[0]*b[1]>b[0]*a[1];
const fac=n=>{let t=1n;for(let k=1;k<=n;k++)t*=BigInt(k);return t};const beta=F(28,25);
function I(n,x){const x2=div(pow(x,2),F(4));let term=div(pow(div(x,F(2)),n),F(fac(n))),sum=term;for(let k=1;k<=14;k++){term=div(mul(term,x2),F(k*(n+k)));sum=plus(sum,term)}term=div(mul(term,x2),F(15*(n+15)));return {lo:sum,hi:plus(sum,div(term,sub(F(1),div(x2,F(16*(n+16))))))}}
const A=div(pow(beta,2),F(8)),B=div(pow(beta,4),F(384)),D=sub(A,mul(F(10),B));if(!gt(D,F(0)))throw Error('quadratic');
if(!gt(F(24),pow(mul(F(2),beta),2))||!gt(F(1,2),plus(F(1,4),pow(F(471,1000),2))))throw Error('moment envelope');
const loss=plus(mul(F(5),B),div(pow(mul(F(1884,1000),B),2),mul(F(4),D)));
for(let [k,ru,c] of [[2,F(471,1000),F(223,1000)],[1,F(267,1000),F(270,1000)],[0,F(0),F(292,1000)]]){if(k){let t=mul(F(k),beta);if(!gt(ru,div(I(2,t).hi,I(1,t).lo)))throw Error('r');}if(!gt(sub(mul(A,mul(F(2),sub(F(1),pow(ru,2)))),loss),c))throw Error('lower '+k)}
if(!gt(sub(mul(F(4),A),mul(F(16),B)),F(56,100)))throw Error('large mean');
console.log('PASS sharper nearest-group log restoration .223/.270/.292');