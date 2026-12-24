// Actual arithmetic on conditional group inputs, new independently reviewed h3-only threshold.
// The full omitted tail remains unbounded. Integer sample-sector upper values copied from exact hierarchy output.
const Q=10n**30n,ce=(a,b)=>(a+b-1n)/b,mul=(a,b)=>ce(a*b,Q),sum=x=>x.reduce((a,b)=>a+b,0n),mult=[1n,3n,3n,1n];function rt(x){let l=0n,h=Q;while(h*h<x*Q)h*=2n;while(h-l>1n){let m=(h+l)/2n;if(m*m>=x*Q)h=m;else l=m}return h}
const T=["4753467711323246199851846999","360645391678070814364100494","9710652133307743336257650","1634599499152690668215276"].map(BigInt);
const E=["56114292986810163861359608172","9171422683256886051238501334","1043010414083723347124211986","302478585333337496739926590"].map(BigInt);
const O=["127279682581091922079051218622","65155045401689419848549712302","15731761730337835278231669718","9398937689075051456969508159"].map(BigInt);
function P(s){let[a,b=""]=String(s).split(".");return BigInt(a||"0")*Q+BigInt((b+"0".repeat(30)).slice(0,30))}
const min=(...a)=>a.reduce((x,y)=>x<y?x:y),geo=(a,b)=>rt(mul(a,b));
const groups=[
["L6+4+4",[".000152080308",".000015619827",".000000609266",".000000013454"],[".002245101",".000896515",".000288885",".000053773"]],
["ThetaExtras",[".000001605251",".000000287203",".000000005177","0"],[".001267",".000536",".000072","0"]]
];
for(const [name,ee,oo] of groups){
 for(let x=0;x<4;x++){let e= P(ee[x]),o=min(P(oo[x]),rt(e)),t=mul(e,o),c=geo(E[x],e);let p=min(mul(O[x],c),mul(o,E[x]),rt(mul(mul(O[x],T[x]),e))),q=min(mul(o,c),mul(O[x],e),rt(mul(mul(o,t),E[x])));
 for(let k=0;k<5;k++){p=min(p,geo(T[x],q));q=min(q,geo(t,p));}
 T[x]+=t+3n*(p+q);E[x]+=e+2n*c;O[x]=min(O[x]+o,rt(E[x]));}
 console.log("ADD",name,JSON.stringify({T:T.map(String),E:E.map(String),O:O.map(String)}));
}
const L=1156195n*10n**24n, L3=L**3n, Ttot=sum(T.map((v,i)=>v*mult[i])),Etotal=sum(E.map((v,i)=>v*mult[i])),c=rt(sum(T.map((v,i)=>mul(v,O[i])*mult[i]))),eta=O.reduce((a,b)=>a>b?a:b);
function h3(H){let total=Ttot+mul(H,rt(H))+3n*mul(c,rt(H))+3n*mul(eta,H);return ce(total*Q**3n,L3);}
const threshold=453n*10n**25n;
let lo=0n,hi=Q/100n;while(hi-lo>Q/1000000000n){let m=(lo+hi)/2n;if(h3(m)<=threshold)lo=m;else hi=m}
console.log(JSON.stringify({Ttot:String(Ttot),Etotal:String(Etotal),h3:String(h3(0n)),h3AtH:String(h3(lo)),H:String(lo),decimal:Number(lo)/Number(Q)}));
