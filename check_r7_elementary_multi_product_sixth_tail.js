// Exact outward integer checker for scalar elementary multi-product tail.
const S=10n**80n, c=x=>{let s=String(x),[a,b=""]=s.split(".");return BigInt(a)*S+BigInt((b+"0".repeat(80)).slice(0,80))};
const ceil=(a,b)=>(a+b-1n)/b;
const mul=(a,b)=>ceil(a*b,S), div=(a,b)=>ceil(a*S,b), di=(a,n)=>ceil(a,BigInt(n));
const sq=x=>mul(x,x), pow=(x,n)=>{let a=S;while(n--)a=mul(a,x);return a};
function isqrt(x){if(x===0n)return 0n;let y=1n<<BigInt((x.toString(2).length+1)>>1);for(;;){let z=(y+x/y)>>1n;if(z>=y)return y;y=z}}
const rt=x=>{let t=isqrt(x*S);return t*t===x*S?t:t+1n};
const rt4=x=>rt(rt(x)), max=(...xs)=>xs.reduce((a,b)=>a>b?a:b), sum=xs=>xs.reduce((a,b)=>a+b,0n);
const prod=(...xs)=>xs.reduce(mul,S), fmt=x=>(x/S).toString()+"."+((x%S).toString().padStart(80,"0").slice(0,20));
const r=c(".24025".replace(/^\./,"0.")), rho=pow(r,4), c0=2n*r, n=192, M=c("197"), rp=c("0.0145"), hp=c("0.000023901");
const H={1:c("0.52"),2:c("65"),3:c("920"),4:c("202000")}, K={1:c("0.019613"),2:c("29.1"),3:c("920"),4:c("202000")}, b={1:c("0.000739741"),2:c("30"),3:c("16"),4:c("2600")};
H[5]=mul(M,H[4]);H[6]=prod(M,M,H[4]);K[5]=mul(M,K[4]);b[5]=mul(M,b[4]);b[6]=prod(M,M,b[4]);
const two=(a,d)=>max(mul(K[a],K[d])+prod(rp,rp,H[a],H[d]),mul(b[a],b[d])+2n*prod(rp,K[a],K[d])+prod(rp,rp,H[a],H[d]));
const three=(a,d,e)=>max(prod(K[a],H[d],K[e]),prod(K[a],H[e],K[d]),prod(K[d],H[a],K[e]))+prod(rp,H[a],H[d],H[e]);
const terms=[4n*(b[6]+mul(hp,H[6])),72n*two(5,1),180n*max(prod(c("32"),c("1.88"),c("1.88"),b[4])+prod(rp,rp,H[4],H[2]),mul(b[4],b[2])+2n*prod(rp,K[4],K[2])+prod(rp,rp,H[4],H[2])),120n*two(3,3),360n*three(4,1,1),1440n*three(3,2,1),360n*three(2,2,2),480n*prod(H[3],H[1],H[1],H[1]),1080n*prod(H[2],H[2],H[1],H[1])];
const M6tem=sum(terms), M6P=mul(M6tem,pow(c("1.5"),6)), M6=c("7520000000");
if(M6P>=M6)throw Error("sixth moment");
const A=c("1182"), E=[0n,c("0.00236"),c("0.00000665"),di(mul(pow(r,24),M6),36)], W=prod(pow(r,8),A,A);
for(let k=4;k<=n;k++)E[k]=di(mul(E[k-1],W),k*k);
const p=prod(rho,c0,c0), z=Array(n+1).fill(0n);
for(let k=1;k<=n;k++){let bmk=S;for(let m=k;m<=n;m++){if(m>=3)z[m]+=mul(rt(bmk),rt4(E[k]));if(m<n){let t=m-k;bmk=di(mul(bmk,p)*BigInt(m+1)*BigInt(n-m),(t+1)*(t+1))}}}
const total=sum(z.slice(3).map(sq)), tail=sq(total), triple=pow(z[3],4);
if(tail>=c("0.0006")||triple>=c("0.00009"))throw Error("tail bound");
const gamma=prod(pow(r,8),pow(c0,4)), Lnew=mul(gamma, BigInt((n-2)*(n-3)/2)*rt(E[1])+BigInt((n-2)*n)*c("0.005045"));
const A2=3n*BigInt(n-2)*p, tripleRef=pow(rt4(E[3])+rt(mul(A2,rt(E[2])))+rt(Lnew),4);
if(tripleRef>=c("0.000045"))throw Error("refined triple");
console.log(JSON.stringify({M6tem:fmt(M6tem),M6P:fmt(M6P),E3res:fmt(E[3]),triple:fmt(triple),tripleRef:fmt(tripleRef),allTail:fmt(tail),sumHS:fmt(total)}));

