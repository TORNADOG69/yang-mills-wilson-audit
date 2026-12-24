
const xyz=v=>[v%4,(v>>2)%4,v>>4],id=(x,y,z)=>((x+4)%4)+4*((y+4)%4)+16*((z+4)%4),key=(a,b)=>Math.min(a,b)*64+Math.max(a,b),E=[],adj=Array.from({length:64},()=>[]),Eid=new Map;
for(let v=0;v<64;v++)for(let a=0;a<3;a++){let p=xyz(v);p[a]++;let w=id(...p),i=E.length,c=1n<<BigInt(4*i);E.push([v,w,a]);Eid.set(key(v,w),i);adj[v].push([w,i,c]);adj[w].push([v,i,c])}


const Q=10n**24n,ce=(a,b)=>(a+b-1n)/b,cp=s=>{let[a,b=""]=String(s).split(".");return BigInt(a||0)*Q+BigInt(b.padEnd(24,"0"))},cm=(a,b)=>ce(a*b,Q),pow=(a,n)=>{let z=Q;while(n--)z=cm(z,a);return z},R=[0n,cp(".2402"),cp(".039226")],D=[0n,cp(".577"),cp(".275")].map(x=>cm(x,x));
const pop=x=>{let n=0;while(x){x&=x-1;n++}return n},bm=e=>1n<<BigInt(e),assert=(x,m)=>{if(!x)throw Error(m)};
const perms=[[0,1,2],[0,2,1],[1,0,2],[1,2,0],[2,0,1],[2,1,0]],trans=[];for(let p of perms)for(let b=0;b<8;b++)for(let t=0;t<64;t++){let x=xyz(t),V=Array.from({length:64},(_,v)=>id(...p.map((i,j)=>x[j]+((b>>j)&1?-1:1)*xyz(v)[i])));trans.push(E.map(([u,v])=>Eid.get(key(V[u],V[v]))))}
let pair=new Int16Array(192*192).fill(-1),sizes=[];for(let i=0;i<192;i++)for(let j=i+1;j<192;j++){if(pair[i*192+j]>=0)continue;let s=sizes.length,n=0;for(let t of trans){let a=t[i],b=t[j],k=a*192+b;if(pair[k]===s)continue;assert(pair[k]===-1,"pair orbit overlap");pair[k]=pair[b*192+a]=s;n++}sizes.push(n)}assert(sizes.reduce((s,n)=>s+n,0)===192*191/2,"pair partition");
const Cf=E.map((x,i)=>bm(i));for(let x=0;x<64;x++)for(let i=0;i<3;i++)for(let j=i+1;j<3;j++){let z=xyz(x),a=z.slice(),b=z.slice(),c=z.slice();a[i]++;b[j]++;c[i]++;c[j]++;let ed=[[x,id(...a)],[id(...a),id(...c)],[id(...c),id(...b)],[id(...b),x]].map(([u,v])=>Eid.get(key(u,v))),m=ed.reduce((m,e)=>m|bm(e),0n);for(let e of ed)Cf[e]|=m}
const REPS=(typeof REPS_INPUT!=="undefined"?REPS_INPUT:Array.from({length:11},(_,i)=>JSON.parse(require("fs").readFileSync("r7-d14-other-multiadj-orbit-reps-"+(i+1)+".json","utf8"))).flat());
function forestF(r){let fs=Int32Array.from({length:64},(_,i)=>i),F=1;function find(v){while(v!==fs[v])v=fs[v];return v}for(let [e,n]of [...r.es].sort((a,b)=>b[1]-a[1])){let[u,v]=E[e],a=find(u),b=find(v);if(a===b)F*=(n+1)**2;else fs[a]=b}return cp(String(F))}
function params(r){let rank=pop(r.q),lam=Q;for(let[e,n]of r.es)lam=cm(lam,R[n]);let F=forestF(r),V=cm(F,cp(r.dim===1?".45625":r.dim===2?".6375":"1"));
let bar=r.t==="0:0:1:4|0:1:2:2|1:1:1:6"||r.t==="0:0:1:4|0:1:2:3|1:1:1:4";
if(bar){F=ce(16n*Q,3n);V=cm(F,cp(".45625"));let arms=[],vg=Array.from({length:64},()=>[]);for(let[e,n]of r.es)if(n===1){let[u,v]=E[e];vg[u].push([v,e]);vg[v].push([u,e])}let visited=new Set;for(let v=0;v<64;v++)if(vg[v].length&&!visited.has(v)){let go=[v],ee=new Set;while(go.length){let w=go.pop();if(visited.has(w))continue;visited.add(w);for(let[u,e]of vg[w]){ee.add(e);go.push(u)}}arms.push([...ee])}assert(arms.length===2,"barbell arms");if(arms[0].some(e=>arms[1].some(f=>!(Cf[e]&bm(f)))))V=cp("1.460625");}
return {...r,rank,lam,F,V,tr:cm(lam,V),bar}}
let rows=REPS.map(params),cnt=Array(4).fill(0),T=Array(4).fill(0n),S=Array(4).fill(0n),P=Array.from({length:4},()=>sizes.map(()=>0n));
for(let r of rows){let s=r.rank,n=BigInt(r.n),tr=n*r.tr;cnt[s]+=r.n;T[s]+=tr;S[s]+=BigInt(r.es.length)*tr;for(let i=0;i<r.es.length;i++)for(let j=i+1;j<r.es.length;j++){let a=r.es[i][0],b=r.es[j][0];P[s][pair[a*192+b]]+=tr}}
for(let s=0;s<4;s++){S[s]=ce(S[s],192n);for(let j=0;j<sizes.length;j++)P[s][j]=ce(P[s][j],BigInt(sizes[j]));}
let out=Array(4).fill(0n),byTopo={};
for(let r of rows){let s=r.rank,ar=r.es.map(x=>x[0]),n=ar.length,lo=ar.map(e=>ar.reduce((m,f,j)=>m+((Cf[e]&bm(f))?1<<j:0),0)),ok=new Uint8Array(1<<n),best=T[s],masks=[];ok[0]=1;
for(let m=1;m<ok.length;m++){let t=m&-m,i=31-Math.clz32(t),p=m^t;if(ok[p]&&!(lo[i]&p)){ok[m]=1;masks.push(m)}}
for(let m of masks){let ix=[];for(let i=0;i<n;i++)if(m>>i&1)ix.push(i);let k=ix.length,coeff=new Array(1<<k),inc=new Array(1<<k);coeff[0]=Q;inc[0]=T[s];for(let a=0;a<(1<<k);a++){let f=Q,mu=T[s],sel=[];for(let j=0;j<k;j++){let i=ix[j],d=D[r.es[i][1]],inside=a>>j&1;f=cm(f,inside?Q-d:d);if(inside)sel.push(i);}
if(sel.length===1)mu=S[s];else if(sel.length>=2){for(let i=0;i<sel.length;i++)for(let j=i+1;j<sel.length;j++){let a=ar[sel[i]],b=ar[sel[j]],x=P[s][pair[a*192+b]];if(x<mu)mu=x;}}coeff[a]=f;inc[a]=mu;}
let v=0n;for(let a=0;a<coeff.length;a++)v+=cm(coeff[a],inc[a]);if(v<best)best=v;
}
let e=BigInt(r.n)*cm(cm(r.lam,r.F),best);out[s]+=e;let d=byTopo[r.t]||(byTopo[r.t]=[0,0n,0n]);d[0]+=r.n;d[1]+=BigInt(r.n)*r.tr;d[2]+=e;}
assert(cnt.reduce((s,n)=>s+n,0)===3033600,"coverage");
for(let s of[1,2]){out[s]=ce(out[s],3n);T[s]=ce(T[s],3n)}
console.log(JSON.stringify({reps:rows.length,pairClasses:sizes.length,cnt,T,out,byTopo},(_,x)=>typeof x==="bigint"?String(x):x));

assert(out[0]<cp(".000001156606")&&out[1]<cp(".000000143894")&&out[2]<cp(".000000001068")&&out[3]===0n,"self sector guards");assert(out[0]+3n*out[1]+3n*out[2]<cp(".000001592"),"self aggregate guard");console.log("D14 other multiadjoint exact pair-incidence guards PASS");
