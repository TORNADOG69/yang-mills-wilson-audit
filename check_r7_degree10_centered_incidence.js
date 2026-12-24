
const S=10n**30n,ce=(a,b)=>(a+b-1n)/b,P=x=>{let[a,b=""]=String(x).split(".");return BigInt(a||"0")*S+BigInt((b+"0".repeat(30)).slice(0,30))},mp=(a,b)=>ce(a*b,S),sq=a=>mp(a,a),pw=(a,n)=>{let p=S;while(n--)p=mp(p,a);return p},rt=a=>{let l=0n,h=S;while(h*h<a*S)h*=2n;while(h-l>1n){let m=(l+h)/2n;if(m*m>=a*S)h=m;else l=m}return h},A=(b,m)=>{if(!b)throw Error(m)},num=x=>Number(x)/Number(S);
let r=P(".2402"),ep=rt(P(".000587")),h3=P(".00001195"),h4=P(".000000174"),p=P(".485208"),R=P(".214"),H=P(".367"),T=P(".297");
A(2n*r+P(".004808")<=p,"mean P");
A(2n*sq(r)+P(".000001")+4n*ep+4n*h4<R,"mean rectangle");
A(2n*mp(r,r+P(".000001"))+2n*mp(pw(r,3),S+sq(r)+P(".000001"))+P(".125")+4n*ep+2n*(h3+h4)<H,"mean chair");
A(mp(sq(r),4n*r+P(".000003"))+P(".144")+4n*ep+2n*(h3+h4)<T,"mean skew");
let d6=147n*mp(sq(p),pw(r,4)),d4p=mp(pw(r,6),292n*sq(R)+584n*sq(H)+192n*sq(T)),d4w=mp(pw(r,6),296n*sq(R)+592n*sq(H)+192n*sq(T)),row=mp(mp(pw(r,5),p),292n*R+584n*H+192n*T),col=mp(mp(pw(r,5),p),146n*H),cross=rt(mp(row,col));
A(d6<P(".115204")&&d4p<P(".020929")&&d4w<P(".021171"),"diagonal caps");
A(row<P(".129519")&&col<P(".020788")&&cross<P(".051889"),"cross caps");
let aa=P(".115204"),bb=P(".020929"),cc=P(".051889"),joint=ce(aa+bb+rt(sq(aa-bb)+4n*sq(cc)),2n);A(joint<P(".138171"),"joint cap");
return {d6:num(d6),d4p:num(d4p),d4w:num(d4w),cross:num(cross),joint:num(joint)};

