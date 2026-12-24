const SCALE=10n**12n, BIG=10n**24n;
const div=(a,b)=>(a+b-1n)/b;
const mul=(a,b,S=SCALE)=>div(a*b,S);
const rt=(n)=>{if(n<=1n)return n;let x=1n<<BigInt(Math.ceil(n.toString(2).length/2));for(;;){let y=(x+n/x)>>1n;if(y>=x)return x*x===n?x:x+1n;x=y}};
const pow=(x,n,S=SCALE)=>{let y=S;while(n--)y=mul(y,x,S);return y};
const fr=x=>BigInt(Math.ceil(x*1e12));
function graph(d){
 let N=4**d, coords=v=>Array.from({length:d},(_,a)=>(v>>(2*a))&3), id=c=>c.reduce((s,a,i)=>s+(a<<(2*i)),0);
 function shift(v,a,s){let c=coords(v);c[a]=(c[a]+s+4)%4;return id(c)}
 let adj=Array.from({length:N},(_,v)=>Array.from({length:2*d},(_,k)=>shift(v,k>>1,k%2? -1:1)));
 const eid=(v,w)=>{let k=adj[v].indexOf(w);return k%2? w*d+(k>>1):v*d+(k>>1)};
 let face=[],conf=Array.from({length:N*d},(_,i)=>1n<<BigInt(i));
 for(let v=0;v<N;v++)for(let a=0;a<d;a++)for(let b=a+1;b<d;b++){
 let u=shift(v,a,1),w=shift(v,b,1),q=shift(u,b,1);let e=[eid(v,u),eid(v,w),eid(u,q),eid(w,q)],m=e.reduce((s,i)=>s|(1n<<BigInt(i)),0n);face.push({e,m});for(let i of e)conf[i]|=m
 }
 function cycle(path){let es=path.map((v,i)=>eid(v,path[(i+1)%path.length])),mask=es.reduce((s,e)=>s|(1n<<BigInt(e)),0n);let par=Array(d).fill(0), bonds=Array.from({length:d},()=>new Set()),nums=Array(d).fill(0);for(let i=0;i<path.length;i++){let v=path[i],w=path[(i+1)%path.length],k=adj[v].indexOf(w),a=k>>1;par[a]+=(k%2?-1:1);bonds[a].add(coords(k%2?w:v)[a]);nums[a]++}return {path,es,mask,par:par.map(x=>x===0?0:1).join(''),width:bonds.map(x=>x.size),bonds,nums};}
 function cycles(L){let out=[];for(let v=0;v<N;v++){let p=[v],seen=new Set(p);function go(w){if(p.length===L){if(adj[w].includes(v)&&p[1]<w)out.push(cycle([...p]));return}for(let z of adj[w])if(z>v&&!seen.has(z)){seen.add(z);p.push(z);go(z);p.pop();seen.delete(z)}}go(v)}return out}
 return {d,N,coords,id,shift,adj,eid,face,conf,cycle,cycles}
}
const G=graph(3), P=graph(2);


const C=G.cycles(4).map((c,i)=>({...c,i,vs:c.path.reduce((s,v)=>s|(1n<<BigInt(v)),0n),conf:c.es.reduce((s,e)=>s|G.conf[e],0n),type:c.par.includes('1')?'W':'P',parnum:parseInt(c.par,2)}));
const K=1000000n,dir2={P:292000n,W:261000n},norm2={P:750000n,W:754000n},mn={P:118000n,W:188000n};
const min=(a,b)=>a<b?a:b,V=(a,b)=>div(16n*min(dir2[a]*norm2[b],dir2[b]*norm2[a]),3n*K),M=(a,b)=>div(16n*mn[a]**2n*norm2[b],3n*K*K);
let S=[];for(let i=0;i<C.length;i++)for(let j=i+1;j<C.length;j++){let a=C[i],b=C[j];if(a.vs&b.vs)continue;for(let u of a.path)for(let v of b.path)for(let w of G.adj[u])if(G.adj[w].includes(v)&&!((a.vs|b.vs)>>BigInt(w)&1n)){let e=G.eid(u,w),f=G.eid(w,v),mask=a.mask|b.mask|(1n<<BigInt(e))|(1n<<BigInt(f)),axis=e%3===f%3?'straight':'bend';S.push({a,b,e,f,w,axis,mask,par:a.parnum^b.parnum,V:V(a.type,b.type),m:[M(a.type,b.type),M(b.type,a.type)]})}}
let rawRefs=S.filter(x=>x.w===0),counts={},sums={},classcounts={},seen=new Set(),map=new Map(S.map(x=>[x.mask,x])),refs=[],PERM=[[0,1,2],[0,2,1],[1,0,2],[1,2,0],[2,0,1],[2,1,0]];for(let x of rawRefs){if(seen.has(x.mask))continue;let orb=new Set();for(let p of PERM)for(let sign=0;sign<8;sign++){let tr=v=>{let q=G.coords(v);return G.id(p.map((a,k)=>((sign>>k&1?-q[a]:q[a])+4)%4))};let mask=0n;for(let e of [...x.a.es,...x.b.es,x.e,x.f]){let u=e/3|0,a=e%3,d=G.eid(tr(u),tr(G.shift(u,a,1)));mask|=1n<<BigInt(d)}if(!map.has(mask))throw Error('orbit');orb.add(mask)}for(let m of orb)seen.add(m);refs.push({...x,orb:orb.size*64})}for(let x of S){let k=x.par.toString(2).replace(/0/g,'').length;counts[k]=(counts[k]||0)+1;classcounts[x.axis]=(classcounts[x.axis]||0)+1}
if(refs.reduce((n,x)=>n+x.orb,0)!==S.length)throw Error('midpoint symmetry');
for(let x of refs){let row=0n;for(let y of S){if(x.par!==y.par)continue;let X=[x.a,x.b],Y=[y.a,y.b],xp=X.map(c=>!(c.mask&y.mask)),yp=Y.map(c=>!(c.mask&x.mask)),v=x.V*y.V;for(let a=0;a<2;a++)if(xp[a])v=min(v,x.m[a]*y.V);for(let b=0;b<2;b++)if(yp[b])v=min(v,x.V*y.m[b]);for(let a=0;a<2;a++)for(let b=0;b<2;b++)if(xp[a]&&yp[b]&&!(X[a].conf&Y[b].mask))v=min(v,x.m[a]*y.m[b]);row+=v}let k=x.par.toString(2).replace(/0/g,'').length;sums[k]=(sums[k]||0n)+BigInt(x.orb)*row}
let actual={};for(let k in sums)actual[k]=div(sums[k]*1201n**16n*3922511n**4n,5000n**16n*100000000n**4n);
console.log(JSON.stringify({n:S.length,refs:refs.length,counts,classcounts,sums,actual},(_,v)=>typeof v==='bigint'?v.toString():v))

