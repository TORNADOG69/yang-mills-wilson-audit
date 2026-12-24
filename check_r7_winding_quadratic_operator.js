
const Q=10n**32n,ce=(a,b)=>(a+b-1n)/b,P=x=>{let[a,b=""]=String(x).split(".");return BigInt(a||"0")*Q+BigInt((b+"0".repeat(32)).slice(0,32))},mp=(a,b)=>ce(a*b,Q),sq=a=>mp(a,a),pw=(a,n)=>{let c=Q;while(n--)c=mp(c,a);return c},lo=(a,n)=>{let c=Q;while(n--)c=c*a/Q;return c},div=(a,b)=>ce(a*Q,b),root=a=>{let l=0n,h=Q;while(h*h<a*Q)h*=2n;while(h-l>1n){let m=(h+l)/2n;if(m*m>=a*Q)h=m;else l=m}return h},A=(b,m)=>{if(!b)throw Error(m)},num=x=>Number(x)/Number(Q);
let ep=root(P(".000587")),r=P(".0145"),h4=P(".000000174"),K=P("1.218"),ku=P("6.95"),kc=P("3.49"),sup=P("16")+2n*K;
A(sq(root(P("5.05"))+16n*ep)<ku,"actual raw slice frame");A(sq(root(P("2.05"))+mp(P("16")+root(P("4.001")),ep))<kc,"actual centered slice frame");
let self=sq(K)+mp(root(34n*ku),r+pw(r,3))+256n*h4;
let share=mp(sq(K),r)+mp(16n*K,sq(r))+2n*mp(128n*root(K),sq(r))+256n*h4;
let disj=16n*(2n*sq(mp(r,K))+16n*mp(K,pw(r,3))+16n*h4);
let cross=2n*(self+4n*share+disj),same=kc+mp(sq(sup),h4)+2n*(mp(kc,r+pw(r,3))+mp(sq(sup),h4))+2n*mp(kc,sq(r))+mp(sq(sup),h4),mean=div(P(".000652"),3n*lo(P(".24019"),8)),raw=cross+same+mean;A(raw<P("28"),"full winding quadratic raw op");
let rh=P(".2402"),rl=P(".24019"),even=BigInt(1408**2)*P("3.3")+3n*BigInt(384**2)*P("2.124"),single=2n*1408n*384n*root(mp(P("3.3"),P("2.124"))),dbl=2n*384n*384n*P("2.124"),L=div(P(".00236"),lo(rl,8)),H=div(P(".0014218"),lo(rl,12));A(root(mp(P("51")+L,P("28")))<P("87"),"PW mixed operator");
let PP=mp(pw(rh,20),sq(root(51n*even)+root(mp(L,H)))),WW=mp(pw(rh,20),84n*even+3n*56n*dbl),PW=mp(pw(rh,20),3n*174n*single);A(PP+WW+PW<P(".001116"),"mixed residual improved");
return {self:num(self),share:num(share),disj:num(disj),cross:num(cross),same:num(same),mean:num(mean),raw:num(raw),PP:num(PP),WW:num(WW),PW:num(PW),total:num(PP+WW+PW)};

