// Exact outward 4+simple8 disjoint scalar HS/op bound.
const S=10n**50n,c=x=>{let [a,b=""]=String(x).split(".");return BigInt(a)*S+BigInt((b+"0".repeat(50)).slice(0,50))};
const ceil=(a,b)=>(a+b-1n)/b,mul=(a,b)=>ceil(a*b,S),div=(a,b)=>ceil(a*S,b),di=(a,n)=>ceil(a,BigInt(n)),sq=x=>mul(x,x),sum=xs=>xs.reduce((a,b)=>a+b,0n),prod=(...xs)=>xs.reduce(mul,S),pow=(a,n)=>{let x=S;while(n--)x=mul(x,a);return x};
function isqrt(x){if(x===0n)return 0n;let y=1n<<BigInt((x.toString(2).length+1)>>1);for(;;){let z=(y+x/y)>>1n;if(z>=y)return y;y=z}}
const powdown=(x,n)=>{let a=S;while(n--)a=a*x/S;return a};
const rt=x=>{let t=isqrt(x*S);return t*t===x*S?t:t+1n}, min=(a,b)=>a<b?a:b;
const r=c("0.24025"),rl=c("0.24019"),c0=2n*r,delta=c("0.004808"),smean=1920n*sq(c(".024"));
const N=[1920,256,256,64,256,64,64,0],v=[c("2.256775187543"),c("1.159679052304"),c("1.159679052304"),c("1.081595276410"),c("1.159679052304"),c("1.081595276410"),c("1.081595276410"),0n],Vsum=N.map((n,i)=>BigInt(n)*v[i]),WB4=c("3134"),E8=[c(".000016571"),c(".000000207"),c(".000000207"),c(".000000027"),c(".000000207"),c(".000000027"),c(".000000027"),0n],sup2=di(16n*S,3);
const Pmax=[138,139,139,140,139,140,140,0],MP=rt(div(c("0.00236"),powdown(rl,8)))+192n*sq(delta),T=[],MB=[];
for(let s=0;s<8;s++){T[s]=BigInt(N[s])*rt(mul(sup2,v[s]));MB[s]=rt(div(E8[s],powdown(rl,16)))+(s===0?smean:0n)}
const trB2=T.map(sq);
let out=[],total=0n;
for(let s=0;s<8;s++){let w=sum([1,2,4].map(e=>T[s^e])),Qp=mul(pow(r,24),sq(mul(rt(c("45.51")),rt(trB2[s]))+mul(MP,MB[s]))),Qw=min(prod(pow(r,24),c("28"),sq(w)),sq(sum([1,2,4].map(e=>rt(prod(pow(r,24),rt(WB4),sup2*BigInt(N[s^e]),MB[s^e])))))),A2=BigInt(Pmax[s])*prod(pow(r,4),sq(c0)),L=prod(sq(A2),E8[s]),G2=BigInt(Pmax[s])*c("1.517")+sq(BigInt(Pmax[s])*delta),Cross=prod(rt(E8[s]),pow(r,16),sq(c0),Vsum[s],G2),Pfull=min(pow(rt(rt(Qp))+rt(rt(L)),4),sq(rt(Qp)+rt(L)+2n*rt(Cross))),Es=sq(rt(Pfull)+rt(Qw));
let Kp=c("45.51")+sq(MP),Kb=mul(sup2*BigInt(N[s]),MB[s]),etapQ=min(mul(pow(r,12),rt(mul(Kp,Kb))),prod(pow(r,12),Vsum[s],c("1.517")+192n*sq(delta))),etaL=mul(A2,rt(E8[s])),etaP=sq(rt(etapQ)+rt(etaL)),etaW=sum([1,2,4].map(e=>min(mul(pow(r,12),rt(mul(28n*sup2*BigInt(N[s^e]),MB[s^e]))),prod(pow(r,12),Vsum[s^e],c("1.26"))))),eta=min(rt(Es),etaP+etaW);total+=Es;out.push({s,Qp,Qw,L,Cross,Pfull,E:Es,eta})}
if(total>=c("0.000012224"))throw Error("bound");


const fmt=x=>(x/S).toString()+"."+((x%S).toString().padStart(50,"0").slice(0,20));console.log(JSON.stringify({total:fmt(total),out:out.map(o=>Object.fromEntries(Object.entries(o).map(([k,v])=>[k,k==="s"?v:fmt(v)])))}));