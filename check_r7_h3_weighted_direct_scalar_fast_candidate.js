// Conditional updated 13-group candidate using direct weighted F48/F66 to K/S10 cross caps. Exact outward arithmetic, no whole tail claim. Inputs pending independent raw audit remain conditional.
// D16 split self/mixed and new K-S10/common-mask cross require independent review.
const Q=10n**30n,ce=(a,b)=>(a+b-1n)/b,mul=(a,b)=>ce(a*b,Q),min=(...x)=>x.reduce((a,b)=>a<b?a:b),sum=x=>x.reduce((a,b)=>a+b,0n);
function P(x){let[a,b=""]=String(x).split(".");return BigInt(a||"0")*Q+BigInt((b+"0".repeat(30)).slice(0,30))}
function rt(x){let l=0n,h=Q;while(h*h<x*Q)h*=2n;while(h-l>1n){const m=(h+l)/2n;if(m*m>=x*Q)h=m;else l=m}return h}
const geo=(a,b)=>rt(mul(a,b)),A=(x,m)=>{if(!x)throw Error(m)},mult=[1n,3n,3n,1n];
const G=[
["K",[".010478",".000996952",".000008509","0"],[".047392987",".029530849",".004","0"]],
["S10",[".001864347883",".000276373562",".000015000941","0"],[".027619",".007659",".000795","0"]],
["N10",[".000234933",".000061468",".000008932","0"],[".015327525",".007840154",".002988646","0"]],
["B4",["0.000107946635","0.000015629064","0.000000576265","0.000000005923"],[".003398010",".000683631",".000114850",".000018905"]],
["L12",[".000071261410",".000051440058",".000029666109",".000005441251"],[".003655623224",".002805255530",".002010607508",".000885064425"]],
["L14",[".000033970303",".000031227671",".000027084734",".000016189135"],[".001904798373",".001730820466",".001543473858",".001186062362"]],
["L16",[".000022651270",".000024058154",".000024998621",".000024858080"],[".001176992827",".001183350052",".001180339052",".001163118112"]],
["T12",[".000023466952",".000006106269",".000000292066","0"],[".002967456121",".001319946288",".000312069171","0"]],
["48",[".000155316536",".000056528904",".000010200212",".000000268387"],[".006598634",".003903201",".001210042",".000142421"]],
["66",[".000226872797",".000012752265",".000000593210","0"],[".004047229",".000648394",".000134791","0"]],
["L18NT",[".000016532904","0","0",".000025682679"],[".004486","0","0",".005495"]],
["48S",[".000108649369",".000018723153",".000000577065",".000000001196"],[".003941981",".002369967",".000443769",".000034572"]],
["48I",[".000009848693",".000000745706",".000000044812",".000000003489"],[".001366518",".000330702",".000065859",".000009677"]]
].map(([n,e,o])=>({n,e:e.map(P),o:o.map((x,i)=>min(P(x),rt(P(e[i]))))}));
const tK=[".000308914",".000025207",".000000034036","0"].map(P);
const Ctab={
"48|K":[".001164834",".000218695",".000009317","0"],
"66|K":[".001386951",".000093594",".000002247","0"],
"48|S10":[".000593781",".000148118",".000005840","0"],
"66|S10":[".000717643",".000070351",".000001320","0"],
"L12|L14":[".000039850616",".000033151471",".000023719957",".000008035878"],
"L12|L16":[".000023669328",".000021657993",".000017350414",".000008016775"],
"L14|L16":["0.000023502854","0.000023386563","0.000022259427","0.000017397677"],
"K|T12":[".001053597",".000146276",".000003929","0"],
"S10|T12":[".000312696",".000056189",".000001117","0"],"L12|T12":[".000109166634",".000047908502",".000008134275","0"],"L14|T12":[".000054328477",".000028751057",".000006246843","0"],"L16|T12":[".000027328095",".000016434193",".000004239486","0"],
"L12|L18NT":[".000016016149","0","0","1"],"L14|L18NT":[".000016766098","0","0","1"],"L16|L18NT":[".000017467454","0","0","1"],"K|S10":[".004464",".000508702","1","0"]
};
function rDirect(b,s,a,z){
 if(s!==0)return Q;
 let q={"L12":".000043344690","L14":".000012839111","L16":".000004252750","L18NT":".000001429734"}[b.n];
 if(!q)return Q;
 let e=b.e[s],Pcross=mul(rt(mul(P(".293469"),a))+rt(P(q))+rt(mul(P(".013076"),z)),rt(mul(P(".293469"),a))+rt(P(q))+rt(mul(P(".013076"),z)));
 let t=geo(P(".000155196914"),e);if(b.n==="L16")t=min(t,P(".000026469647"));
 return Pcross+geo(P(".000016571"),e)+geo(P(".000000473"),e)+geo(P(".000000867"),e)+t;
}
function kCross(b,s){if(s>1)return Q;let l=s?ce(P(".000652"),3n):P(".00236"),h=P(s?".000036":".0013138"),R=P(s?".000197048":".001647120"),a,z;
switch(b.n){
case "L12":a=P(s?".000039366831":".000054433010");z=P(s?".000088414":".000469715");break;
case "L14":a=P(s?".000015098767":".000016464076");z=P(s?".000026680858":".000127281030");break;
case "L16":a=P(s?".000006234601":".000005156884");z=P(s?".000012578459":".000048516555");break;
case "L18NT":a=P(s?"0":".000001640850");z=P(s?"0":".000022503588");break;
case "48":return Q;
case "66":return Q;
default:return Q}return a+z+min(geo(R,b.e[s]),rDirect(b,s,a,z))}

const L0=P("1.156195"),L2=L0*L0,L3=L2*L0;function fp(x){return Number(x)/Number(Q)}
function seed(x,H){let c=rt(sum(x.T.map((v,i)=>mul(v,x.O[i])*mult[i]))),eta=x.O.reduce((a,b)=>a>b?a:b),Tr=x.Ts+mul(H,rt(H))+3n*mul(c,rt(H))+3n*mul(eta,H),Et=mul(rt(x.Es)+rt(H),rt(x.Es)+rt(H)),h3=ce(Tr*Q*Q*Q,L3),h2=ce(Et*Q*Q,L2),hs=mul(h3,h3);return {h3,h2,ok:h3<=P(".00458")}}
function optHier(n0){let T=[],Eout=[],O=[];for(let s=0;s<4;s++){
let l=s===0?P(".00236"):s===1?ce(P(".000652"),3n):0n,h=s===0?P(".0013138"):s===1?P(".000036"):0n,rest=s===0?P(".001647120"):s===1?P(".000197048"):G[0].e[s],r0=s===0?P(".000791124"):s===1?P(".000046664"):rest,t=s===0?P(".000155196914"):s===1?ce(P(".000155792897"),3n):0n;
let El=[l,h,rest],ol=[s===0?P(".005049840"):s===1?P(".014746731"):0n,s===0?P(".013659342"):s===1?P(".001370544"):0n,s===0?P(".028683"):s===1?P(".016348"):G[0].o[s]],a=P(s?".147503":".293469"),d=P(".013076"),q=P(s?".00000321":".00000665"),lh=s<2?P(s?".000021667":".0004942"):0n,lq=P(s?".00000233":".0000081"),hq=geo(h,q),f=P(s?".000000207":".000016571"),S=P(s?".000000000000075":".000000473"),W=P(s?"0":".000000867"),sq=x=>mul(x,x);
let lp=sq(geo(a,l)+rt(lq)+geo(d,lh)),hp=sq(geo(a,lh)+rt(hq)+geo(d,h)),lf=s?geo(l,f):P(".0000019"),hf=s?geo(h,f):P(".00003266"),lr=min(geo(l,rest),min(geo(l,r0),lp+lf+geo(l,S)+geo(l,W))+geo(l,t)),hr=min(geo(h,rest),min(geo(h,r0),hp+hf+geo(h,S)+geo(h,W))+geo(h,t));
let lowC=[[l,lh,lr],[lh,h,hr],[lr,hr,rest]],high=G.slice(1,n0),n=high.length+3,NG=[...El.map((e,i)=>({e,o:ol[i],n:["L","H","R"][i]})),...high.map(x=>({e:x.e[s],o:x.o[s],n:x.n}))];
function wholeKcross(b){let ca=Ctab[["K",b.n].sort().join("|")];return min(geo(G[0].e[s],b.e[s]),ca?P(ca[s]):Q,kCross(b,s))}
function lowDirect(i,b){if(i===2){if(s!==0)return Q; let a=lowDirect(0,b),z=lowDirect(1,b);return rDirect(b,s,a,z);}if(s>1)return 0n;switch(b.n){
case "L12":return i===0?P(s?".000039366831":".000054433010"):P(s?".000088414":".000469715");
case "L14":return i===0?P(s?".000015098767":".000016464076"):P(s?".000026680858":".000127281030");
case "L16":return i===0?P(s?".000006234601":".000005156884"):P(s?".000012578459":".000048516555");
case "T12":return i===0?P(s?".000024918":".000159882"):P(s?".000030308":".000390303");
case "L18NT":return i===0?P(s?"0":".000001640850"):P(s?"0":".000022503588");
case "48":return Q;
case "66":return Q;
default:return Q}}
function cr(i,j){if(i===j)return NG[i].e;if(i<3&&j<3)return lowC[i][j];if(j<3)return cr(j,i);if(i<3)return min(geo(NG[i].e,NG[j].e),lowDirect(i,high[j-3]),wholeKcross(high[j-3]));
let ca=Ctab[[NG[i].n,NG[j].n].sort().join("|")];return min(geo(NG[i].e,NG[j].e),ca?P(ca[s]):Q)}
let cg=Array.from({length:n},(_,i)=>Array.from({length:n},(_,j)=>cr(i,j))),B=cg.map((r,i)=>r.map((c,j)=>i===j?NG[i].o:min(geo(NG[i].o,NG[j].o),rt(c))));
const size=1<<n,ids=Array.from({length:size},(_,m)=>Array.from({length:n},(_,i)=>i).filter(i=>m>>i&1)),em=Array(size).fill(0n),om=Array(size).fill(0n),tm=Array(size).fill(0n),proposal=Array(size).fill(0),raw=Array.from({length:n},()=>Array(size).fill(0n));
for(let i=0;i<n;i++)for(let mask=1;mask<size;mask++){let b=mask&-mask,j=31-Math.clz32(b);raw[i][mask]=raw[i][mask^b]+cg[i][j]}
let kc=Array.from({length:8},(_,m)=>high.map((b,j)=>min(sum(ids[m].map(i=>cg[i][j+3])),wholeKcross(b))));
const rawF=raw.map(v=>v.map(fp)),kcF=kc.map(v=>v.map(fp));
// Fast proposal only; any selected split is checked exactly by cm and pairExact below.
const ksum=Array.from({length:8},()=>new Float64Array(size)), hh=new Float64Array(size), ll=new Float64Array(8);
for(let m=1;m<8;m++){let bit=m&-m,j=31-Math.clz32(bit);ll[m]=ll[m^bit]+2*rawF[j][m^bit]+rawF[j][bit];}
for(let m=8;m<size;m+=8){let bit=m&-m,j=31-Math.clz32(bit);hh[m]=hh[m^bit]+2*rawF[j][m^bit]+rawF[j][bit];for(let l=0;l<8;l++)ksum[l][m]=ksum[l][m^bit]+kcF[l][j-3];}
function cmF(a,b){let la=a&7,lb=b&7,ha=a&~7,hb=b&~7;let z=(ll[la|lb]-ll[la]-ll[lb]+hh[ha|hb]-hh[ha]-hh[hb])/2+ksum[la][hb]+ksum[lb][ha];return Math.min(Math.max(0,z),Math.sqrt(fp(em[a])*fp(em[b])));}

function cm(a,b){let la=a&7,lb=b&7,ha=a&~7,hb=b&~7;let z=sum(ids[la].map(i=>raw[i][lb]))+sum(ids[ha].map(i=>raw[i][hb]));for(let j of ids[hb])z+=kc[la][j-3];for(let i of ids[ha])z+=kc[lb][i-3];return min(z,geo(em[a],em[b]));}
function evalRow(ix,mat,diag){let v=diag.map(o=>Math.max(1e-40,Math.sqrt(fp(o)))),m=mat.map(r=>r.map(fp));for(let k=0;k<10;k++){let w=m.map(r=>r.reduce((sum,x,i)=>sum+x*v[i],0)),ma=Math.max(...w);if(!ma)break;v=w.map(x=>Math.max(1e-20,x/ma))}
let vi=v.map(x=>BigInt(Math.max(1,Math.ceil(x*1e12))));return mat.map((r,i)=>ce(sum(r.map((x,j)=>x*vi[j])),vi[i])).reduce((a,b)=>a>b?a:b)}
for(let mask=1;mask<size;mask++){let ix=ids[mask],lo=mask&7,hi=mask&~7;
let eLow=lo?min(G[0].e[s],sum(ids[lo].map(i=>raw[i][lo]))):0n;em[mask]=eLow+sum(ids[hi].map(i=>raw[i][hi]));for(let j of ids[hi])em[mask]+=2n*kc[lo][j-3];
let best=min(sum(ix.map(i=>NG[i].o)),rt(em[mask]),evalRow(ix,ix.map(i=>ix.map(j=>B[i][j])),ix.map(i=>NG[i].o)));
if(!hi)best=min(best,G[0].o[s]);
if(lo&&hi){let ho=om[lo],js=ids[hi],d0=[ho,...js.map(i=>NG[i].o)],arr=[-1,...js],mat=arr.map((i,a)=>arr.map((j,b)=>a===b?d0[a]:i===-1||j===-1?min(geo(d0[a],d0[b]),rt(kc[lo][(i===-1?j:i)-3])):B[i][j]));best=min(best,evalRow(arr,mat,d0))}
om[mask]=best;
if(ix.length===1){tm[mask]=mul(NG[ix[0]].o,NG[ix[0]].e);if(!hi)tm[mask]=min(tm[mask],tK[s]);proposal[mask]=fp(tm[mask]);continue}
function pairFloat(a,b,cx){
 const r=(x,y)=>Math.min(fp(om[x])*cx,fp(om[y])*fp(em[x]),Math.sqrt(fp(om[x])*proposal[x]*fp(em[y])));
 let p=r(a,b),q=r(b,a);
 for(let k=0;k<5;k++){p=Math.min(p,Math.sqrt(proposal[a]*q));q=Math.min(q,Math.sqrt(proposal[b]*p));}
 return p+q;
}
function pairExact(a,b,cx){
 const r=(x,y)=>min(mul(om[x],cx),mul(om[y],em[x]),rt(mul(mul(om[x],tm[x]),em[y])));
 let p=r(a,b),q=r(b,a);
 for(let k=0;k<5;k++){p=min(p,geo(tm[a],q));q=min(q,geo(tm[b],p));}
 return p+q;
}
let bestV=Infinity,ba=0;
for(let a=(mask-1)&mask;a;a=(a-1)&mask){let b=mask^a;if(a>=b)continue;let cx=cmF(a,b),p=(x,y)=>Math.min(fp(om[x])*cx,fp(om[y])*fp(em[x]),Math.sqrt(fp(om[x])*proposal[x]*fp(em[y]))),v=proposal[a]+proposal[b]+3*pairFloat(a,b,cx);if(v<bestV){bestV=v;ba=a}}
A(ba!==0,"split");let a=ba,b=mask^a,cx=cm(a,b),p=(x,y)=>min(mul(om[x],cx),mul(om[y],em[x]),rt(mul(mul(om[x],tm[x]),em[y])));tm[mask]=tm[a]+tm[b]+3n*pairExact(a,b,cx);if(!hi)tm[mask]=min(tm[mask],tK[s]);proposal[mask]=fp(tm[mask]);
}
let m=size-1;T.push(tm[m]);Eout.push(em[m]);O.push(om[m]);}
return {T,E:Eout,O,Ts:sum(T.map((v,i)=>v*mult[i])),Es:sum(Eout.map((v,i)=>v*mult[i]))}}
for(let n=13;n<=13;n++){let x=optHier(n),v=seed(x,0n),l=0n,h=P(".01");if(v.ok)while(h-l>Q/1000000000n){let m=(l+h)/2n;if(seed(x,m).ok)l=m;else h=m}console.log("HIER",n,fp(x.Ts),fp(x.Es),x.O.map(fp),fp(v.h3),fp(v.h2),v.ok,"residual",fp(l));console.log("SECTORS",JSON.stringify({T:x.T.map(String),E:x.E.map(String),O:x.O.map(String)}));}
