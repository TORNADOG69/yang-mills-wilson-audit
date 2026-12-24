
const xyz=v=>[v%4,(v>>2)%4,v>>4],id=(x,y,z)=>((x+4)%4)+4*((y+4)%4)+16*((z+4)%4),key=(a,b)=>Math.min(a,b)*64+Math.max(a,b),E=[],adj=Array.from({length:64},()=>[]),Eid=new Map;
for(let v=0;v<64;v++)for(let a=0;a<3;a++){let p=xyz(v);p[a]++;let w=id(...p),i=E.length;E.push([v,w,a]);Eid.set(key(v,w),i);adj[v].push([w,i]);adj[w].push([v,i])}
const bm=e=>1n<<BigInt(e),mask=es=>es.reduce((m,e)=>m|bm(e),0n),pop=x=>{let n=0;while(x){x&=x-1;n++}return n},assert=(x,m)=>{if(!x)throw Error(m)},Q=10n**24n,ce=(a,b)=>(a+b-1n)/b,cp=s=>{let[a,b=""]=String(s).split(".");return BigInt(a||0)*Q+BigInt(b.padEnd(24,"0"))},cm=(a,b)=>ce(a*b,Q),pow=(a,n)=>{let z=Q;while(n--)z=cm(z,a);return z},min=(a,b)=>a<b?a:b;
const Cf=E.map((x,i)=>bm(i));for(let x=0;x<64;x++)for(let i=0;i<3;i++)for(let j=i+1;j<3;j++){let z=xyz(x),a=z.slice(),b=z.slice(),c=z.slice();a[i]++;b[j]++;c[i]++;c[j]++;let ed=[[x,id(...a)],[id(...a),id(...c)],[id(...c),id(...b)],[id(...b),x]].map(([u,v])=>Eid.get(key(u,v))),m=mask(ed);for(let e of ed)Cf[e]|=m}
const perms=[[0,1,2],[0,2,1],[1,0,2],[1,2,0],[2,0,1],[2,1,0]],rot=[],shift=[];for(let p of perms)for(let b=0;b<8;b++){let V=Array.from({length:64},(_,v)=>id(...p.map((i,j)=>((b>>j)&1?-1:1)*xyz(v)[i])));rot.push(E.map(([u,v])=>Eid.get(key(V[u],V[v]))))}
for(let t=0;t<64;t++){let x=xyz(t),V=Array.from({length:64},(_,v)=>id(...xyz(v).map((z,i)=>z+x[i])));shift.push(E.map(([u,v])=>Eid.get(key(V[u],V[v]))))}
const charge=es=>es.reduce((q,e)=>{let[u,v,a]=E[e];return q^(xyz(u)[a]===3&&xyz(v)[a]===0?1<<a:0)},0);
let D1=cp(".576"),D2=cp(".499"),R2=cp(".275"),r1=cp(".2402"),r2sup=cp(".341953");
const F=[0,539,539,545,550,555,560,564,567,571,574,576].map(x=>BigInt(x)*Q/1000n),A2=[0,216,228,239,246,252,257,262,266,269,272,275].map(x=>BigInt(x)*Q/1000n),P2=[0,482,483,484,485,486,487,488,488,489,490,490].map(x=>BigInt(x)*Q/1000n);
function sqt(x){let l=0n,h=Q;while(h*h<x*Q)h*=2n;while(h-l>1n){let m=(h+l)/2n;if(m*m>=x*Q)h=m;else l=m;}assert(h*h>=x*Q&&(h===0n||(h-1n)*(h-1n)<x*Q),"outward sqrt");return h}
function atten(s,p){if(!s&&!p)return Q;let best=Q;if(!p)return pow(F[s],s);if(!s)return pow(P2[p],p);for(let i=s;i<=11;i++)for(let j=p;j<=11;j++)if(s*j+p*i<=i*j)best=min(best,cm(pow(F[i],s),pow(P2[j],p)));return best;}

function maskData(es){let n=es.length,local=es.map(e=>es.reduce((s,f,j)=>s+((Cf[e]&bm(f))?1<<j:0),0)),N=1<<n,valid=[],raw=0,at=Array(N).fill(null),best=Array(N).fill(Q);at[0]=Q;
for(let m=0;m<N;m++){let singles=0,pairs=0,ok=true;for(let i=0;i<n;i++)if(m>>i&1){let d=pop(local[i]&m)-1;if(d>1){ok=false;break}if(d===1)pairs++;else singles++;}if(!ok)continue;assert(pairs%2===0,"pair blocks");if(pairs===0)raw=Math.max(raw,singles);let a=atten(singles,pairs/2);at[m]=a;best[m]=a;valid.push({m,a});}
for(let i=0;i<n;i++)for(let m=0;m<N;m++)if(m>>i&1)best[m]=min(best[m],best[m^(1<<i)]);
return {valid,best,V:Q+3n*pow(A2[raw],raw),raw};
}
function compute(L){let root=new Map,Ds=Array.from({length:64},(_,v)=>xyz(v).reduce((s,x)=>s+Math.min(x,4-x),0)),f=id(1,0,0),i=Eid.get(key(0,f));for(let ff of[id(2,0,0),id(1,1,0)]){let ii=Eid.get(key(f,ff));function rec(v,prev,path,es,vs){if(Ds[v]>L-es.length)return;if(es.length===L-1){let e=Eid.get(key(v,0));if(e!==undefined&&prev!==0){let a=es.concat(e);root.set(mask(a).toString(),a)}return}for(let[w,e]of adj[v])if(!(vs&(1n<<BigInt(w))))rec(w,v,path,es.concat(e),vs|1n<<BigInt(w))}
rec(ff,f,[],[i,ii],1n|(1n<<BigInt(f))|(1n<<BigInt(ff)));}
let seen=new Set,rows=[];for(let[k,A]of root){if(seen.has(k))continue;let all=new Set;for(let r of rot){let a=A.map(e=>r[e]);for(let t of shift){let b=a.map(e=>t[e]);all.add(mask(b).toString());}}for(let k of all)if(root.has(k))seen.add(k);
rows.push({A,s:pop(charge(A)),q:charge(A),n:all.size});
}
assert(seen.size===root.size,"complete rooted cover");return rows;}

const SCALE=1000000000,SB=BigInt(SCALE),attTable=Array.from({length:11},(_,s)=>Array.from({length:6},(_,p)=>s+2*p<=10?atten(s,p):Q));
const cv=Array.from({length:11},(_,s)=>Array.from({length:6},(_,p)=>Array.from({length:11},(_,t)=>Array.from({length:6},(_,q)=>Number(ce(4n*attTable[s][p]*attTable[t][q]*SB,Q*Q))))));
const upperV=cp("1.7"),sqrtV=sqt(upperV),one=attTable.map(row=>row.map(x=>Number(ce(2n*x*sqrtV*SB,Q*Q)))),raw=1700000000;
function choices(A){let d=maskData(A),res=[];for(let {m,a}of d.valid){if(!m)continue;let ar=A.filter((e,i)=>m>>i&1),pairs=[];for(let i=0;i<ar.length;i++)for(let j=i+1;j<ar.length;j++)if(Cf[ar[i]]&bm(ar[j]))pairs.push([ar[i],ar[j]]);res.push({ar,pairs,a,mask:mask(ar)});}
res.sort((x,y)=>x.a<y.a?-1:x.a>y.a?1:0);return {choices:res.slice(0,4),V:d.V};}
function mt(x,T){let ar=x.ar.map(e=>T[e]),ps=x.pairs.map(a=>bm(T[a[0]])|bm(T[a[1]])),m=mask(ar),c=ar.reduce((s,e)=>s|Cf[e],0n);return {m,ps,c,ar};}
function stat(m,ps){let n=0,x=m;while(x){x&=x-1n;n++;}let p=0;for(let z of ps)if((m&z)===z)p++;return [n-2*p,p]}
let rows=compute(10).filter(x=>x.s===0),all=[],seen=new Set;
for(let ri=0;ri<rows.length;ri++){let r=rows[ri],{choices:ch,V}=choices(r.A);assert(V<=upperV,"variance cap");r.ch=ch;for(let R of rot){let ar=r.A.map(e=>R[e]),cc=ch.slice(0,2).map(x=>({ar:x.ar.map(e=>R[e]),pairs:x.pairs.map(([a,b])=>[R[a],R[b]]),a:x.a}));for(let T of shift){let a=ar.map(e=>T[e]),m=mask(a),k=m.toString();if(seen.has(k))continue;seen.add(k);all.push({m,cs:cc.map(x=>mt(x,T)),ri});}}}
assert(all.length===153984,"neutral simple10 coverage");let max=0,stats=[],Rmax=0,mat=[];
for(let r of rows){let A=mask(r.A),best=Infinity,bestr=Array(rows.length).fill(Infinity);for(let a0 of r.ch){let a=mt(a0,Array.from({length:192},(_,i)=>i)),cache=new Map,total=0,groups=Array(rows.length).fill(0);for(let b of all){let ar=a.m&~b.m,key=ar.toString(),ac=cache.get(key);if(!ac){let cf=0n;for(let e of a.ar)if(ar&bm(e))cf|=Cf[e];ac={cf,sp:stat(ar,a.ps)};cache.set(key,ac)}let [s,p]=ac.sp,v=Math.min(raw,one[s][p]);for(let B of b.cs){let br=B.m&~A,bs=stat(br,B.ps);v=Math.min(v,one[bs[0]][bs[1]]);let bb=stat(br&~ac.cf,B.ps);v=Math.min(v,cv[s][p][bb[0]][bb[1]]);let aa=stat(ar&~B.c,a.ps);v=Math.min(v,cv[aa[0]][aa[1]][bs[0]][bs[1]]);}total+=v;groups[b.ri]+=v;}
assert(Number.isSafeInteger(total),"exact integer sum");best=Math.min(best,total);for(let i=0;i<rows.length;i++)bestr[i]=Math.min(bestr[i],groups[i]);}
mat.push(bestr);stats.push(best);max=Math.max(max,best);Rmax=Math.max(Rmax,r.n);}
let weights=Array(rows.length).fill(1000000n),bestEta=10n**30n;
for(let it=0;it<32;it++){let v=mat.map(row=>row.reduce((s,x,j)=>s+BigInt(x)*weights[j],0n)),m=0n;for(let i=0;i<rows.length;i++){let z=ce(v[i],weights[i]);if(z>m)m=z;}let eta=ce(m*pow(r1,10),SB);if(eta<bestEta)bestEta=eta;let vmax=v.reduce((a,b)=>a>b?a:b);weights=v.map(x=>ce(x*1000000n,vmax));}
let op=ce(BigInt(max)*pow(r1,10),SB);console.log(JSON.stringify({reps:rows.length,N:all.length,max,eta:String(op),weightedEta:String(bestEta),mat,avg:stats.reduce((s,x)=>s+x,0)/stats.length},(_,x)=>typeof x==="bigint"?String(x):x));
