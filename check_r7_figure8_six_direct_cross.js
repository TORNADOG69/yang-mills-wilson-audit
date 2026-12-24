
const SCALE=10n**36n,ce=(a,b)=>a/b+(a>0n&&a%b!==0n?1n:0n),fl=(a,b)=>-ce(-a,b),add=(x,y)=>[x[0]+y[0],x[1]+y[1]],sub=(x,y)=>[x[0]-y[1],x[1]-y[0]],mul=(x,y)=>{let p=[x[0]*y[0],x[0]*y[1],x[1]*y[0],x[1]*y[1]];return[fl(p.reduce((a,b)=>a<b?a:b),SCALE),ce(p.reduce((a,b)=>a>b?a:b),SCALE)]},rat=(x,n,d=1)=>{if(n<0)return rat([-x[1],-x[0]],-n,d);return[fl(x[0]*BigInt(n),BigInt(d)),ce(x[1]*BigInt(n),BigInt(d))]},abs=x=>{let a=x[0]<0n?-x[0]:x[0],b=x[1]<0n?-x[1]:x[1];return a>b?a:b},sc=x=>[BigInt(x)*SCALE,BigInt(x)*SCALE],assert=(b,m)=>{if(!b)throw Error(m)},fact=n=>{let x=1n;for(let k=2n;k<=BigInt(n);k++)x*=k;return x};
function I(n){let lo=0n;for(let k=0;k<=24;k++)lo+=SCALE/(2n**BigInt(n+2*k)*fact(k)*fact(n+k));return [lo,lo+25n+ce(2n*SCALE,2n**BigInt(n+50)*fact(25)*fact(n+25))]}
function ratio(a,b){let x=I(a),y=I(b);return[fl(x[0]*SCALE,y[1]),ce(x[1]*SCALE,y[0])]}
const V=16,id=(x,y)=>(x+4)%4+4*((y+4)%4),und=[],adj=Array.from({length:16},()=>[]),inc=Array.from({length:16},()=>[]);
for(let v=0;v<V;v++)for(let[dx,dy]of[[1,0],[0,1]]){let w=id(v%4+dx,(v>>2)+dy),i=und.length;und.push([v,w]);let c=1n<<BigInt(4*i);adj[v].push([w,c]);adj[w].push([v,c]);inc[v].push([i,dx?0:1]);inc[w].push([i,dx?0:1])}
const N=12,C=Array.from({length:N+1},()=>new Set());for(let s=0;s<V;s++)for(let[f,c]of adj[s]){function cl(v,p,d,z){if(v===s&&p!==f&&d>=4)C[d].add(z);if(d===N)return;for(let[w,o]of adj[v])if(w!==p)cl(w,v,d+1,z+o)}cl(f,s,1,c)}
let CS=Array.from({length:N+1},()=>new Set());CS[0].add(0n);for(let l=4;l<=N;l+=2){for(let z of C[l])CS[l].add(z);for(let k=4;k<=l-4;k+=2)for(let z of C[k])for(let q of CS[l-k])CS[l].add(z+q)}

let RR=[];for(let n=0;n<=6;n++)RR.push(ratio(n+1,1));
let F=[],Rep=[];let q0=ratio(2,1);
for(let n=0;n<=6;n++){let q=ratio(n+2,n+1),s=sub(add(sc(n),q),q0),u=abs(rat(s,2));if(n===0)u=0n;F[n]=ce(u*u,SCALE);let w=abs(sub(s,sc(1)));Rep[n]=ce(12n*BigInt(n*n)*w*w,SCALE)}
let totals=[0n,0n,0n,0n],degree4=[0n,0n,0n,0n];
for(let d=4;d<=N;d+=2)for(let code of CS[d]){let ns=[],ar=[],w=SCALE;for(let i=0;i<32;i++){let n=Number((code>>BigInt(4*i))&15n);if(n){ns.push(n);ar.push([n,i]);w=ce(w*ce(RR[n][1]*RR[n][1],SCALE),SCALE)}}if(ns.some(n=>n>6))throw Error("label too high");ar.sort((x,y)=>y[0]-x[0]);let p=Array.from({length:16},(_,i)=>i);function rt(v){while(p[v]!==v){p[v]=p[p[v]];v=p[v]}return v}for(let[n,i]of ar){let[u,v]=und[i],U=rt(u),V=rt(v);if(U===V)w*=BigInt((n+1)**2);else p[U]=V}
let first=ns.reduce((s,n)=>s+F[n],0n),distinct=0n,rep=ns.reduce((s,n)=>s+Rep[n],0n);for(let i=0;i<ns.length;i++)for(let j=0;j<ns.length;j++)if(i!==j)distinct+=ce(F[ns[i]]*F[ns[j]],SCALE);
let v=[ce(w*first,SCALE),ce(w*distinct,SCALE),ce(w*rep,SCALE),w*BigInt(ns.reduce((s,n)=>s+n**4,0))];for(let i=0;i<4;i++){totals[i]+=v[i];if(d===4)degree4[i]+=v[i]}
}


const P=x=>{let[a,b=""]=String(x).split(".");return BigInt(a||"0")*SCALE+BigInt((b+"0".repeat(36)).slice(0,36))},Q=SCALE,mp=(a,b)=>ce(a*b,Q),sq=a=>mp(a,a),pow=(a,n)=>{let b=Q;while(n--)b=mp(b,a);return b},loPow=(a,n)=>{let b=Q;while(n--)b=fl(b*a,Q);return b},div=(a,b)=>ce(a*Q,b),root=a=>{let l=0n,h=Q;while(h*h<a*Q)h*=2n;while(h-l>1n){let m=(l+h)/2n;if(m*m>=a*Q)h=m;else l=m}return h};
assert(totals[3]<P(".004375367"),"low fourth derivative");
for(let n=1;n<=10;n++)assert(BigInt(n)**4n*25n**BigInt(2*n)<12n*12n**BigInt(2*n)*fact(n+1)**2n,"high n^4 weight");
assert(25n**2n*11n**4n<12n**2n*10n**4n*12n**2n,"tail decreasing");
let rhi=P(".2402"),rlo=P(".24019"),sScore=P(".01491")+224n*P(".000001857"),den=P(".999706")-mp(P("7.14"),root(P(".001086")));
let sTail=sScore-384n*fl(fl(P("1.846")**2n,Q)*loPow(rlo,8),Q),nTail=P(".004375367")+32n*12n*P(".000001857")-384n*loPow(rlo,8);
let score=div(mp(root(ce(P(".014501"),32n)),P("3.282"))+mp(root(ce(sTail,32n)),P("7.14")),den);
let second=div(mp(root(ce(384n*pow(rhi,8),32n)),P("3.282"))+mp(root(ce(nTail,32n)),P("7.14")),den);
assert(P(".2402")+ce(score,2n)+second<P(".408"),"conditional directional second");
let Cc=P("2.31"),H=P(".01565"),b=P(".01035"),rho=P(".0145"),h2=P(".000824"),h3=P(".00001195"),h4=P(".000000174"),dOp=mp(Cc,H),dG=mp(Cc,root(mp(H,b))),dMu=mp(Cc,b),dtr=dOp+mp(dMu,Q+h2),dtmu=mp(dOp+dMu,h2),NH=288n,Kbond=P("25.56"),Kslice=P("19.02"),Ns=32n;
assert(P("5.298")+P("20.211")+NH*12n*(h3+h4)<Kbond,"bond vacuum frame op");
let sliceHS=root(div(P(".00016"),12n*loPow(rlo,12)));assert(sliceHS+Ns*12n*h4<Kslice,"slice vacuum frame");
let sumN=96n*sq(P(".212"))+64n*(sq(P(".410"))+sq(P(".194"))+sq(P(".252")));
let hIn=root(mp(mp(mp(Kbond,sq(Cc)),P(".408")),b))+mp(mp(root(NH*Q),4n*(mp(Cc,root(H))+dMu)),h2)+mp(mp(mp(root(NH*Q),dtmu),4n*Q),h3);
let hOut=mp(root(sumN),dG)+mp(mp(mp(root(NH*Q),rho),dtr),4n*Q)+mp(mp(mp(root(NH*Q),dtmu),4n*Q),h3);
let hC=mp(Cc,root(mp(mp(Kslice,sq(P(".203"))),b)))+mp(mp(root(Ns*Q),4n*(dOp+dMu)),h2)+mp(mp(root(Ns*Q),4n*dtmu),h4);
let hEnd=mp(root(Kslice),dG)+mp(mp(root(Ns*Q),4n*(dOp+dMu)),h2)+mp(mp(root(Ns*Q),4n*dtmu),h4);
let hOpp=2n*mp(mp(rho,root(Kslice)),dG)+mp(mp(mp(root(Ns*Q),sq(rho)),dtr),4n*Q)+mp(mp(root(Ns*Q),4n*dtmu),h4);
let sum=2n*sq(hIn)+2n*sq(hOut)+sq(hC)+2n*sq(hEnd)+sq(hOpp),thin=1920n*mp(pow(rhi,14),sum),E=thin+P(".0000271"),EO=E+root(mp(P(".000016571"),P(".000003")));
assert(E<P(".00003266"),"F six cross");assert(EO<P(".0000405"),"F other cross");
return {score:Number(score)/Number(Q),second:Number(second)/Number(Q),thin:Number(thin)/Number(Q),E:Number(E)/Number(Q),EO:Number(EO)/Number(Q)};

