// Exact outward checker for all distinct basic4 scalar products m>=3, split center sectors.
const S=10n**80n, c=x=>{let [a,b=""]=String(x).split(".");return BigInt(a)*S+BigInt((b+"0".repeat(80)).slice(0,80))};
const ceil=(a,b)=>(a+b-1n)/b, mul=(a,b)=>ceil(a*b,S), di=(a,n)=>ceil(a,BigInt(n)), sq=x=>mul(x,x), sum=xs=>xs.reduce((a,b)=>a+b,0n);
function isqrt(x){if(x===0n)return 0n;let y=1n<<BigInt((x.toString(2).length+1)>>1);for(;;){let z=(y+x/y)>>1n;if(z>=y)return y;y=z}}
const rt=x=>{let t=isqrt(x*S);return t*t===x*S?t:t+1n}, rt4=x=>rt(rt(x));
function nthceil(a,n){if(n===1)return a;let nn=BigInt(n),x=1n<<BigInt(Math.ceil(a.toString(2).length/n));for(;;){let y=((nn-1n)*x+a/x**(nn-1n))/nn;if(y>=x){while(x**nn>a)x--;while((x+1n)**nn<=a)x++;return x**nn===a?x:x+1n}x=y}}
const fac=[1n];for(let n=1;n<=240;n++)fac[n]=fac[n-1]*BigInt(n);
const Rn=24025n,Rd=100000n,c0=c("0.4805"),nP=192, nAll=240, M6P=1134600887n, M6W=874000n;
const rpow=(n)=>ceil(Rn**BigInt(n)*S,Rd**BigInt(n));
const meanp=mul(rpow(4),sq(c0)), E1=c("0.00236"), E2=c("0.00000665"), E_PW=c("0.00000321"), E_W=di(c("0.000652"),3);
const E_WW=mul(rpow(16),c("3134")), E_WWsame=di(E_WW,4);
const mixed=Array.from({length:21},()=>Array(21).fill(0n));
for(let t=3;t<=20;t++){let mp=M6P*1182n**BigInt(2*t-6),mw=M6W*64n**BigInt(2*t-6);for(let k=0;k<=t;k++)mixed[t][k]=nthceil(mp**BigInt(k)*mw**BigInt(t-k),t)}

// Exact geometry: 64-bit vertex masks, 192 elementary and 48 axial winding supports.
const ix=(x,y,z)=>x+4*y+16*z,step=(x,d)=>{let a=[x%4,Math.floor(x/4)%4,Math.floor(x/16)];a[d]=(a[d]+1)%4;return ix(...a)};
const bits=v=>v.reduce((m,a)=>m|(1n<<BigInt(a)),0n);let P=[],W=[];
for(let x=0;x<64;x++)for(let i=0;i<3;i++)for(let j=i+1;j<3;j++)P.push(bits([x,step(x,i),step(x,j),step(step(x,i),j)]));
for(let d=0;d<3;d++)for(let x=0;x<64;x++)if([x%4,Math.floor(x/4)%4,Math.floor(x/16)][d]===0)W.push(bits([x,step(x,d),step(step(x,d),d),step(step(step(x,d),d),d)]));
const B=[...P,...W];if(P.length!==192||W.length!==48||new Set(B).size!==240)throw Error("basic geometry");
const hit=B.map(b=>P.reduce((mask,p,i)=>mask|((p&b)?1n<<BigInt(i):0n),0n));
const pc=x=>{let n=0;while(x){x&=x-1n;n++}return n};let min1=192,min2=192,min3=192,count2=0,count3=0;
for(let i=0;i<B.length;i++){min1=Math.min(min1,pc(hit[i]));for(let j=i+1;j<B.length;j++){if(B[i]&B[j])continue;count2++;min2=Math.min(min2,pc(hit[i]|hit[j]));for(let k=j+1;k<B.length;k++){if((B[i]|B[j])&B[k])continue;count3++;min3=Math.min(min3,pc(hit[i]|hit[j]|hit[k]))}}}
if(min1!==32||min2!==52||min3!==71||count2!==23880||count3!==1292880)throw Error("geometry minima");
for(let x=0;x<64;x++)if(P.filter(p=>p&(1n<<BigInt(x))).length!==12)throw Error("vertex incidence");
const mins=[0,min1,min2,min3],blocked=s=>Math.max(12*s,mins[Math.min(s,3)]);
const inc=Array.from({length:17},(_,q)=>Array.from({length:17},()=>Array(17).fill(0n)));
for(let q=0;q<=16;q++)for(let k=0;k+q<=16;k++){let b=S;for(let p=k;p+q<=16;p++){inc[q][p][k]=rt(b);let t=p-k;if(p+q<16)b=di(mul(b,meanp)*BigInt(p+1)*BigInt(nP-blocked(p+q)),(t+1)*(t+1))}}
function Eold(k,a,b,d){let q=a+b+d,t=k+q;if(t===1)return k?E1:E_W;if(t===2){if(k===2)return E2;if(k===1)return E_PW;if(a===2||b===2||d===2)return E_WWsame;return E_WW};let f=fac[k]*fac[a]*fac[b]*fac[d];return ceil(Rn**BigInt(8*t)*mixed[t][k]*S,Rd**BigInt(8*t)*f*f)}
function E(k,a,b,d){let t=k+a+b+d,q=a+b+d;if(t<=2)return Eold(k,a,b,d);let ways=fac[16]/(fac[a]*fac[16-a])*fac[16]/(fac[b]*fac[16-b])*fac[16]/(fac[d]*fac[16-d]),pp=1n;for(let j=0;j<k;j++)pp*=BigInt(nP-blocked(q+j));ways*=pp;let tr=ceil(mul(rpow(4*t),mom(k,q))*ways,fac[k]);return min(Eold(k,a,b,d),mul(opRaw(k,a,b,d),tr))}
function mom(k,q){let x=S;for(let i=0;i<q;i++)x=mul(x,c("1.042"));if(k){x=mul(x,c("1.0001"));for(let i=1;i<k;i++)x=mul(x,c("3.522"))}return x}
let sector=Array(8).fill(0n),tripSector=Array(8).fill(0n),opSec=Array(8).fill(0n),opTrip=Array(8).fill(0n);
const rp=c("0.0145"),h4=c("0.000000174"),Kw=c("1.218"),Wlin=Kw+16n*h4+2n*(mul(Kw,rp+mul(sq(rp),rp))+16n*h4)+2n*mul(Kw,sq(rp))+16n*h4;
if(Wlin>=c("1.26"))throw Error("Wlin");
const PWg=sq(rt(c("87"))+mul(rt(c("192")),mul(c("0.004808"),rt(c("1.26")))));if(PWg>=c("89"))throw Error("PWg");
const memo=new Map, min=(a,b)=>a<b?a:b,rawg=c("1.521439"),vP=c("3.522"),vW=c("1.042"),rawPP=c("60.309");
function opRaw(k,a,b,d){let ar=[k,a,b,d],t=k+a+b+d,key=ar.join(':');if(memo.has(key))return memo.get(key);let ans=null;if(t===1)ans=mul(k?rawg:c("1.26"),rpow(4));else if(t===2&&k===2)ans=mul(rawPP,rpow(8));
if(t>=2)for(let j=0;j<4;j++)if(ar[j]){let p=ar.slice();p[j]--;let cand=di(mul(mul(opRaw(...p),rpow(4)),j?16n*vW:192n*vP),ar[j]);ans=ans===null?cand:min(ans,cand)}if(ans===null)throw Error("empty");memo.set(key,ans);return ans}
function opH(k,a,b,d){let q=a+b+d,t=k+q;if(t===1)return rt(opRaw(k,a,b,d));if(t===2){let f=k===2?c("22.755"):k===1?c("89"):(a===2||b===2||d===2)?c("14"):c("28");return rt(min(mul(f,rpow(8)),opRaw(k,a,b,d)))}return min(rt4(E(k,a,b,d)),rt(opRaw(k,a,b,d)))}
for(let a=0;a<=16;a++)for(let b=0;b<=16;b++)for(let d=0;d<=16;d++){let q=a+b+d;if(q>16)continue;let j=(a%2)+2*(b%2)+4*(d%2),h=Array.from({length:17-q},(_,k)=>k+q?rt4(E(k,a,b,d)):0n),g=Array.from({length:17-q},(_,k)=>k+q?opH(k,a,b,d):0n);for(let p=Math.max(0,3-q);p+q<=16;p++){let v=0n,w=0n;for(let k=0;k<=p;k++){v+=mul(inc[q][p][k],h[k]);w+=mul(inc[q][p][k],g[k])};sector[j]+=sq(v);opSec[j]+=sq(w);if(p+q===3){tripSector[j]+=sq(v);opTrip[j]+=sq(w)}}}
const Eall=sum(sector.map(sq)),tripAll=sum(tripSector.map(sq));if(Eall>=c("0.000209")||tripAll>=c("0.000049")||opSec[0]>=c("0.00625"))throw Error("bound");
const fmt=x=>(x/S).toString()+"."+((x%S).toString().padStart(80,"0").slice(0,20));
console.log(JSON.stringify({sector:sector.map(fmt),Eall:fmt(Eall),tripSector:tripSector.map(fmt),tripAll:fmt(tripAll),opSec:opSec.map(fmt),opTrip:opTrip.map(fmt)}));
