const S=10n**30n,ce=(a,b)=>(a+b-1n)/b,P=x=>{let[a,b=""]=String(x).split(".");return BigInt(a||"0")*S+BigInt((b+"0".repeat(30)).slice(0,30))},mp=(a,b)=>ce(a*b,S),sq=a=>mp(a,a),pw=(a,n)=>{let p=S;while(n--)p=mp(p,a);return p},rt=a=>{let l=0n,h=S;while(h*h<a*S)h*=2n;while(h-l>1n){let m=(l+h)/2n;if(m*m>=a*S)h=m;else l=m}return h},div=(a,b)=>ce(a*S,b),A=(b,m)=>{if(!b)throw Error(m)},num=x=>Number(x)/Number(S);
let r=P(".2402"),ep=rt(P(".000587")),den=S-P(".000587"),h3=P(".00001195"),h4=P(".000000174"),tiny=P(".000001"),m2=sq(P("5.775")),common=2n*P(".000587");
let R=div(2n*sq(r)+tiny+2n*mp(ep,rt(P("1.351")+16n*h4))+common,den)+4n*h4;
let H=div(2n*mp(r,r+tiny)+mp(mp(pw(r,3),2n*r+tiny),S+sq(r)+tiny)+2n*mp(m2,pw(r,5))+mp(ep,P(".604"))+common,den)+2n*(h3+h4);
let T=div(mp(sq(r),4n*r+3n*tiny)+24n*mp(pw(r,4),r+tiny)+2n*mp(m2,pw(r,6))+mp(ep,P(".504"))+common,den)+2n*(h3+h4);
A(R<P(".174")&&H<P(".192")&&T<P(".102"),"mean caps");
let M=384n*sq(P(".174"))+768n*sq(P(".192"))+256n*sq(P(".102"));A(M<P("42.61"),"mean square sum");return {R:num(R),H:num(H),S:num(T),M:num(M)};
