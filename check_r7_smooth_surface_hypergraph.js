// Directed rational Bessel and hypergraph path-cost checker. No continuum inference.
function gcd(a,b){a=a<0n?-a:a;b=b<0n?-b:b;while(b){let t=a%b;a=b;b=t;}return a;}
function Q(n,d=1n){n=BigInt(n);d=BigInt(d);if(d<0n){n=-n;d=-d;}let g=gcd(n,d);return [n/g,d/g];}
const add=(a,b)=>Q(a[0]*b[1]+b[0]*a[1],a[1]*b[1]);
const sub=(a,b)=>Q(a[0]*b[1]-b[0]*a[1],a[1]*b[1]);
const mul=(a,b)=>Q(a[0]*b[0],a[1]*b[1]);
const div=(a,b)=>Q(a[0]*b[1],a[1]*b[0]);
const pow=(a,n)=>Q(a[0]**BigInt(n),a[1]**BigInt(n));
const lt=(a,b)=>a[0]*b[1]<b[0]*a[1];
const fac=n=>{let p=1n;while(n>1)p*=BigInt(n--);return p;};
const assert=(s,f)=>{if(!f)throw Error(s);console.log("PASS",s);};
const term=(m,k)=>div(pow(Q(5,4),2*k+m),Q(fac(k)*fac(k+m)));
function bounds(m){let t=Q(0);for(let k=0;k<=10;k++)t=add(t,term(m,k));let tail=div(term(m,11),sub(Q(1),Q(25,16*12*(m+12))));return [t,add(t,tail)];}
const I1=bounds(1)[0];
const r1=Q(5072,10000),r2=Q(1885,10000),r3=Q(5483,100000);
for(const [m,r] of [[2,r1],[3,r2],[4,r3]]) assert("r_"+(m-1)+" upper",lt(div(bounds(m)[1],I1),r));
function eps(p){const tail=div(mul(Q(25),pow(div(r3,Q(4)),p)),sub(Q(1),mul(Q(36,25),pow(Q(5,24),p))));return add(add(mul(Q(4),pow(r1,p)),mul(Q(9),pow(r2,p))),add(mul(Q(16),pow(r3,p)),tail));}
assert("epsilon4 < .277",lt(eps(4),Q(277,1000)));
assert("epsilon5 < .137",lt(eps(5),Q(137,1000)));
const sh=mul(Q(277,1000),Q(1005,1000)),lo=mul(Q(137,1000),Q(1006,1000)),vS=Q(1),vL=Q(113,100),vN=Q(8,10),rho=Q(992,1000);
assert("exp(.004) < 1.005 using 1/(1-x)",lt(Q(1000,996),Q(1005,1000)));
assert("exp(.005) < 1.006 using 1/(1-x)",lt(Q(1000,995),Q(1006,1000)));
const t=mul(r1,Q(1000,999));
assert("area tilt base < 1",lt(t,Q(1)));
assert("k=3 long-block outgoing control",lt(mul(Q(2),pow(t,2)),Q(1)));
assert("all higher k ratio < 1",lt(mul(Q(3,2),pow(t,3)),Q(1)));
assert("short-square arrival row",lt(add(mul(Q(3),sh),mul(lo,vL)),mul(rho,vS)));
assert("long-square arrival row",lt(mul(Q(4),sh),mul(rho,vL)));
assert("nonsquare arrival row",lt(mul(Q(5),mul(lo,vL)),mul(rho,vN)));
for (const [A,b] of [[6,Q(69,1000)],[7,Q(3462,100000)],[8,Q(1754,100000)],[9,Q(889,100000)]]) assert("epsilon"+A+" directed upper",lt(eps(A),b));
assert("dependent-word A9 fanout",lt(mul(mul(mul(Q(19),Q(137,1000)),pow(Q(508,1000),4)),Q(101,100)),Q(176,1000)));
assert("large-word fanout decreasing",lt(mul(mul(Q(21,19),Q(508,1000)),Q(1000,999)),Q(1)));
for (const [A,m,b] of [[5,2,Q(137,1000)],[6,3,Q(69,1000)],[7,6,Q(3462,100000)],[8,11,Q(1754,100000)],[9,20,Q(889,100000)]]) assert("mixed slot A"+A,lt(mul(mul(Q(m-1),b),Q(1000,1000-A)),Q(18,100)));
console.log("ALL EXACT RATIONAL CHECKS PASS");
