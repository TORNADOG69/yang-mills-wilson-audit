// Exact outward 4+simple8 disjoint scalar HS/op bound.
const S=10n**50n,c=x=>{let [a,b=""]=String(x).split(".");return BigInt(a)*S+BigInt((b+"0".repeat(50)).slice(0,50))};
const ceil=(a,b)=>(a+b-1n)/b,mul=(a,b)=>ceil(a*b,S),div=(a,b)=>ceil(a*S,b),di=(a,n)=>ceil(a,BigInt(n)),sq=x=>mul(x,x),sum=xs=>xs.reduce((a,b)=>a+b,0n),prod=(...xs)=>xs.reduce(mul,S),pow=(a,n)=>{let x=S;while(n--)x=mul(x,a);return x};
function isqrt(x){if(x===0n)return 0n;let y=1n<<BigInt((x.toString(2).length+1)>>1);for(;;){let z=(y+x/y)>>1n;if(z>=y)return y;y=z}}
const powdown=(x,n)=>{let a=S;while(n--)a=a*x/S;return a};
const rt=x=>{let t=isqrt(x*S);return t*t===x*S?t:t+1n}, min=(a,b)=>a<b?a:b;
const r=c(".24025"),r2=c(".341953"),V0=1152n*(S+3n*pow(r2,2))+256n*(S+3n*pow(r2,3)),V1=384n*(S+3n*pow(r2,4));
const e0=mul(pow(r,12),di(sq(rt(mul(V0,c("71.12")))+rt(prod(c("42.61"),c("71.12"))))+3n*mul(V1,c("7.136")),2));
const e1=mul(pow(r,12),min(mul(V0,c("7.136")),mul(V1,c("113.73")))),e2=prod(pow(r,12),V1,c("7.136"));
const eta=[e0,e1,e2],t66=[c("1341561.117932"),c("499394.299284"),c("96546.529672")],E=eta.map((e,i)=>prod(e,pow(r,12),t66[i])),total=E[0]+3n*(E[1]+E[2]);
const fmt=x=>(x/S).toString()+"."+((x%S).toString().padStart(50,"0").slice(0,20));console.log(JSON.stringify({eta:eta.map(fmt),E:E.map(fmt),total:fmt(total)}));