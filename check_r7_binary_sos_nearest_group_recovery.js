// Exact numerical ingredients for nearest-group restoration at beta=28/25
const gcd=(a,b)=>{if(a<0n)a=-a;while(b){let r=a%b;a=b;b=r}return a||1n};const F=(a,b=1)=>{a=BigInt(a);b=BigInt(b);let d=gcd(a,b);return [a/d,b/d]},plus=(a,b)=>F(a[0]*b[1]+b[0]*a[1],a[1]*b[1]),sub=(a,b)=>F(a[0]*b[1]-b[0]*a[1],a[1]*b[1]),mul=(a,b)=>F(a[0]*b[0],a[1]*b[1]),div=(a,b)=>F(a[0]*b[1],a[1]*b[0]),pow=(a,n)=>F(a[0]**BigInt(n),a[1]**BigInt(n)),gt=(a,b)=>a[0]*b[1]>b[0]*a[1];
const fac=n=>{let t=1n;for(let k=1;k<=n;k++)t*=BigInt(k);return t};const beta=F(28,25),x=mul(F(3),beta),x2=div(pow(x,2),F(4));
function I(n){let term=div(pow(div(x,F(2)),n),F(fac(n))),sum=term;for(let k=1;k<=12;k++){term=div(mul(term,x2),F(k*(n+k)));sum=plus(sum,term)}term=div(mul(term,x2),F(13*(n+13)));return {lo:sum,hi:plus(sum,div(term,sub(F(1),div(x2,F(14*(n+14))))))}}
const r=div(I(2).hi,I(1).lo);if(!gt(F(605,1000),r))throw Error('vMF ratio');
const c=mul(div(pow(beta,2),plus(F(8),mul(F(8,3),pow(beta,2)))),mul(F(2),sub(F(1),pow(F(605,1000),2))));
if(!gt(c,F(14,100)))throw Error('group log normalization');
console.log('PASS nearest-group actual Haar restoration constant >.14');