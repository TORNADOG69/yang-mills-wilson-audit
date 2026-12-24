// Independent exact rational audit of common-denominator high-spin trace.
let gcd=(a,b)=>b?gcd(b,a%b):a<0n?-a:a,Q=(a,b=1n)=>{a=BigInt(a);b=BigInt(b);let g=gcd(a,b);return[a/g,b/g]},A=(x,y)=>Q(x[0]*y[1]+y[0]*x[1],x[1]*y[1]),N=x=>[-x[0],x[1]],B=(x,y)=>A(x,N(y)),M=(x,y)=>Q(x[0]*y[0],x[1]*y[1]),D=(x,y)=>Q(x[0]*y[1],x[1]*y[0]),P=(x,n)=>Q(x[0]**BigInt(n),x[1]**BigInt(n)),abs=x=>[x[0]<0n?-x[0]:x[0],x[1]],L=(x,y)=>x[0]*y[1]<y[0]*x[1],max=(x,y)=>L(x,y)?y:x,num=x=>Number(x[0]*10n**30n/x[1])/1e30;
let F=[1n];for(let i=1;i<=100;i++)F.push(F[i-1]*BigInt(i));function I(n,t){let a=Q(t,2),u=D(P(a,n),Q(F[n])),lo=Q(0);for(let k=0;k<31;k++){lo=A(lo,u);u=D(M(u,P(a,2)),Q((k+1)*(n+k+1)))}return[lo,A(lo,M(u,Q(200,199)))]}
function r(n,t){let [a,b]=I(n+1,t),[c,d]=I(1,t);return[D(a,d),D(b,c)]}
function An(n){let lo=Q(0),hi=Q(0);for(let j=0;j<3;j++)for(let m=Math.abs(n-2*j);m<=n+2*j;m+=2){let [a,b]=r(m,1);lo=A(lo,M(Q(m+1),a));hi=A(hi,M(Q(m+1),b))}return[lo,hi]}
let V=Q(123,100),u=B(An(0)[1],V);for(let n=1;n<=12;n++){let[lo,hi]=An(n),[a,b]=r(n,1),c=r(n,3)[1];let diff=max(abs(B(lo,M(V,M(Q(n+1),b)))),abs(B(hi,M(V,M(Q(n+1),a)))));u=A(u,M(Q(n+1),M(P(c,4),diff)))}
let n=13,tail=M(Q((n+1)*11*(n+5)),P(D(P(Q(3,2),n),Q(F[n+1])),4));u=A(u,M(tail,Q(100,99)));if(!L(u,Q(0)))throw Error("common denominator");
function varBound(m){let s=A(Q(1),M(Q(3),P(Q(275,1000),m)));for(let j=2;j<10;j++)s=A(s,M(Q(2*j+1),P(r(2*j,4)[1],m)));let n=20,tail=M(Q(n+1),P(D(P(Q(2),n),Q(F[n+1])),m));return A(s,M(tail,Q(50,49)))}
let W=Q(1018,1000),H=Q(1241,1000);if(!L(varBound(4),W)||!L(varBound(2),H))throw Error("var");
let r2=r(2,1)[1],r3=r(3,1)[1],q=Q(1,8),g=(r,l)=>D(P(r,l),B(Q(1),P(q,l))),w0=A(M(Q(192),Q(232,100)),M(Q(48),W)),g0=M(w0,g(r3,4)),a4=A(M(A(M(Q(192),V),M(Q(48),W)),P(r2,4)),g0),a6=M(M(Q(2560),H),g(r2,6)),a8=M(M(Q(39840),H),g(r2,8)),at=r=>M(M(Q(384,100),H),D(g(M(Q(5),r),10),B(Q(1),P(M(Q(5),r),2))));
let T=A(A(a4,a6),A(a8,at(r2))),odd=A(A(g0,M(M(Q(2560),H),g(r3,6))),A(M(M(Q(39840),H),g(r3,8)),at(r3)));
if(!L(T,Q(687281,10n**9n))||!L(P(T,2),Q(473,10n**9n))||!L(odd,Q(273,10n**9n))||!L(P(odd,2),Q(75,10n**15n)))throw Error("trace");
console.log({slack:num(N(u)),v4:num(varBound(4)),v2:num(varBound(2)),T:num(T),E:num(P(T,2)),odd:num(odd),oddE:num(P(odd,2))});