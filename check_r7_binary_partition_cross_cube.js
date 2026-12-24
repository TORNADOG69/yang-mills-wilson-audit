// Eight-group integrated candidate; exact outward arithmetic, no whole tail claim.
// D16 split self/mixed and new K-S10/common-mask cross require independent review.
const Q=10n**30n,ce=(a,b)=>(a+b-1n)/b,mul=(a,b)=>ce(a*b,Q),min=(...x)=>x.reduce((a,b)=>a<b?a:b),sum=x=>x.reduce((a,b)=>a+b,0n);
function P(x){let[a,b=""]=String(x).split(".");return BigInt(a||"0")*Q+BigInt((b+"0".repeat(30)).slice(0,30))}
function rt(x){let l=0n,h=Q;while(h*h<x*Q)h*=2n;while(h-l>1n){const m=(h+l)/2n;if(m*m>=x*Q)h=m;else l=m}return h}
const geo=(a,b)=>rt(mul(a,b)),A=(x,m)=>{if(!x)throw Error(m)},mult=[1n,3n,3n,1n];
const G=[
["K",[".010478",".001029",".000008509","0"],[".048607",".033",".004","0"]],
["S10",[".002270045",".000388098",".000016576","0"],[".028439",".008643",".000994","0"]],
["N10",[".000234933",".000061468",".000008932","0"],[".015327525",".007840154",".002988646","0"]],
["B4",[".000135031",".000021875",".000002387",".000000214"],[".006249066",".003802836",".001440499",".000462165"]],
["L12",[".000178499165",".000122387033",".000064625923",".000011447226"],[".013129326",".010561361",".007137983",".002764657"]],
["L14",[".000066750037",".000058552962",".000047910798",".000026631508"],[".007093597",".006469202",".005689495",".003658812"]],
["L16",[".000033266717",".000034451716",".000034866076",".000033302262"],[".005006190",".005139840",".005172347",".004181046"]],
["T12",[".000107202335",".000035305769",".000001814","0"],[".015481",".007727",".001758","0"]],
["48",[".000313482",".000116359",".000028301",".000000707"],[".013981",".008210",".002690",".000374"]],
["66",[".000572827",".000043147",".000000725","0"],[".012451176",".003098509",".000405329","0"]]
].map(([n,e,o])=>({n,e:e.map(P),o:o.map((x,i)=>min(P(x),rt(P(e[i]))))}));
const tK=[".000321322",".000028100",".000000034036","0"].map(P);
const Ctab={
"L12|L14":[".000093341504",".000073210535",".000048523511",".000015371232"],
"L12|L16":[".000046752905",".000040821136",".000030913367",".000013413058"],
"L14|L16":[".000040529245",".000038862733",".000035504450",".000026219031"],
"K|T12":[".001053597",".000146276",".000003929","0"],
"S10|T12":[".000351767",".000066134",".000001349","0"],
"K|S10":[".004464",".000508702","1","0"]
};
function kCross(b,s){if(s>1)return Q;let l=s?ce(P(".000652"),3n):P(".00236"),h=P(s?".000036":".0013138"),R=P(s?".000226115":".001732976"),a,z;
switch(b.n){
case "L12":a=P(s?".000078261":".000194380");z=P(s?".000088414":".000469715");break;
case "L14":a=s?geo(l,b.e[s]):P(".000072504");z=P(s?".000040517":".000187423");break;
case "L16":a=s?geo(l,b.e[s]):P(".000027857");z=geo(h,b.e[s]);break;
case "48":a=s?geo(l,b.e[s]):P(".000627");z=geo(h,b.e[s]);break;
case "66":a=s?P(".000054009"):P(".000235388");z=P(s?".000025342":".000629936");break;
default:return Q}return a+z+geo(R,b.e[s])}
function calc(n){let T=[],E=[],O=[];for(let s=0;s<4;s++){
const cross=(i,j)=>{if(i===j)return G[i].e[s];let a=G[i],b=G[j],tab=Ctab[[a.n,b.n].sort().join("|")];return min(geo(a.e[s],b.e[s]),tab?P(tab[s]):Q,a.n==="K"?kCross(b,s):b.n==="K"?kCross(a,s):Q)};
const pair=(i,j)=>min(mul(G[i].o[s],cross(i,j)),mul(G[j].o[s],G[i].e[s]));
let t=0n,e=0n,o=0n;for(let i=0;i<n;i++){let a=G[i];t+=i===0?min(mul(a.e[s],a.o[s]),tK[s]):mul(a.e[s],a.o[s]);e+=a.e[s];o+=a.o[s];
for(let j=i+1;j<n;j++){t+=3n*(pair(i,j)+pair(j,i));e+=2n*cross(i,j);for(let k=j+1;k<n;k++)t+=6n*min(geo(pair(j,i),pair(k,i)),geo(pair(i,j),pair(k,j)),geo(pair(i,k),pair(j,k)),mul(a.o[s],geo(G[j].e[s],G[k].e[s])),mul(G[j].o[s],geo(a.e[s],G[k].e[s])),mul(G[k].o[s],geo(a.e[s],G[j].e[s])),rt(mul(mul(cross(i,j),cross(i,k)),cross(j,k))));}}
T.push(t);E.push(e);O.push(o)}
return {T,E,O,Ts:sum(T.map((x,i)=>x*mult[i])),Es:sum(E.map((x,i)=>x*mult[i]))}}
const L=P("1.156195"),L2=L*L,L3=L*L*L;
function test(x,H){let c=rt(sum(x.T.map((v,i)=>mul(v,x.O[i])*mult[i]))),eta=x.O.reduce((a,b)=>a>b?a:b);
let Tr=x.Ts+mul(H,rt(H))+3n*mul(c,rt(H))+3n*mul(eta,H),Et=mul(rt(x.Es)+rt(H),rt(x.Es)+rt(H)),h3=ce(Tr*Q*Q*Q,L3),h2=ce(Et*Q*Q,L2);
// Exact upper z = (4/3)h3 - h3²/(h2+h3²). h3 monotone on numeric regime; lower subtraction from exact outward upper h3 cap at fixed h2 upper.
let hs=mul(h3,h3);A(2n*h3<4n*h2/3n,"monotonic");let ok=4n*h3*(h2+hs)<3n*P(".00530")*(h2+hs)+3n*h3*h3;
return {h3,h2,ok,Tr,Et}}

function optExact(n){let T=[],E=[],O=[];for(let s=0;s<4;s++){
const cross=(i,j)=>{if(i===j)return G[i].e[s];let a=G[i],b=G[j],tab=Ctab[[a.n,b.n].sort().join("|")];return min(geo(a.e[s],b.e[s]),tab?P(tab[s]):Q,a.n==="K"?kCross(b,s):b.n==="K"?kCross(a,s):Q)};
let cg=Array.from({length:n},(_,i)=>Array.from({length:n},(_,j)=>cross(i,j))),B=cg.map((r,i)=>r.map((c,j)=>i===j?G[i].o[s]:min(geo(G[i].o[s],G[j].o[s]),rt(c))));
const ids=Array.from({length:1<<n},(_,m)=>Array.from({length:n},(_,i)=>i).filter(i=>m>>i&1));
const em=Array(1<<n).fill(0n),om=Array(1<<n).fill(0n),tm=Array(1<<n).fill(0n),proposal=Array(1<<n).fill(0),split=Array(1<<n).fill(0);
let Ccache={};function cm(a,b){let key=a<b?a+":"+b:b+":"+a;if(Ccache[key]!==undefined)return Ccache[key];return Ccache[key]=sum(ids[a].flatMap(i=>ids[b].map(j=>cg[i][j])))}
function rowcap(mask){let ix=ids[mask],v=ix.map(i=>Math.max(1e-40,Math.sqrt(Number(G[i].o[s])/Number(Q))));let m=ix.map(i=>ix.map(j=>Number(B[i][j])/Number(Q)));let best=min(sum(ix.map(i=>G[i].o[s])),rt(em[mask]));
for(let k=0;k<20;k++){let w=m.map(r=>r.reduce((sum,x,i)=>sum+x*v[i],0));let ma=Math.max(...w);if(!ma)break;v=w.map(x=>Math.max(1e-20,x/ma))}
let vi=v.map(x=>BigInt(Math.max(1,Math.ceil(x*1e12))));let row=ix.map((i,a)=>ce(sum(ix.map((j,b)=>B[i][j]*vi[b])),vi[a])),bound=row.reduce((a,b)=>a>b?a:b);return min(best,bound)}
function fp(x){return Number(x)/Number(Q)}
for(let mask=1;mask<1<<n;mask++){let ix=ids[mask];em[mask]=cm(mask,mask);om[mask]=rowcap(mask);
if(ix.length===1){let i=ix[0];tm[mask]=i===0?min(mul(G[i].o[s],G[i].e[s]),tK[s]):mul(G[i].o[s],G[i].e[s]);proposal[mask]=fp(tm[mask]);continue}
let best=Infinity,ba=0;
for(let a=(mask-1)&mask;a;a=(a-1)&mask){let b=mask^a;if(a>=b)continue;let cx=fp(cm(a,b)),p=(x,y)=>Math.min(fp(om[x])*cx,fp(om[y])*fp(em[x]),Math.sqrt(fp(om[x])*proposal[x]*fp(em[y])));let v=proposal[a]+proposal[b]+3*(p(a,b)+p(b,a));if(v<best){best=v;ba=a}}
A(ba!==0,"split");split[mask]=ba;let a=ba,b=mask^a,cx=cm(a,b),p=(x,y)=>min(mul(om[x],cx),mul(om[y],em[x]),rt(mul(mul(om[x],tm[x]),em[y])));tm[mask]=tm[a]+tm[b]+3n*(p(a,b)+p(b,a));proposal[mask]=fp(tm[mask]);
}
let m=(1<<n)-1;T.push(tm[m]);E.push(em[m]);O.push(om[m]); 
}
return {T,E,O,Ts:sum(T.map((v,i)=>v*mult[i])),Es:sum(E.map((v,i)=>v*mult[i]))}}
for(let n=6;n<=10;n++){let x=optExact(n),t=test(x,0n),l=0n,h=P(".01");if(t.ok){while(h-l>Q/1000000000n){let v=(l+h)/2n;if(test(x,v).ok)l=v;else h=v}}
console.log("BLOCK",n,Number(x.Ts)/Number(Q),Number(x.Es)/Number(Q),x.O.map(o=>Number(o)/Number(Q)),Number(t.h3)/Number(Q),Number(t.h2)/Number(Q),t.ok,"residual",Number(l)/Number(Q))}
