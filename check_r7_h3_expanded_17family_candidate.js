// Conditional typed residual aggregation on new weighted scalar 13-family core.
// Full omitted covariance and continuum gap are NOT proved.
const Q=10n**30n,ce=(a,b)=>(a+b-1n)/b,mul=(a,b)=>ce(a*b,Q),sum=x=>x.reduce((a,b)=>a+b,0n),mult=[1n,3n,3n,1n],min=(...a)=>a.reduce((x,y)=>x<y?x:y),max=(...a)=>a.reduce((x,y)=>x>y?x:y);
function rt(x){let l=0n,h=Q;while(h*h<x*Q)h*=2n;while(h-l>1n){let m=(h+l)/2n;if(m*m>=x*Q)h=m;else l=m}return h}
const geo=(a,b)=>rt(mul(a,b)),P=s=>{let[a,b=""]=String(s).split(".");return BigInt(a||"0")*Q+BigInt((b+"0".repeat(30)).slice(0,30))},fp=x=>Number(x)/Number(Q);
const T0=["4355282685639919660119811599","309119479871266158423462108","7603819283883380088577254","1332241682185618063111110"].map(BigInt),
E0=["55316585057088250563225505716","8872550029905641560866491186","964146455588018394825721952","277106317474165281101079570"].map(BigInt),
O0=["122610584622499577929161136619","60005269395770578613062851444","13716464793337835278231669718","8507628005075051456969508159"].map(BigInt);
let others=[
[".000234933",".000061468",".000008932","0"], // N10
[".000107946635",".000015629064",".000000576265",".000000005923"], // B4
[".000071261410",".000051440058",".000029666109",".000005441251"], // L12
[".000033970303",".000031227671",".000027084734",".000016189135"], // L14
[".000022651270",".000024058154",".000024998621",".000024858080"], // L16
[".000023466952",".000006106269",".000000292066","0"], // θ12 author exact
[".000155316536",".000056528904",".000010200212",".000000268387"], // F48 weighted
[".000226872797",".000012752265",".000000593210","0"], // F66 weighted
[".000016532904","0","0",".000025682679"], // L18 neutral/triple
[".000108649369",".000018723153",".000000577065",".000000001196"], // 48S
[".000009848693",".000000745706",".000000044812",".000000003489"] // 48I
].map(r=>r.map(P));
const erest=Array.from({length:4},(_,s)=>{let t=sum(others.map(v=>rt(v[s])));return mul(t,t)});
let EI=[".000023289757",".000006454660",".000000580443",".000000014124"].map(P),ED=[".000000114170323",".000000043924229",".000000000994646","0"].map(P),
NP=EI.map((v,i)=>mul(rt(v)+rt(ED[i]),rt(v)+rt(ED[i]))),
OP=NP.map((e,s)=>min(rt(e),P([".001409674",".000564838",".000216034",".000036982"][s])+rt(ED[s]))); // later independently checked nonproduct momentum may reduce
const G=[
{name:"D14-6+4+4",e:[".000152080308",".000015619827",".000000609266",".000000013454"].map(P),o:[".002245101",".000896515",".000288885",".000053773"].map(P)},
{name:"theta-extra",e:[".000001293617",".000000261732",".000000004909","0"].map(P),o:[".001138",".000512",".000071","0"].map(P)},
{name:"nonproduct12",e:NP,o:OP,direct:[".000752902369",".000102162035",".000002496104",".000000000050"].map(P)}, // K+S10 exact author caps (incl long spin)
{name:"triple-cactus12",e:[".000011537781",".000000250674",".000000021064",".000000001133"].map(P),o:["1","1","1","1"].map(P)}
];
G.forEach(g=>g.o=g.o.map((x,s)=>min(x,rt(g.e[s]))));
function step(A,g,prev,s){let [T,E,O]=A,e=g.e[s],o=g.o[s],t=mul(e,o),x=geo(E,e);
if(g.direct){let base=g.direct[s]+geo(erest[s],e),addition=sum(prev.map(h=>geo(h.e[s],e)));x=min(x,base+addition);}
let p=min(mul(O,x),mul(o,E),rt(mul(mul(O,T),e))),q=min(mul(o,x),mul(O,e),rt(mul(mul(o,t),E)));
for(let i=0;i<5;i++){p=min(p,geo(T,q));q=min(q,geo(t,p));}
return [T+t+3n*(p+q),E+e+2n*x,min(O+o,rt(E+e+2n*x))]}
function perm(a){if(!a.length)return [[]];return a.flatMap((v,i)=>perm(a.filter((_,j)=>j!==i)).map(p=>[v,...p]))}let orders=perm([0,1,2,3]),
out=Array.from({length:4},(_,s)=>{let z=[];for(let order of orders){let A=[T0[s],E0[s],O0[s]],prev=[];for(let i of order){A=step(A,G[i],prev,s);prev.push(G[i])}z.push(A)}return [min(...z.map(a=>a[0])),min(...z.map(a=>a[1])),min(...z.map(a=>a[2]))]})
const T=out.map(a=>a[0]),E=out.map(a=>a[1]),O=out.map(a=>a[2]),L=P(".1")*0n+1156195n*10n**24n,L3=L**3n,Ttot=sum(T.map((v,s)=>v*mult[s])),c=rt(sum(T.map((v,s)=>mul(v,O[s])*mult[s]))),eta=max(...O);function h3(H){return ce((Ttot+mul(H,rt(H))+3n*mul(c,rt(H))+3n*mul(eta,H))*Q**3n,L3)}
const th=P(".00458");let lo=0n,hi=Q/100n;if(h3(lo)<=th)while(hi-lo>Q/1000000000n){let m=(hi+lo)/2n;if(h3(m)<=th)lo=m;else hi=m}
console.log('conditional E/T/O',JSON.stringify({E:E.map(String),T:T.map(String),O:O.map(String)}));console.log('h3',fp(h3(0n)),'residual',fp(lo),'ok',h3(0n)<=th)
