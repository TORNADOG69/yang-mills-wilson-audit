
const S=10n**30n,ce=(a,b)=>(a+b-1n)/b,P=x=>{let[a,b=""]=String(x).split(".");return BigInt(a||"0")*S+BigInt((b+"0".repeat(30)).slice(0,30))},mp=(a,b)=>ce(a*b,S),sq=a=>mp(a,a),A=(b,m)=>{if(!b)throw Error(m)},num=x=>Number(x)/Number(S);
let r=P(".0145"),h2=P(".000824"),h3=P(".00001195"),h4=P(".000000174");
function thin(N,v,same){let end=BigInt(N)*sq(v),thermal=BigInt(N)*16n*(h2+sq(h3)),adj=end+thermal,opp=2n*mp(r,end)+thermal;return {whole:same+2n*adj+opp,adj,opp}}
let chair=thin(96,P(".212"),P("5.298")),skew=thin(64,P(".252"),P("6.745")),neutral=3n*chair.whole+skew.whole;A(neutral<P("71.12"),"neutral linear frame");
let Ks=P("3.464"),Kv=P("3.462"),therm=48n*4n*h4,adj=mp(Kv,r+mp(sq(r),r))+therm,opp=2n*mp(Kv,sq(r))+therm,charged=2n*(Ks+2n*adj+opp);A(charged<P("7.136"),"charged linear frame");
return {chair:num(chair.whole),skew:num(skew.whole),neutral:num(neutral),charged:num(charged)};

