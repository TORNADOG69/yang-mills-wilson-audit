const gcd=(a,b)=>{if(a<0n)a=-a;while(b){let r=a%b;a=b;b=r}return a||1n};const F=(a,b=1)=>{a=BigInt(a);b=BigInt(b);let d=gcd(a,b);return [a/d,b/d]},add=(a,b)=>F(a[0]*b[1]+b[0]*a[1],a[1]*b[1]),sub=(a,b)=>F(a[0]*b[1]-b[0]*a[1],a[1]*b[1]),mul=(a,b)=>F(a[0]*b[0],a[1]*b[1]),div=(a,b)=>F(a[0]*b[1],a[1]*b[0]),pow=(a,n)=>F(a[0]**BigInt(n),a[1]**BigInt(n)),gt=(a,b)=>a[0]*b[1]>b[0]*a[1];
const fac=n=>{let z=1n;for(let i=2;i<=n;i++)z*=BigInt(i);return z};
function I(n){let t=F(14n**BigInt(n),25n**BigInt(n)*fac(n)),S=t;for(let k=1;k<=6;k++){t=mul(t,F(196,625*k*(n+k)));S=add(S,t)}t=mul(t,F(196,625*7*(n+7)));return {lo:S,hi:add(S,div(t,sub(F(1),F(196,625*8*(n+8)))))}} // beta=28/25
const rhi=div(I(2).hi,I(1).lo),rlo=div(I(2).lo,I(1).hi),zHi=mul(F(25,14),I(1).hi),zLo=mul(F(25,14),I(1).lo);
if(!gt(F(906,1000),mul(rhi,pow(zHi,8))))throw Error('smooth penalty');if(!gt(mul(rlo,pow(zLo,9)),F(1054,1000)))throw Error('old penalty');
console.log('PASS beta=1.12 r2*z0^8<.906, r2*z0^9>1.054');