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

const C4=G.cycles(4),C6=G.cycles(6);for(let c of [...C4,...C6])c.vs=c.path.reduce((m,v)=>m|(1n<<BigInt(v)),0n);
let supports=new Map(),raw=0;
for(let a of C4)for(let b of C6){let t=a.vs&b.vs;if(!t||(t&(t-1n))===0n||a.mask&b.mask)continue;let q=t&(t-1n);if(q&(q-1n))throw Error('more2');let vs=[];for(let i=0;i<64;i++)if(t>>BigInt(i)&1n)vs.push(i);if(!G.adj[vs[0]].includes(vs[1]))throw Error('nonadjacent vertices');let e=G.eid(vs[0],vs[1]),mask=a.mask|b.mask;if(!(mask>>BigInt(e)&1n))throw Error('short path');raw++;let x=supports.get(mask);if(x)x.mult++;else supports.set(mask,{mask,e,par:parseInt(a.par,2)^parseInt(b.par,2),es:[...a.es,...b.es],mult:1})}
let S=[...supports.values()];if(raw!==5760||S.length!==1920||S.some(x=>x.mult!==3))throw Error('support counts');
const K=1000000n,R=658048n,V=div(32n*K,3n);
const M=Array.from({length:11},(_,k)=>div(V*R**BigInt(2*k),K**BigInt(2*k)));
function min(a,b){return a<b?a:b}
function masks10(es){let out=[];for(let m=0;m<1024;m++){let mask=0n,conf=0n,k=0,ok=true;for(let i=0;i<10;i++)if(m>>i&1){let e=es[i],bit=1n<<BigInt(e);if(bit&conf){ok=false;break}mask|=bit;conf|=G.conf[e];k++}if(ok)out.push({mask,conf,k})}return out.sort((a,b)=>b.k-a.k)}
for(let x of S)x.ms=masks10(x.es);
function pick(ms,forbid){for(let m of ms)if(!(m.mask&forbid))return m;throw Error('empty')}
let refs=S.filter(x=>x.e===0);if(refs.length!==10)throw Error('fixed edge '+refs.length);let sums={},counts={};for(let x of S){let k=x.par.toString(2).replace(/0/g,'').length;counts[k]=(counts[k]||0)+1}
for(let x of refs){let row=0n;for(let y of S){if(x.par!==y.par)continue;let a=pick(x.ms,y.mask),b=pick(y.ms,x.mask),v=min(V*M[a.k],V*M[b.k]),c=pick(y.ms,x.mask|a.conf),d=pick(x.ms,y.mask|b.conf);v=min(v,M[a.k]*M[c.k]);v=min(v,M[d.k]*M[b.k]);row+=v}
let k=x.par.toString(2).replace(/0/g,'').length;sums[k]=(sums[k]||0n)+row*192n}
let actual={};for(let k in sums)actual[k]=div(sums[k]*1201n**20n,5000n**20n);
console.log(JSON.stringify({raw,n:S.length,refs:refs.length,counts,sums,actual,V:String(V),M:M.map(String)},(_,v)=>typeof v==='bigint'?v.toString():v))

