// Exact outward 4+simple8 disjoint scalar HS/op bound.
const S=10n**50n,c=x=>{let [a,b=""]=String(x).split(".");return BigInt(a)*S+BigInt((b+"0".repeat(50)).slice(0,50))};
const ceil=(a,b)=>(a+b-1n)/b,mul=(a,b)=>ceil(a*b,S),div=(a,b)=>ceil(a*S,b),di=(a,n)=>ceil(a,BigInt(n)),sq=x=>mul(x,x),sum=xs=>xs.reduce((a,b)=>a+b,0n),prod=(...xs)=>xs.reduce(mul,S),pow=(a,n)=>{let x=S;while(n--)x=mul(x,a);return x};
function isqrt(x){if(x===0n)return 0n;let y=1n<<BigInt((x.toString(2).length+1)>>1);for(;;){let z=(y+x/y)>>1n;if(z>=y)return y;y=z}}
const powdown=(x,n)=>{let a=S;while(n--)a=a*x/S;return a};
const rt=x=>{let t=isqrt(x*S);return t*t===x*S?t:t+1n}, min=(a,b)=>a<b?a:b;
const r=c("0.24025"),rl=c("0.24019"),c0=2n*r,delta=c("0.004808"),r2=c("0.341953"),r4=c("0.051717"),smean=c("140.685");
const hist=[[8448,4800,0],[0,5824,2048],[0,5824,2048],[0,480,512],[0,5824,2048],[0,480,512],[0,480,512],[0,0,0]],N=hist.map(a=>a.reduce((x,y)=>x+y,0));
const E8=[c("0.000155196914"),di(c("0.000155792897"),3),di(c("0.000155792897"),3),di(c("0.000003838606"),3),di(c("0.000155792897"),3),di(c("0.000003838606"),3),di(c("0.000003838606"),3),0n];
const Pmax=[140,140,140,135,140,135,135,0],MP=rt(div(c("0.00236"),powdown(rl,8)))+192n*sq(delta),T=[],MB=[];
for(let s=0;s<8;s++){T[s]=0n;for(let i=0;i<3;i++){let k=i+3,T4=2n*S+9n*pow(r2,k)+5n*pow(r4,k);T[s]+=BigInt(hist[s][i])*rt(T4)}MB[s]=rt(div(E8[s],powdown(rl,16)))+(s===0?smean:0n)}
let out=[],total=0n;
for(let s=0;s<8;s++){let w=sum([1,2,4].map(e=>T[s^e])),Qp=mul(pow(r,24),sq(mul(rt(c("45.51")),T[s])+mul(MP,MB[s]))),Qw=prod(pow(r,24),c("28"),sq(w)),A2=BigInt(Pmax[s])*prod(pow(r,4),sq(c0)),L=prod(sq(A2),E8[s]),G2=BigInt(Pmax[s])*c("1.517")+sq(BigInt(Pmax[s])*delta),Cross=prod(rt(E8[s]),pow(r,16),sq(c0),c("4"),BigInt(N[s])*S,G2),Pfull=min(pow(rt(rt(Qp))+rt(rt(L)),4),sq(rt(Qp)+rt(L)+2n*rt(Cross))),Es=sq(rt(Pfull)+rt(Qw));
let Kp=c("45.51")+sq(MP),Kb=4n*BigInt(N[s])*MB[s],etapQ=mul(pow(r,12),rt(mul(Kp,Kb))),etaL=mul(A2,rt(E8[s])),etaP=sq(rt(etapQ)+rt(etaL)),etaW=sum([1,2,4].map(e=>mul(pow(r,12),rt(28n*4n*BigInt(N[s^e])*MB[s^e])))),eta=min(rt(Es),etaP+etaW);total+=Es;out.push({s,Qp,Qw,L,Cross,Pfull,E:Es,eta})}
if(total>=c("0.000750"))throw Error("bound");

let Trn=0n,Trs=0n;for(let i=0;i<3;i++){let k=i+3,m2=S+3n*pow(r2,k);Trn+=BigInt(hist[0][i])*m2;Trs+=BigInt(hist[1][i])*m2}
const etaGX=sq(rt(c("45.51"))+prod(rt(c("192")),delta,rt(c("1.517")))),QX=mul(pow(r,16),sq(rt(mul(etaGX,Trn))+mul(rt(div(c("0.00236"),powdown(rl,8))),rt(smean)))),LX=prod(BigInt(Pmax[0])*S,pow(r,4),sq(c0),rt(mul(E8[0],c("0.00236")))),PX=sq(rt(QX)+rt(LX)),WX=prod(pow(r,16),c("87"),3n*Trs),cross=PX+WX;
if(cross>=c("0.000627"))throw Error("cross");

const fmt=x=>(x/S).toString()+"."+((x%S).toString().padStart(50,"0").slice(0,20));console.log(JSON.stringify({total:fmt(total),cross:fmt(cross),QX:fmt(QX),LX:fmt(LX),PX:fmt(PX),WX:fmt(WX),out:out.map(o=>Object.fromEntries(Object.entries(o).map(([k,v])=>[k,k==="s"?v:fmt(v)])))}));
