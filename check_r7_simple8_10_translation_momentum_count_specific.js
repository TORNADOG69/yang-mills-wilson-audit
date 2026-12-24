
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
function covariance(A,B,data){let n=A.length,ma=mask(A),mb=mask(B);if(ma===mb)return data.V;let exA=0,exB=0,conf=A.map(e=>B.reduce((s,f,j)=>s+((Cf[e]&bm(f))?1<<j:0),0));for(let i=0;i<n;i++){if(!(mb&bm(A[i])))exA|=1<<i;if(!(ma&bm(B[i])))exB|=1<<i}
let z=min(data.V,2n*cm(min(data.best[exA],data.best[exB]),sqt(data.V))),forbid=new Uint16Array(1<<n);for(let m=1;m<forbid.length;m++){let t=m&-m,j=31-Math.clz32(t);forbid[m]=forbid[m^t]|conf[j]}
for(let {m,a}of data.valid){if(m&~exA)continue;let b=data.best[exB&~forbid[m]];z=min(z,4n*cm(a,b));}
return min(z,data.V);
}
function compute(L){let root=new Map,Ds=Array.from({length:64},(_,v)=>xyz(v).reduce((s,x)=>s+Math.min(x,4-x),0)),f=id(1,0,0),i=Eid.get(key(0,f));for(let ff of[id(2,0,0),id(1,1,0)]){let ii=Eid.get(key(f,ff));function rec(v,prev,path,es,vs){if(Ds[v]>L-es.length)return;if(es.length===L-1){let e=Eid.get(key(v,0));if(e!==undefined&&prev!==0){let a=es.concat(e);root.set(mask(a).toString(),a)}return}for(let[w,e]of adj[v])if(!(vs&(1n<<BigInt(w))))rec(w,v,path,es.concat(e),vs|1n<<BigInt(w))}
rec(ff,f,[],[i,ii],1n|(1n<<BigInt(f))|(1n<<BigInt(ff)));}
let seen=new Set,orbitN=[0,0,0,0],transN=[0,0,0,0],trace=[0n,0n,0n,0n],maxRow=Array(4).fill(0n),counts=0;
for(let [k,A]of root){if(seen.has(k))continue;let all=new Set;for(let r of rot){let a=A.map(e=>r[e]);for(let t of shift){let b=a.map(e=>t[e]);all.add(mask(b).toString());}}for(let k of all)if(root.has(k))seen.add(k);
let translates=new Map;for(let t of shift){let b=A.map(e=>t[e]);translates.set(mask(b).toString(),b)}
let m=translates.size,nn=all.size/m;assert(Number.isInteger(nn),"translation orbit count");let s=pop(charge(A)),data=maskData(A),row=0n;for(let B of translates.values())row+=covariance(A,B,data);
trace[s]+=BigInt(nn)*cm(pow(r1,L),row);orbitN[s]+=all.size;transN[s]+=nn;maxRow[s]=row>maxRow[s]?row:maxRow[s];counts++;
}
assert(seen.size===root.size,"complete rooted cover");for(let s of[1,2])trace[s]=ce(trace[s],3n);
console.log(JSON.stringify({L,root:root.size,cubic:counts,orbitN,transN,trace,maxRow},(_,x)=>typeof x==="bigint"?String(x):x));}
assert(sqt(2n*Q)>Q,"sqrt guard >1");compute(8);compute(10);
