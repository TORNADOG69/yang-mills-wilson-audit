
const S=10n**36n,ce=(a,b)=>(a+b-1n)/b,P=x=>{let[a,b=""]=String(x).split(".");return BigInt(a||"0")*S+BigInt((b+"0".repeat(36)).slice(0,36))},mp=(a,b)=>ce(a*b,S),sq=a=>mp(a,a),root=a=>{let l=0n,h=S;while(h*h<a*S)h*=2n;while(h-l>1n){let m=(l+h)/2n;if(m*m>=a*S)h=m;else l=m}return h},A=(b,m)=>{if(!b)throw Error(m)},num=x=>Number(x)/Number(S);
let EF=P(".000016571"),EQ=P(".00000665"),EO=P(".001443"),ELF=P(".0000019"),WW=P(".000000867"),baseN=P(".007770"),baseAll=P(".008681")+3n*(P(".000256598")+P(".000022417")+P(".000002189")),single=P(".000618167"),dbl=P(".000003189"),X0=P(".000155196914"),X1=ce(P(".000155792897"),3n),X2=ce(P(".000003838606"),3n),X=X0+3n*(X1+X2),threshold=P(".01470");
function go(FO,tag){let FP=sq(root(mp(P(".293469"),ELF))+root(root(mp(EF,EQ)))+root(mp(P(".013076"),FO))),CF=ELF+FO+FP,afterF=baseN+EF+2n*CF,inc=EF+2n*CF+WW+2n*root(mp(afterF,WW)),known=baseAll+inc,capN=baseN+inc,A0=known-3n*(single+dbl);
 A(A0<=capN,"neutral cap"); A(X0*single<=X1*A0&&X0*dbl<=X2*A0,"saturated water fill");
 let cross=root(mp(A0,X0))+3n*(root(mp(single,X1))+root(mp(dbl,X2))),union=known+X+2n*cross;
 let tail=tag===0?P(".00001612"):P(".00002714");
 A(sq(root(union)+root(tail))<threshold,"remaining arbitrary tail");
 return Object.fromEntries(Object.entries({FO,FP,CF,inc,known,capN,A0,cross,union,tail}).map(([k,v])=>[k,num(v)]));}
return {leadingOnly:go(root(mp(EF,EO)),0),withSixCandidate:go(P(".0000405"),1)};

