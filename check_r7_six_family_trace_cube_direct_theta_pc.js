// Explicit five-family trace cube, exact outward integer arithmetic.
// Conditional on independently audited K, scalar10, non-scalar10, disjoint basic4,
// simple12 sector inputs. Does not certify remaining omitted tail.
const Q=10n**30n,ce=(a,b)=>(a+b-1n)/b,mul=(a,b)=>ce(a*b,Q);
function P(x){let[a,b=""]=x.split(".");return BigInt(a||"0")*Q+BigInt((b+"0".repeat(30)).slice(0,30))}
function rt(x){let l=0n,h=Q;while(h*h<x*Q)h*=2n;while(h-l>1n){const m=(h+l)/2n;if(m*m>=x*Q)h=m;else l=m}return h}
const min=(...x)=>x.reduce((a,b)=>a<b?a:b),sum=x=>x.reduce((a,b)=>a+b,0n),A=(x,m)=>{if(!x)throw Error(m)};
const groups=[
["K",[".010478",".001029",".000008509","0"],[".048607",".033",".004","0"]],
["S10",[".002270045",".000388098",".000016576","0"],[".028439",".008643",".000994","0"]],
["N10",[".000234933",".000061468",".000008932","0"],[".015327525",".007840154",".002988646","0"]],
["B4",[".000135031",".000021875",".000002387",".000000214"],[".006249066",".003802836",".001440499",".000462165"]],
["L12",[".000209044949",".000140838173",".000073947247",".000013902176"],[".014458387",".011867526",".008599259",".003728563"]]
,["L14",[".000079275505",".000069462474",".000056673485",".000032853429"],[".008903680",".008334416",".007528180",".005731792"]]
].map(([name,e,o])=>({name,e:e.map(P),o:o.map(P)}));
const mult=[1n,3n,3n,1n];function calc(G){let E=[],O=[],T=[];for(let s=0;s<4;s++){
const pair=(i,j)=>min(mul(G[j].o[s],G[i].e[s]),mul(G[i].o[s],rt(mul(G[i].e[s],G[j].e[s]))));
let self=0n,bi=0n,tri=0n;for(let i=0;i<G.length;i++){self+=mul(G[i].e[s],G[i].o[s]);
for(let j=0;j<G.length;j++)if(i!==j)bi+=3n*pair(i,j);
for(let j=i+1;j<G.length;j++)for(let k=j+1;k<G.length;k++)tri+=6n*min(rt(mul(pair(j,i),pair(k,i))),rt(mul(pair(i,j),pair(k,j))),rt(mul(pair(i,k),pair(j,k))),mul(G[i].o[s],rt(mul(G[j].e[s],G[k].e[s]))),mul(G[j].o[s],rt(mul(G[i].e[s],G[k].e[s]))),mul(G[k].o[s],rt(mul(G[i].e[s],G[j].e[s]))))}
T.push(self+bi+tri);let a=sum(G.map(x=>rt(x.e[s])));E.push(mul(a,a));O.push(sum(G.map(x=>x.o[s])))}
return {E,O,T,Es:sum(E.map((x,i)=>x*mult[i])),Ts:sum(T.map((x,i)=>x*mult[i]))}}
const x=calc(groups),c=rt(sum(x.O.map((o,i)=>mul(o,x.T[i])*mult[i]))),eta=x.O.reduce((a,b)=>a>b?a:b),L=P("1.156195");
const H=P(".00023"),Tr=x.Ts+mul(H,rt(H))+3n*mul(c,rt(H))+3n*mul(eta,H),Et=mul(rt(x.Es)+rt(H),rt(x.Es)+rt(H));
const h3=ce(Tr*Q*Q*Q,L*L*L),h2=ce(Et*Q*Q,L*L),M=P(".0538"),T=P(".004132");
A(h3<T&&h2<M,"h estimates");A(2n*T<4n*M/3n,"monotone");
const tsq=mul(T,T);A(4n*T*(M+tsq)<3n*P(".0052")*(M+tsq)+3n*T*T,"h4 seed");
console.log("partial included groups",String(x.Ts),String(x.Es),String(c));
console.log("remaining .00023 -> h3/h2",String(h3),String(h2),"PASS");
