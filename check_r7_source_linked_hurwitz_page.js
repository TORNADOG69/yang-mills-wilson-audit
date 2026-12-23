// Exact numerical ingredients for nearest-group restoration at beta=28/25
const gcd=(a,b)=>{if(a<0n)a=-a;while(b){let r=a%b;a=b;b=r}return a||1n};const F=(a,b=1)=>{a=BigInt(a);b=BigInt(b);let d=gcd(a,b);return [a/d,b/d]},plus=(a,b)=>F(a[0]*b[1]+b[0]*a[1],a[1]*b[1]),sub=(a,b)=>F(a[0]*b[1]-b[0]*a[1],a[1]*b[1]),mul=(a,b)=>F(a[0]*b[0],a[1]*b[1]),div=(a,b)=>F(a[0]*b[1],a[1]*b[0]),pow=(a,n)=>F(a[0]**BigInt(n),a[1]**BigInt(n)),gt=(a,b)=>a[0]*b[1]>b[0]*a[1];
const beta=F(5,2),fac=n=>{let t=1n;for(let k=1;k<=n;k++)t*=BigInt(k);return t};
function I(n){let x2=div(pow(beta,2),F(4)),q=div(pow(div(beta,F(2)),n),F(fac(n))),sum=q;for(let k=1;k<=16;k++){q=div(mul(q,x2),F(k*(n+k)));sum=plus(sum,q)}q=div(mul(q,x2),F(17*(n+17)));return {lo:sum,hi:plus(sum,div(q,sub(F(1),div(x2,F(18*(n+18))))))}}
const r=F(508,1000),q=F(372,1000);if(!gt(r,div(I(2).hi,I(1).lo))||!gt(q,div(I(3).hi,I(2).lo)))throw Error('Bessel ratio');
let x=pow(q,12),one=sub(F(1),x),D=mul(pow(r,12),plus(plus(div(F(4),one),div(mul(F(4),x),pow(one,2))),div(mul(x,plus(F(1),x)),pow(one,3))));let du=F(12,10000);if(!gt(du,D)||!gt(mul(pow(F(25,10000),2),pow(sub(F(1),du),3)),mul(mul(F(4),pow(du,2)),plus(F(1),du))))throw Error('normalized covariance');
const neg=a=>F(-a[0],a[1]),eq=(a,b)=>a[0]===b[0]&&a[1]===b[1],qm=(p,q)=>{let [a,b,c,d]=p,[e,f,g,h]=q;return [sub(sub(sub(mul(a,e),mul(b,f)),mul(c,g)),mul(d,h)),plus(plus(mul(a,f),mul(b,e)),sub(mul(c,h),mul(d,g))),plus(plus(mul(a,g),mul(c,e)),sub(mul(d,f),mul(b,h))),plus(plus(mul(a,h),mul(d,e)),sub(mul(b,g),mul(c,f)))]},qi=q=>[q[0],...q.slice(1).map(neg)],comm=(a,b)=>qm(qm(qm(a,b),qi(a)),qi(b)),qe=(a,b)=>a.every((x,j)=>eq(x,b[j]));
const U=(x,y,z)=>{let s=x*x+y*y+z*z;return [F(1-s,1+s),F(2*x,1+s),F(2*y,1+s),F(2*z,1+s)]};
const f=(a,b)=>mul(sub(a[0],b[0]),sub(F(1),comm(a,b)[0]));
let nonzero=false;for(let i=0;i<100;i++){let A=U(i%5-2,(i*3)%7-3,(i*7)%11-5),B=U((i*5+1)%7-3,(i*11+3)%5-2,(i*17)%13-6),C=B,D=qm(qm(qi(B),A),B);if(!qe(qm(A,B),qm(C,D))||!eq(A[0],D[0])||!eq(B[0],C[0])||!eq(comm(A,B)[0],comm(C,D)[0])||!eq(f(A,B),neg(f(C,D))))throw Error('Hurwitz');if(f(A,B)[0]!==0n)nonzero=true;
let L=U(i%3,1,0),M=U(1,i%4,2),R=U(2,0,i%5),Mp=qm(qm(L,qi(M)),R),Pl=qm(M,qi(L)),Pr=qm(R,qi(M)),Plp=qm(Mp,qi(L)),Prp=qm(R,qi(Mp));if(!qe(Prp,Pl)||!qe(Plp,qm(qm(qi(Pl),Pr),Pl)))throw Error('rung switch');
}
if(!nonzero)throw Error('source trivial');
console.log('PASS exact Hurwitz product/source switch, nonabelian source nonzero, β2.5 N12 normalized bound <.0025');