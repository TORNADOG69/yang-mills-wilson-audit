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
const inc=Array.from({length:21},()=>Array(21).fill(0n));for(let k=0;k<=20;k++){let b=S;for(let p=k;p<=20;p++){inc[p][k]=rt(b);let t=p-k;if(p<20)b=di(mul(b,meanp)*BigInt(p+1)*BigInt(nP-p),(t+1)*(t+1))}}
function E(k,a,b,d){let q=a+b+d,t=k+q;if(t===1)return k?E1:E_W;if(t===2){if(k===2)return E2;if(k===1)return E_PW;if(a===2||b===2||d===2)return E_WWsame;return E_WW};let f=fac[k]*fac[a]*fac[b]*fac[d];return ceil(Rn**BigInt(8*t)*mixed[t][k]*S,Rd**BigInt(8*t)*f*f)}
let sector=Array(8).fill(0n),tripSector=Array(8).fill(0n);
for(let a=0;a<=16;a++)for(let b=0;b<=16;b++)for(let d=0;d<=16;d++){let q=a+b+d;if(!q||q>20)continue;let j=(a%2)+2*(b%2)+4*(d%2),h=Array.from({length:21-q},(_,k)=>rt4(E(k,a,b,d)));for(let p=Math.max(0,3-q);p+q<=20;p++){let v=0n;for(let k=0;k<=p;k++)v+=mul(inc[p][k],h[k]);let hs=sq(v);sector[j]+=hs;if(p+q===3)tripSector[j]+=hs}}
const poisson=ceil(32n**21n*S,10n**21n*fac[21]); // (3.2)^21/21!
const tail=ceil(poisson*220n,188n); // 1/(1-3.2/22)=220/188
if(tail>=c("0.000000001"))throw Error("large order trace tail");
sector=sector.map(x=>x+tail);
const Emix=sum(sector.map(sq)), allSec=sector.slice();allSec[0]+=c("0.022975"); const Eall=sum(allSec.map(sq));
const tripMix=sum(tripSector.map(sq)); tripSector[0]+=rt(c("0.00002845")); const tripAll=sum(tripSector.map(sq));
if(Emix>=c("0.0012")||Eall>=c("0.0023")||tripMix>=c("0.000080")||tripAll>=c("0.0003"))throw Error("bound");

// Operator cap from audited actual low residual block row estimates.
const rp=c("0.0145"), h4=c("0.000000174"), Kw=c("1.218");
const Wlin=Kw+16n*h4+2n*(mul(Kw,rp+mul(sq(rp),rp))+16n*h4)+2n*mul(Kw,sq(rp))+16n*h4;
if(Wlin>=c("1.26"))throw Error("W linear");
const PWg=sq(rt(c("87"))+mul(rt(c("192")),mul(c("0.004808"),rt(c("1.26")))));
if(PWg>=c("89"))throw Error("PW g shift");
function opH(k,a,b,d){let q=a+b+d,t=k+q;if(t===1)return rt(mul(k?c("1.563"):c("1.26"),rpow(4)));if(t===2){let f=k===2?c("22.755"):k===1?c("89"):(a===2||b===2||d===2)?c("14"):c("28");return rt(mul(f,rpow(8)))}return rt4(E(k,a,b,d))}
let opSec=Array(8).fill(tail),opTrip=Array(8).fill(0n);
for(let a=0;a<=16;a++)for(let b=0;b<=16;b++)for(let d=0;d<=16;d++){let q=a+b+d;if(q>20)continue;let j=(a%2)+2*(b%2)+4*(d%2),h=Array.from({length:21-q},(_,k)=>k+q?opH(k,a,b,d):0n);for(let p=Math.max(0,3-q);p+q<=20;p++){let v=0n;for(let k=0;k<=p;k++)v+=mul(inc[p][k],h[k]);let x=sq(v);opSec[j]+=x;if(p+q===3)opTrip[j]+=x}}
if(opSec[0]>=c("0.025")||opSec[1]>=c("0.016")||opSec[3]>=c("0.007")||opSec[7]>=c("0.0025")||opTrip[0]>=c("0.0035"))throw Error("operator");


// Refined pure elementary triple cap independently from new sixth.
let r3cap=ceil(Rn**24n*M6P*S,Rd**24n*36n),p=rpow(4),a2=3n*190n*mul(p,sq(c0)),gamma=mul(rpow(8),sq(sq(c0))),L=mul(gamma,17955n*rt(E1)+36480n*c("0.005045"));let pcap=sq(sq(rt4(r3cap)+rt(mul(a2,rt(E2)))+rt(L)));if(pcap>=c("0.00002845"))throw Error("pure triple cap");
const eS=[c("0.002270045"),c("0.000388098"),c("0.000388098"),c("0.000016576"),c("0.000388098"),c("0.000016576"),c("0.000016576"),0n],oS=[c("0.028439"),c("0.008643"),c("0.008643"),c("0.000994"),c("0.008643"),c("0.000994"),c("0.000994"),0n],d=c("0.013076"),newE=tripSector.map((x,i)=>sq(sq(rt(x)+rt(mul(d,rt(eS[i])))))),newOp=opTrip.map((x,i)=>sq(rt(x)+rt(mul(d,oS[i]))));
if(sum(newE)>=c("0.000167"))throw Error("scalar non-simple component");

const fmt=x=>(x/S).toString()+"."+((x%S).toString().padStart(80,"0").slice(0,20));
console.log(JSON.stringify({sector:sector.map(fmt),tail:fmt(tail),Emix:fmt(Emix),Eall:fmt(Eall),tripSector:tripSector.map(fmt),tripMix:fmt(tripMix),tripAll:fmt(tripAll),opSec:opSec.map(fmt),opTrip:opTrip.map(fmt),Wlin:fmt(Wlin),PWg:fmt(PWg),pcap:fmt(pcap),newE:newE.map(fmt),newOp:newOp.map(fmt),newTotal:fmt(sum(newE))}));
