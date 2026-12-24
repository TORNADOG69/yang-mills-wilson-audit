
const Q=10n**32n,ce=(a,b)=>(a+b-1n)/b,P=x=>{let[a,b=""]=String(x).split(".");return BigInt(a||"0")*Q+BigInt((b+"0".repeat(32)).slice(0,32))},mp=(a,b)=>ce(a*b,Q),sq=a=>mp(a,a),pw=(a,n)=>{let c=Q;while(n--)c=mp(c,a);return c},lo=(a,n)=>{let c=Q;while(n--)c=c*a/Q;return c},div=(a,b)=>ce(a*Q,b),root=a=>{let l=0n,h=Q;while(h*h<a*Q)h*=2n;while(h-l>1n){let m=(l+h)/2n;if(m*m>=a*Q)h=m;else l=m}return h},A=(b,m)=>{if(!b)throw Error(m)},num=x=>Number(x)/Number(Q);
let r=P(".2402"),rl=P(".24019"),rho=P(".0145"),h2=P(".000824"),h3=P(".00001195"),h4=P(".000000174"),b0=P(".886904");
let lowD4=mp(12n*lo(rl,8),sq(4n*(sq(P("1.846")))-P("4.26"))); // lower only need subtract, ensure floor
lowD4=12n*lo(rl,8)*(4n*(P("1.846")**2n/Q)-P("4.26"))**2n/Q/Q; // 24*4*(4/32)=12
let tail=P(".0127673")-lowD4+ce(mp(sq(P("3.40855")),P(".005695")),32n),den=P(".999706")-mp(P("7.14"),root(P(".001086")));
let Kcond=b0+div(mp(root(P(".0117077")),P("3.282"))+mp(root(tail),P("7.14")),den);A(Kcond<P("1.88"),"conditional score op");
let vac=P("1.574")+mp(P(".01336"),P("27.3"))+52n*(mp(pw(r,8),P("199"))+mp(pw(r,10),P("280"))+mp(pw(r,12),P("1406")))+25n*P(".0047123");
let gD=mp(sq(P("5.775")),P(".003172")+P(".001613")+P(".15542")+P(".017886"));A(gD<P("6"),"D HS sum");
let HS=root(P("202000"))+2n*mp(mp(b0,root(P("32"))),root(P("65")))+32n*mp(sq(b0),root(Q+h2))+2n*mp(root(P("1.476")),root(P("6")))+mp(P("1.476"),root(Q+h2));A(vac+mp(HS,h3)<P("2.20"),"centered-vac same bond");
let Dh=sq(root(P("6"))+mp(root(P("1.476")),root(Q+h2))),same=P("2.20")+2n*(P("1.476")+mp(Dh,h2))+2n*mp(rho,P("1.476"))+mp(sq(rho),Dh);
let M0=b0+root(P("1.476")),crossSelf=sq(P("1.88"))+mp(rho,sq(M0))+mp(sq(rho),P("65")),share1=mp(root(P("65")),P(".019613")),share2=mp(mp(M0,root(P(".52"))),root(P(".019613"))),thermal=mp(mp(rho,root(P("65"))),P(".52")),share=(share1>share2?share1:share2)+thermal;
let cross=2n*(crossSelf+4n*share+sq(P(".52"))),op=sq(root(same+cross)+2n*mp(mp(root(P("128")),P(".004808")),root(P("1.011"))));A(op<P("17"),"temporal actual centered pair op");
let even=BigInt(1408**2)*P("3.3")+3n*BigInt(384**2)*P("2.124"),single=2n*1408n*384n*root(mp(P("3.3"),P("2.124"))),dbl=2n*384n*384n*P("2.124"),L=div(P(".00236"),lo(rl,8)),H=div(P(".0014218"),lo(rl,12)); // neutral6 .00016+.00108+2*.0000369=.0013138, charged .000108
let PP=mp(pw(r,20),sq(root(51n*even)+root(mp(L,H)))),WW=mp(pw(r,20),168n*even+3n*112n*dbl),PW=mp(pw(r,20),3n*332n*single);A(PP+WW+PW<P(".001971"),"mixed residual total");
let neutral4=P("2")+9n*sq(P(".341953"))+5n*sq(P(".051717"))+16n*mp(P(".367"),sq(P(".145119")))+mp(P(".107"),sq(P(".367")));A(neutral4<P("3.3"),"neutral fourth");let charged4=P("2")+9n*pw(P(".341953"),4)+5n*pw(P(".051717"),4);A(charged4<P("2.124"),"charged fourth");
let PWop=sq(root(root(div(P(".00000321"),lo(rl,16))))+mp(mp(root(P("192")),P(".004808")),root(root(div(P(".000652"),3n*lo(rl,8))))));A(PWop<P("166"),"PW shifted op");
return {Kcond:num(Kcond),same:num(same),cross:num(cross),op:num(op),PP:num(PP),WW:num(WW),PW:num(PW),total:num(PP+WW+PW)};

