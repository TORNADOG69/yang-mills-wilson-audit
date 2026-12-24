// Direct low known vs actual S10 cross from odd mixed replica overlaps, exact outward arithmetic.
const Q=10n**30n,ce=(a,b)=>(a+b-1n)/b,mul=(a,b)=>ce(a*b,Q),min=(...x)=>x.reduce((a,b)=>a<b?a:b);
const P=x=>{let [a,b=""]=String(x).split(".");return BigInt(a||0)*Q+BigInt((b+"0".repeat(30)).slice(0,30))};
function rt(x){let l=0n,h=Q;while(h*h<x*Q)h*=2n;while(h-l>1n){const m=(h+l)/2n;if(m*m>=x*Q)h=m;else l=m}return h}
const geo=(x,y)=>rt(mul(x,y)),pow=(x,n)=>{let y=Q;while(n--)y=mul(y,x);return y},powlo=(x,n)=>{let y=Q;while(n--)y=y*x/Q;return y};
const r=P(".2402"),rl=P(".24019372"),d=P(".004808"),mP=P(".485208"),ds=192n*mul(d,d),sup=192n*mul(d,2n*Q+mP),vm=mul(P("1.517"),ds);
const M4=pow(rt(rt(P("216250")))+2n*rt(rt(mul(mul(sup,sup),vm)))+ds,4),W4=P("3134"),H2=ce(P(".0013138")*Q,powlo(rl,12)),C2=ce(P(".000036")*Q,powlo(rl,12)),term=mul(rt(geo(M4,W4)),rt(C2));
const mA=192n*mul(mP,mP),mB=P("42.61");
for(let s=0;s<2;s++){let EK=P(s?".001029":".010478"),etaK=P(s?".033":".048607"),l=s?ce(P(".000652"),3n):P(".00236"),h=P(s?".000036":".0013138"),R=P(s?".000226115":".001732976"),q=P(s?".000184787":".000518309"),lh=P(s?".000021667":".0004942");
let LQ=mul(pow(r,14),s?term+geo(W4,H2):geo(M4,H2)+3n*term);
const cKQ=min(geo(EK,q),LQ+geo(h,q)+geo(R,q)),cKL=min(geo(EK,l),l+lh+geo(R,l)),cKH=min(geo(EK,h),h+lh+geo(R,h)),ca=mul(mul(pow(r,6),mB),cKL),cb=mul(mul(pow(r,4),mA),cKH);
let qa=min(geo(cKQ,ca),mul(rt(EK),P(s?".000592617":".001492753"))),qb=min(geo(cKQ,cb),mul(rt(EK),P(s?".000554274":".003637098")));
let ab=s?0n:min(geo(ca,cb),mul(mul(etaK,pow(r,10)),geo(P("68.572"),P("3030.424"))));
let cZ=cKQ+ca+cb+2n*(qa+qb+ab),I=s?ce(P(".000000274"),3n):P(".000001262"),th=s?ce(P(".000021685"),3n):P(".000060996");
let all=cZ+ce(geo(EK,I),3n)+geo(EK,th);
if(all>=P(s?".000508702":".004464"))throw Error("cap");console.log(s,"LQ",Number(LQ)/Number(Q),"KZ",Number(cZ)/Number(Q),"KxS10",Number(all)/Number(Q),String(all),"PASS");
}
