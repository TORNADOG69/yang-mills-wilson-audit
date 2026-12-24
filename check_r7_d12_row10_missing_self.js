// Exact mixed-exponent generalized Hölder lookup for actual normalized Wilson masks.
// Only verified actual marginal norms (SO3 neighbor dual §8–11, independent replay)
// and deterministic field4/pair upper norms. Returns numerator, denominator for E product X_i².
const PP=[1,2,3,4,5,6,7,8,9,10,11,12,13,16,24,32,0]; // 0=infinity
const DEN=1000000n, T={
f:[539000,539000,545000,550000,555000,560000,564000,567000,571000,574000,575500,577000,580000,586000,597000,605000,658048],
a:[216000,228000,239000,246000,252000,257000,262000,266000,269000,272000,274000,275000,277000,284000,296000,306000,341953],
p:[482000,483000,484000,485000,486000,487000,488000,488000,489000,490000,490000,520000,520000,520000,520000,520000,520000],
};
const gcd=(a,b)=>b?gcd(b,a%b):a,lc=PP.filter(Boolean).reduce((a,b)=>a/gcd(a,b)*b,1);
function minMixed(counts){let states=new Map([[0,1n]]),n=0;
 for(let [typ,c] of Object.entries(counts)){if(!(typ in T)||!Number.isInteger(c)||c<0)throw Error("invalid count");for(let j=0;j<c;j++){n++;let next=new Map();
 for(let [k,v]of states)for(let i=0;i<PP.length;i++){let cost=k+(PP[i]?lc/PP[i]:0);if(cost>lc)continue;let w=v*BigInt(T[typ][i])**2n,old=next.get(cost);if(old===undefined||w<old)next.set(cost,w)}
 // Among equal factor counts, greater Hölder budget with no smaller numerator is dominated.
 let best=null;states=new Map;for(let [k,v]of [...next].sort((a,b)=>a[0]-b[0]))if(best===null||v<best){best=v;states.set(k,v)}
 }}
 let best=null;for(let v of states.values())if(best===null||v<best)best=v;return{num:best,den:DEN**BigInt(2*n),frontier:states.size}
}
function minMixedVar(counts){ // E product X_i (not squared), use L^{2p}, budget 2
 let states=new Map([[0,1n]]),n=0;
 for(let [typ,c]of Object.entries(counts)){if(!(typ in T)||!Number.isInteger(c)||c<0)throw Error("count");for(let j=0;j<c;j++){n++;let next=new Map;
 for(let[k,v]of states)for(let i=0;i<PP.length;i++){let cost=k+(PP[i]?lc/PP[i]:0);if(cost>2*lc)continue;let w=v*BigInt(T[typ][i]),old=next.get(cost);if(old===undefined||w<old)next.set(cost,w)}
 let best=null;states=new Map;for(let[k,v]of [...next].sort((a,b)=>a[0]-b[0]))if(best===null||v<best){best=v;states.set(k,v)}
 }}let best=null;for(let v of states.values())if(best===null||v<best)best=v;return{num:best,den:DEN**BigInt(n),frontier:states.size}
}
// Example: minMixed({f:6,a:2,p:0}) gives exact rational upper; independent of exterior correlations.

const N=64,xyz=v=>[v%4,(v>>2)%4,v>>4],id=x=>x.reduce((s,a,i)=>s+((a+4)%4)*(1<<(2*i)),0),shift=(v,d)=>{let x=xyz(v);x[d]++;return id(x)},E=Array.from({length:192},(_,e)=>[e/3|0,shift(e/3|0,e%3),e%3]),key=(u,v)=>Math.min(u,v)*64+Math.max(u,v),EI=new Map(E.map(([u,v],i)=>[key(u,v),i])),BM=Array.from({length:192},(_,e)=>1n<<BigInt(e));
let CF=Array.from({length:192},(_,e)=>BM[e]);for(let v=0;v<64;v++)for(let a=0;a<3;a++)for(let b=a+1;b<3;b++){let es=[3*v+a,3*v+b,3*shift(v,a)+b,3*shift(v,b)+a],m=es.reduce((s,e)=>s|BM[e],0n);for(let e of es)CF[e]|=m}
const pop=x=>{let k=0;while(x){x&=x-1;k++}return k},perm=[[0,1,2],[0,2,1],[1,0,2],[1,2,0],[2,0,1],[2,1,0]],trans=[];
for(let p of perm)for(let sg=0;sg<8;sg++)for(let t=0;t<64;t++){let sh=xyz(t),f=v=>id(p.map((a,j)=>sh[j]+((sg>>j&1)?-xyz(v)[a]:xyz(v)[a])));trans.push(Int16Array.from(E,([u,v])=>EI.get(key(f(u),f(v)))))}
let tr=trans.slice(0,64),rows=[],seen=new Map;
function choose(ar,adj){let n=ar.length,best=-1,sel=0;for(let m=0;m<1<<n;m++){let sc=2*pop(m)+3*(m>>ar.indexOf(adj)&1);if(sc<=best)continue;let ok=true;for(let i=0;i<n&&ok;i++)if(m>>i&1)for(let j=0;j<i;j++)if(m>>j&1&&(CF[ar[i]]&BM[ar[j]])){ok=false;break}if(ok){best=sc;sel=m}}return ar.filter((_,i)=>sel>>i&1)}
function encode(ar,adj){return ar.reduce((s,e)=>s|BM[e],0n)*192n+BigInt(adj)}
for(let x of reps){let ar=x.es.map(a=>a[0]),adj=x.es.find(a=>a[1]===2)[0],sel=choose(ar,adj);for(let t of tr){let a=ar.map(e=>t[e]),j=t[adj],m=encode(a,j);if(seen.has(m))continue;let q=0;for(let e of a)if(e!==j&&xyz(E[e][0])[e%3]===3)q^=1<<(e%3);
let o={ar:a,adj:j,sel:sel.map(e=>t[e]),em:a.reduce((s,e)=>s|BM[e],0n),q,dim:x.dim};seen.set(m,rows.length);rows.push(o)}}
if(rows.length!==57600||rows.reduce((s,x)=>s+x.dim,0)!==126720)throw Error("row labels");
let done=new Set(),orbs=[];for(let i=0;i<rows.length;i++)if(!done.has(i)){let A=rows[i],s=new Set;for(let t of trans){let z=seen.get(encode(A.ar.map(e=>t[e]),t[A.adj]));if(z===undefined)throw Error("cubic orbit");if(rows[z].dim!==A.dim)throw Error("dim");s.add(z)}for(let j of s)done.add(j);orbs.push({...A,n:s.size})}
const Q=10n**12n,ce=(a,b)=>(a+b-1n)/b,F=64n*Q,V={2:38912n*Q/1000n,3:51456n*Q/1000n},R=Array.from({length:12},(_,f)=>Array.from({length:2},(_,a)=>{let z=minMixed({f,a,p:0});return ce(z.num*Q,z.den)}));
function counts(row,sel){let a=sel.includes(row.adj)?1:0;return[sel.length-a,a]}
function atten(row,sel){let [f,a]=counts(row,sel);return R[f][a]}
function greedy(A,B,x,y,tie){let aa=(1<<x.length)-1,bb=(1<<y.length)-1;for(let i=0;i<x.length;i++)for(let j=0;j<y.length;j++)if((aa>>i&1)&&(bb>>j&1)&&(CF[x[i]]&BM[y[j]])){let wa=x[i]===A.adj?5:2,wb=y[j]===B.adj?5:2;if(wa<wb||wa===wb&&tie===0)aa^=1<<i;else bb^=1<<j}
return [x.filter((_,i)=>aa>>i&1),y.filter((_,j)=>bb>>j&1)]}
function cap(A,B){let x=A.sel.filter(e=>!(B.em&BM[e])),y=B.sel.filter(e=>!(A.em&BM[e])),ra=atten(A,x),rb=atten(B,y),min=(...v)=>v.reduce((p,q)=>p<q?p:q);
 let val=min(ce(V[A.dim]*V[B.dim],Q),ce(F*V[B.dim]*ra,Q*Q),ce(F*V[A.dim]*rb,Q*Q));
 for(let t of [0,1]){let [xx,yy]=greedy(A,B,x,y,t),z=ce(F*F*atten(A,xx)*atten(B,yy),Q**3n);if(z<val)val=z}
 return val}
const tot=[0n,0n,0n,0n];let check=0;
for(let A of orbs){let s=0n;for(let B of rows)if(A.q===B.q){s+=cap(A,B);check++}tot[pop(A.q)]+=BigInt(A.n)*s}
const kin=1201n**10n*39226n, kd=5000n**10n*1000000n,scale=x=>ce(x*kin*kin,kd*kd),z=tot.map(scale),ind=z.map((x,i)=>ce(x,BigInt(i===1||i===2?3:1)));
return {orbs:orbs.map(x=>({ar:x.ar,adj:x.adj,dim:x.dim,q:x.q,n:x.n})),rows:rows.length,orbits:orbs.length,modes:rows.reduce((s,x)=>s+x.dim,0),check,sectorTotals:z.map(String),individual:ind.map(String),total:String(scale(tot.reduce((s,x)=>s+x,0n)))};
