// Exact numerical ingredients for nearest-group restoration at beta=28/25
const gcd=(a,b)=>{if(a<0n)a=-a;while(b){let r=a%b;a=b;b=r}return a||1n};const F=(a,b=1)=>{a=BigInt(a);b=BigInt(b);let d=gcd(a,b);return [a/d,b/d]},plus=(a,b)=>F(a[0]*b[1]+b[0]*a[1],a[1]*b[1]),sub=(a,b)=>F(a[0]*b[1]-b[0]*a[1],a[1]*b[1]),mul=(a,b)=>F(a[0]*b[0],a[1]*b[1]),div=(a,b)=>F(a[0]*b[1],a[1]*b[0]),pow=(a,n)=>F(a[0]**BigInt(n),a[1]**BigInt(n)),gt=(a,b)=>a[0]*b[1]>b[0]*a[1];
function I(n,x){let x2=div(pow(x,2),F(4)),q=div(pow(div(x,F(2)),n),F(fac(n))),sum=q;for(let k=1;k<=50;k++){q=div(mul(q,x2),F(k*(n+k)));sum=plus(sum,q)}q=div(mul(q,x2),F(51*(n+51)));return {lo:sum,hi:plus(sum,div(q,sub(F(1),div(x2,F(52*(n+52))))))}}
function fac(n){let t=1n;for(let k=1;k<=n;k++)t*=BigInt(k);return t}
const x=F(15),rlo=div(I(2,x).lo,I(1,x).hi),rhi=div(I(2,x).hi,I(1,x).lo),ru=F(902,1000);
if(!gt(rlo,F(9,10))||!gt(ru,rhi))throw Error('r15');
const rpLo=sub(sub(F(1),div(mul(F(3),rhi),x)),pow(rhi,2));if(!gt(rpLo,F(635,100000)))throw Error('rprime');
const kap=div(pow(ru,2),plus(pow(ru,2),F(635,100000))),q=F(6,82),ratio=div(pow(kap,3),plus(F(1),plus(mul(F(3),pow(q,2)),mul(F(2),pow(q,3)))));
if(!gt(F(961,1000),ratio))throw Error('wedge norm');
const beta=F(5,2),r=F(508,1000),tau=F(372,1000),L=4;if(!gt(r,div(I(2,beta).hi,I(1,beta).lo))||!gt(tau,div(I(3,beta).hi,I(2,beta).lo)))throw Error('β2.5');
const z=pow(tau,L),a=sub(F(1),z),delta=mul(pow(r,L),plus(plus(div(F(4),a),div(mul(F(4),z),pow(a,2))),div(mul(z,plus(F(1),z)),pow(a,3))));
const varf=F(3,32),varg=sub(plus(sub(F(5,192),mul(F(3),F(5,384))),mul(F(3),F(5,512))),F(9,1024));
if(!gt(F(23,3072),sub(varg,F(1,10**9)))||!gt(varg,sub(F(23,3072),F(1,10**9))))throw Error('ANOVA variance');
const denF=mul(pow(sub(F(1),delta),3),varf),denG=mul(pow(sub(F(1),delta),3),varg);
if(!gt(mul(pow(F(2,1000),2),denF),pow(r,6*L)))throw Error('odd ribbon bound');
if(!gt(mul(pow(F(1,10000000),2),denG),mul(pow(F(41,32),2),pow(mul(r,tau),6*L))))throw Error('even ribbon bound');
// Nonzero ANOVA source at orthonormal projected axes.
const ex=sub(plus(sub(F(1),F(3,4)),F(3,8)),F(3,32));if(!gt(ex,F(0)))throw Error('nonzero');
console.log('PASS private-star determinant norm .961, odd ribbon normalized <.002, even triple-adjoint <1e-7 β2.5 L4');