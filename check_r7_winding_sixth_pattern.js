
const S=10n**30n,ce=(a,b)=>(a+b-1n)/b,P=x=>{let[a,b=""]=String(x).split(".");return BigInt(a||"0")*S+BigInt((b+"0".repeat(30)).slice(0,30))},mp=(a,b)=>ce(a*b,S),sq=a=>mp(a,a),pw=(a,n)=>{let p=S;while(n--)p=mp(p,a);return p},rt=a=>{let l=0n,h=S;while(h*h<a*S)h*=2n;while(h-l>1n){let m=(h+l)/2n;if(m*m>=a*S)h=m;else l=m}return h},min=(a,b)=>a<b?a:b,A=(b,m)=>{if(!b)throw Error(m)},num=x=>Number(x)/Number(S),fac=n=>{let a=1;for(let i=2;i<=n;i++)a*=i;return a};

let rho=P(".0145"),h4=P(".0000003481"),b2=P("6.51"),b4=P("256"),b6=P("30700");A(sq(rt(P("1200"))+mp(P("4096"),P(".0343")))<b6,"vacuum winding sixth");
let C={1:{op:P("16"),k:rt(b2),b:0n},2:{op:P("256"),k:rt(b4),b:b2},3:{op:P("4096"),k:rt(b6),b:0n},4:{op:P("65536"),k:16n*rt(b6),b:b4},5:{op:P("1048576"),k:256n*rt(b6),b:0n},6:{op:P("16777216"),k:0n,b:b6}};
function pat(ms){let inds=ms.map((x,i)=>x?i:-1).filter(i=>i>=0),A1=inds.map(i=>C[ms[i]]),N=A1.length,gaps=inds.map((i,j)=>(inds[(j+1)%N]-i+4)%4);if(N===1)gaps[0]=4;let pos=gaps.map((x,i)=>x?i:-1).filter(i=>i>=0),sum=0n;
for(let mask=0;mask<1<<pos.length;mask++){let ps=pos.filter((_,i)=>mask>>i&1);if(!ps.length){sum+=mp(A1.reduce((s,a)=>mp(s,a.op),S),h4);continue}
 let term=S;for(let j=0;j<ps.length;j++){let a=(ps[j]+1)%N,b=ps[(j+1)%ps.length],ar=[a],i=a;while(i!==b){i=(i+1)%N;ar.push(i)}let f;if(ar.length===1)f=A1[a].b;else{f=mp(A1[a].k,A1[b].k);for(let j=1;j<ar.length-1;j++)f=mp(f,A1[ar[j]].op);f=mp(f,pw(rho,ar.slice(0,-1).reduce((s,j)=>s+gaps[j],0)))}term=mp(term,f)}sum+=term
}return sum}
let total=0n,by={};for(let a=0;a<=6;a++)for(let b=0;b<=6-a;b++)for(let c=0;c<=6-a-b;c++){let d=6-a-b-c,m=[a,b,c,d],mul=BigInt(fac(6)/(fac(a)*fac(b)*fac(c)*fac(d))),x=mul*pat(m),k=m.filter(Boolean).sort((a,b)=>b-a).join("");total+=x;by[k]=(by[k]||0n)+x}
A(total<P('874000'),'winding axis sixth');return {total:num(total),by:Object.fromEntries(Object.entries(by).map(([k,v])=>[k,num(v)]))};

