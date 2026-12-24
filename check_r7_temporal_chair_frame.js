
const SCALE=10n**36n,ce=(a,b)=>a/b+(a>0n&&a%b!==0n?1n:0n),fl=(a,b)=>-ce(-a,b),add=(x,y)=>[x[0]+y[0],x[1]+y[1]],sub=(x,y)=>[x[0]-y[1],x[1]-y[0]],mul=(x,y)=>{let p=[x[0]*y[0],x[0]*y[1],x[1]*y[0],x[1]*y[1]];return[fl(p.reduce((a,b)=>a<b?a:b),SCALE),ce(p.reduce((a,b)=>a>b?a:b),SCALE)]},rat=(x,n,d=1)=>{if(n<0)return rat([-x[1],-x[0]],-n,d);return[fl(x[0]*BigInt(n),BigInt(d)),ce(x[1]*BigInt(n),BigInt(d))]},abs=x=>{let a=x[0]<0n?-x[0]:x[0],b=x[1]<0n?-x[1]:x[1];return a>b?a:b},sc=x=>[BigInt(x)*SCALE,BigInt(x)*SCALE],assert=(b,m)=>{if(!b)throw Error(m)},fact=n=>{let x=1n;for(let k=2n;k<=BigInt(n);k++)x*=k;return x};
function I(n){let lo=0n;for(let k=0;k<=24;k++)lo+=SCALE/(2n**BigInt(n+2*k)*fact(k)*fact(n+k));return [lo,lo+25n+ce(2n*SCALE,2n**BigInt(n+50)*fact(25)*fact(n+25))]}
function ratio(a,b){let x=I(a),y=I(b);return[fl(x[0]*SCALE,y[1]),ce(x[1]*SCALE,y[0])]}
let q0=ratio(2,1),AC=[0n,1963n,3943n,5931n,7923n,9917n,11913n],BC=[472n,340n,7684n,20369n,41274n,67792n,102162n];
for(let n=0;n<=6;n++){let q=ratio(n+2,n+1),s=sub(add(sc(n),q),q0),qp=sub(sub(sc(1),rat(q,2*n+3)),mul(q,q)),bn4=add(sub(mul(s,s),sc(n)),qp);if(n===0)s=sc(0);
let au=abs(s)**2n+3n*(BigInt(n)*SCALE)**2n;assert(au*1000000n<=AC[n]**2n*SCALE*SCALE,"A moment "+n);
let c=add(sc(n),q),mm=n%2,diag1=abs(sub(c,sc(mm))),diag2=abs(sub(c,sc(n*n))),dg=diag1>diag2?diag1:diag2,of=BigInt(n*n-mm)*SCALE/2n,cr=BigInt(n)*abs(sub(s,sc(1)));
let bu=abs(bn4)**2n+6n*cr**2n+3n*dg**2n+6n*of**2n;assert(bu*1000000n<=BC[n]**2n*SCALE*SCALE,"B moment "+n)}

const V=16,id=(x,y)=>(x+4)%4+4*((y+4)%4),und=[],adj=Array.from({length:16},()=>[]),inc=Array.from({length:16},()=>[]);
for(let v=0;v<V;v++)for(let[dx,dy]of[[1,0],[0,1]]){let w=id(v%4+dx,(v>>2)+dy),i=und.length;und.push([v,w]);let c=1n<<BigInt(4*i);adj[v].push([w,c]);adj[w].push([v,c]);inc[v].push([i,dx?0:1]);inc[w].push([i,dx?0:1])}
const N=12,C=Array.from({length:N+1},()=>new Set());for(let s=0;s<V;s++)for(let[f,c]of adj[s]){function cl(v,p,d,z){if(v===s&&p!==f&&d>=4)C[d].add(z);if(d===N)return;for(let[w,o]of adj[v])if(w!==p)cl(w,v,d+1,z+o)}cl(f,s,1,c)}
let CS=Array.from({length:N+1},()=>new Set());CS[0].add(0n);for(let l=4;l<=N;l+=2){for(let z of C[l])CS[l].add(z);for(let k=4;k<=l-4;k+=2)for(let z of C[k])for(let q of CS[l-k])CS[l].add(z+q)}
const A=[0n,1963n,3943n,5931n,7923n,9917n,11913n],B=[472n,340n,7684n,20369n,41274n,67792n,102162n];
let pair=[];for(let v=0;v<V;v++)if((v%4+(v>>2))%2===0){let I=inc[v];for(let i=0;i<4;i++)for(let j=i+1;j<4;j++)pair.push([I[i][0],I[j][0],I[i][1]===I[j][1]?0:1,v,I.filter((_,k)=>k!==i&&k!==j).map(x=>x[0])])}
let ans=[];for(let d=4;d<=N;d+=2){let mx=[0n,0n],cnt=0;for(let code of CS[d]){let ns=Array.from({length:32},(_,i)=>Number((code>>BigInt(4*i))&15n));if(ns.some(n=>n>Math.floor(d/3)))continue;cnt++;let a=ns.map(n=>A[n]),b=ns.map(n=>B[n]);let W=pair.reduce((s,[e,f])=>s+a[e]*a[f],0n),sums=[0n,0n];for(let[e,f,t,v,others]of pair){let[g,h]=others,aa=a[e],af=a[f],be=b[e],bf=b[f],rest=a[g]+a[h],p0=aa*af;let dq=be*bf-B[0]*B[0];if(dq<0n)dq=0n;let val=4n*(dq*1000000n+(be*af+bf*aa)*rest*1000n+p0*(W-p0-(aa+af)*rest));if(val<0n)throw Error("negative");sums[t]+=val}for(let i=0;i<2;i++)if(sums[i]>mx[i])mx[i]=sums[i]}let caps={4:[7425n,4622n],6:[9244n,9244n],8:[150270n,80506n],10:[153305n,114585n],12:[826039n,426017n]};for(let i=0;i<2;i++)assert(mx[i]*1000n<=caps[d][i]*10n**12n*BigInt(i===0?16:32),'row sum '+d+','+i);ans.push([d,cnt,...mx.map((x,i)=>Number(x)/1e12/(i===0?16:32))])}
const cap=[[4,7425,4622],[6,9244,9244],[8,150270,80506],[10,153305,114585],[12,826039,426017]]; return {ans,cap};

