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

const K=1000000n;
const dir2={P:292000n,W:261000n},norm2={P:750000n,W:754000n},mn={P:118000n,W:188000n};
const R=658048n,S2=341953n;
function min(a,b){return a<b?a:b}
function ratio(n,d){return div(n,d)}
function vmask(k){let d=K**BigInt(k);return {j:750000n+div(250000n*S2**BigInt(k),d),s:250000n+div(750000n*S2**BigInt(k),d)}}
function M6(t,k){return div(16n*norm2[t]*R**BigInt(2*k),3n*K**BigInt(2*k))}
function masks6(c){let out=[];for(let m=0;m<64;m++){let mask=0n,conf=0n,k=0,ok=true;for(let i=0;i<6;i++)if(m>>i&1){let e=c.es[i],bit=1n<<BigInt(e);if(bit&conf){ok=false;break}mask|=bit;conf|=G.conf[e];k++}if(ok)out.push({mask,conf,k})}return out.sort((a,b)=>b.k-a.k)}
const C4=G.cycles(4).map((c,i)=>({...c,i,vs:c.path.reduce((s,v)=>s|(1n<<BigInt(v)),0n),conf:c.es.reduce((s,e)=>s|G.conf[e],0n),type:c.par.includes('1')?'W':'P',parnum:parseInt(c.par,2)}));
const C6=G.cycles(6).map((c,i)=>{let ms=masks6(c);return {...c,i,vs:c.path.reduce((s,v)=>s|(1n<<BigInt(v)),0n),parnum:parseInt(c.par,2),ms,vm:vmask(ms[0].k)}});
let S=[],map=new Map();for(let a of C4)for(let b of C6){let t=a.vs&b.vs;if(!t||(t&(t-1n))||a.mask&b.mask)continue;
 let V=div(16n*min(dir2[a.type]*b.vm.j,b.vm.s*norm2[a.type]),3n*K),M=div(16n*mn[a.type]**2n*b.vm.j,3n*K*K),M6s=Array.from({length:7},(_,k)=>M6(a.type,k));
 let x={a,b,V,M,M6s,mask:a.mask|b.mask,par:a.parnum^b.parnum,root:Number(t.toString(2).length-1)};S.push(x);map.set(a.mask.toString()+':'+b.mask.toString(),x)}
if(S.length!==80640)throw Error('count '+S.length);
const PERM=[[0,1,2],[0,2,1],[1,0,2],[1,2,0],[2,0,1],[2,1,0]],refs=[],seen=new Set();for(let x of S)if(x.root===0){let key=x.a.mask.toString()+':'+x.b.mask.toString();if(seen.has(key))continue;let orb=new Set();for(let p of PERM)for(let sign=0;sign<8;sign++){let tr=v=>{let q=G.coords(v);return G.id(p.map((a,i)=>((sign>>i&1?-q[a]:q[a])+4)%4))};let a=G.cycle(x.a.path.map(tr)),b=G.cycle(x.b.path.map(tr)),k=a.mask.toString()+':'+b.mask.toString();if(!map.has(k))throw Error('orbit');orb.add(k)}for(let k of orb)seen.add(k);refs.push({...x,orb:orb.size*64})}
if(refs.reduce((n,x)=>n+x.orb,0)!==S.length)throw Error('orbit partition');
function pick(ms,forbid){for(let m of ms)if(!(m.mask&forbid))return m;throw Error('empty mask')}
let buckets=Array.from({length:8},()=>[]);for(let x of S)buckets[x.par].push(x);
let sums={},counts={};for(let x of refs){let row=0n;for(let y of buckets[x.par]){
 let v=x.V*y.V,xp=!(x.a.mask&y.mask),yp=!(y.a.mask&x.mask),xm=pick(x.b.ms,y.mask),ym=pick(y.b.ms,x.mask);
 if(xp)v=min(v,x.M*y.V);if(yp)v=min(v,x.V*y.M);v=min(v,x.M6s[xm.k]*y.V);v=min(v,x.V*y.M6s[ym.k]);
 if(xp&&yp&&!(x.a.conf&y.a.mask))v=min(v,x.M*y.M);
 if(xp){let m=pick(y.b.ms,x.mask|x.a.conf);v=min(v,x.M*y.M6s[m.k])}
 if(yp){let m=pick(x.b.ms,y.mask|y.a.conf);v=min(v,x.M6s[m.k]*y.M)}
 let m=pick(y.b.ms,x.mask|xm.conf);v=min(v,x.M6s[xm.k]*y.M6s[m.k]);
 m=pick(x.b.ms,y.mask|ym.conf);v=min(v,x.M6s[m.k]*y.M6s[ym.k]);
 row+=v
 }let k=x.par.toString(2).replace(/0/g,'').length;sums[k]=(sums[k]||0n)+row*BigInt(x.orb);counts[k]=(counts[k]||0)+x.orb}
let actual={};for(let k in sums)actual[k]=div(sums[k]*1201n**20n,5000n**20n);
console.log(JSON.stringify({n:S.length,norbits:refs.length,counts,sums,actual},(_,v)=>typeof v==='bigint'?v.toString():v))

