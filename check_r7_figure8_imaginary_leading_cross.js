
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
let totals=[0n,0n,0n],degree4=[0n,0n,0n];
for(let d=4;d<=N;d+=2)for(let code of CS[d]){let ns=[],ar=[],w=SCALE;for(let i=0;i<32;i++){let n=Number((code>>BigInt(4*i))&15n);if(n){ns.push(n);ar.push([n,i]);w=ce(w*ce(RR[n][1]*RR[n][1],SCALE),SCALE)}}if(ns.some(n=>n>6))throw Error("label too high");ar.sort((x,y)=>y[0]-x[0]);let p=Array.from({length:16},(_,i)=>i);function rt(v){while(p[v]!==v){p[v]=p[p[v]];v=p[v]}return v}for(let[n,i]of ar){let[u,v]=und[i],U=rt(u),V=rt(v);if(U===V)w*=BigInt((n+1)**2);else p[U]=V}
let first=ns.reduce((s,n)=>s+F[n],0n),distinct=0n,rep=ns.reduce((s,n)=>s+Rep[n],0n);for(let i=0;i<ns.length;i++)for(let j=0;j<ns.length;j++)if(i!==j)distinct+=ce(F[ns[i]]*F[ns[j]],SCALE);
let v=[ce(w*first,SCALE),ce(w*distinct,SCALE),ce(w*rep,SCALE)];for(let i=0;i<3;i++){totals[i]+=v[i];if(d===4)degree4[i]+=v[i]}
}

const P=x=>{let [a,b=""]=String(x).split(".");return BigInt(a||"0")*SCALE+BigInt((b+"0".repeat(36)).slice(0,36))};
assert(totals[0]<P(".01491"),"S first");assert(totals[1]<P(".15542"),"S distinct");assert(totals[2]<P(".000314"),"S repeated imag");
assert(degree4[0]>P(".01450"),"D4 cap replay check only");
for(let n=1;n<=10;n++) assert(12n*BigInt(n)**4n*25n**BigInt(2*n)<138n*12n**BigInt(2*n)*fact(n+1)**2n,"high mixed factor "+n);
assert(25n**2n*11n**4n<12n**2n*10n**4n*12n**2n,"decreasing n>=10");
const Q=SCALE,mp=(a,b)=>ce(a*b,Q),sq=a=>mp(a,a),pow=(a,n)=>{let b=Q;while(n--)b=mp(b,a);return b},div=(a,b)=>ce(a*Q,b),root=a=>{let L=0n,R=Q;while(R*R<a*Q)R*=2n;while(R-L>1n){let m=(L+R)/2n;if(m*m>=a*Q)R=m;else L=m}return R};
const r=P(".2402"),rl=P(".24019"),qNorm=P("7.14"),mNorm=P("5.775"),diag=P(".001086"),den=P(".999706")-mp(qNorm,root(diag)),z=P("1.000002");
let Sscore=P(".01491")+224n*P(".000001857"),SI=div(3n*Sscore,sq(P("1.75"))),hh=ce(mp(sq(mNorm),SI),32n);
assert(hh<P(".01565"),"V HS");
let eps=mp(mp(mNorm,qNorm),root(diag));assert(eps<P("1.359"),"q error");
let s4=1152n*pow(r,8),S4lo=384n*fl(fl(P("1.846")**2n,Q)*(()=>{let b=Q;for(let i=0;i<8;i++)b=fl(b*rl,Q);return b})(),Q),tail=div(3n*(Sscore-S4lo),sq(P("1.75")));
let bb=ce(mp(z,sq(mp(root(s4),P("3.282"))+mp(root(tail),qNorm))),32n);assert(bb<P(".01035"),"V ground");
let mm=div(mp(qNorm,root(ce(SI,32n))),den);assert(mm<P(".203"),"uniform conditional mean");
let mix=div(3n*(P(".15542")+P(".017886")),sq(P("1.75")))+P(".000314")+32n*138n*P(".000001857"),mv=ce(mp(sq(mNorm),mix),32n);assert(mv<P(".1861"),"mixed HS");
let coeff=P("2.31"),hv=P(".01565"),b=P(".01035"),M=P(".1861"),rho=P(".0145"),h2=P(".000824"),h3=P(".00001195"),h4=P(".000000174"),delta=P(".004808"),K=P("1.421");
let dOp=mp(coeff,hv),dG=mp(coeff,root(mp(hv,b))),dMu=mp(coeff,b),df=dOp+mp(dMu,root(Q+h4)),dtr=dOp+mp(dMu,Q+h2),muF=dMu+mp(dOp,h2),dtmu=mp(dOp+dMu,h2),gOp=P("2.48581"),gHS=root(P(".52"))+mp(mp(root(32n*Q),P(".00481")),root(Q+h2)),gm=mp(gOp,h3);
let fIn=mp(coeff,root(mp(b,M)))+mp(mp(coeff,h2),root(mp(hv,M)))+mp(mp(muF,root(32n*Q)),delta);
let fOut=mp(root(P(".019613")),dG)+mp(mp(rho,df),gHS)+mp(mp(dtmu,root(32n*Q)),gm);
let fCentral=mp(coeff,root(mp(mp(K,sq(P(".203"))),b)))+4n*mp(mp(dOp,gOp),h2)+4n*mp(mp(dtmu,gOp),h4);
let fEnd=mp(root(K),dG)+4n*mp(mp(dOp+dMu,gOp),h2)+4n*mp(mp(dtmu,gOp),h4);
let fOpp=2n*mp(mp(rho,root(K)),dG)+4n*mp(mp(sq(rho),dtr),gOp)+4n*mp(mp(dtmu,gOp),h4);
let total=2n*sq(fIn)+2n*sq(fOut)+sq(fCentral)+2n*sq(fEnd)+sq(fOpp),E=1920n*mp(pow(r,12),total);
assert(E<P(".0000019"),"figure8 leading cross");
return {low:totals.map(x=>Number(x)/Number(SCALE)),h:Number(hh)/Number(Q),b:Number(bb)/Number(Q),m:Number(mm)/Number(Q),mixed:Number(mv)/Number(Q),E:Number(E)/Number(Q)};


