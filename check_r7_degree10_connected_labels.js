
const xyz=v=>[v%4,(v>>2)%4,v>>4],id=(x,y,z)=>((x+4)%4)+4*((y+4)%4)+16*((z+4)%4),key=(a,b)=>Math.min(a,b)*64+Math.max(a,b),E=[],adj=Array.from({length:64},()=>[]),Eid=new Map;
for(let v=0;v<64;v++)for(let a=0;a<3;a++){let p=xyz(v);p[a]++;let w=id(...p),i=E.length,c=1n<<BigInt(4*i);E.push([v,w,a]);Eid.set(key(v,w),i);adj[v].push([w,i,c]);adj[w].push([v,i,c])}
const dist=v=>xyz(v).reduce((s,x)=>s+Math.min(x,4-x),0),Ds=Array.from({length:64},(_,v)=>dist(v)),N=10,labels=new Set;
let count=0;
for(let [f,i,c]of adj[0]){function dfs(v,prev,d,z){if(Ds[v]>N-d)return;if(d===N){if(v===0&&prev!==f){labels.add(z);count++}return}for(let[w,j,k]of adj[v])if(w!==prev)dfs(w,v,d+1,z+k)}dfs(f,0,1,c)}
function details(z){let es=[],verts=new Set,ns=[],deg=Array.from({length:64},()=>[]),odddeg=new Map;for(let i=0;i<E.length;i++){let n=Number(z>>BigInt(4*i)&15n);if(!n)continue;es.push([i,n]);ns.push(n);let[u,v]=E[i];verts.add(u);verts.add(v);deg[u].push(n);deg[v].push(n);if(n%2){odddeg.set(u,(odddeg.get(u)||0)+1);odddeg.set(v,(odddeg.get(v)||0)+1)}}

let oddEs=es.filter(([i,n])=>n%2),evenEs=es.filter(([i,n])=>!(n%2)),ov=new Set(oddEs.flatMap(([i])=>E[i].slice(0,2))),pa=Array.from({length:64},(_,i)=>i);function rt(v){while(pa[v]!==v){pa[v]=pa[pa[v]];v=pa[v]}return v}for(let[i,n]of oddEs){let[u,v]=E[i],U=rt(u),V=rt(v);pa[U]=V}let components=new Set([...ov].map(rt)).size,extraVertices=[...verts].filter(v=>!ov.has(v)).length;
let dim=1;for(let v of verts){let arr=deg[v],m=new Map([[0,1]]);for(let n of arr){let q=new Map;for(let[k,c]of m)for(let j=Math.abs(k-n);j<=k+n;j+=2)q.set(j,(q.get(j)||0)+c);m=q}if(!m.get(0))throw Error("invalid");dim*=m.get(0)}
let odd=ns.filter(n=>n%2).length,key=ns.sort((a,b)=>b-a).join("")+":"+[...odddeg.values()].filter(d=>d===4).length+":"+[...odddeg.values()].filter(d=>d===6).length+":"+dim;
let ch=[0,0,0];for(let[i,n]of es)if(n%2){let[u,v,a]=E[i];if(xyz(u)[a]===3&&xyz(v)[a]===0)ch[a]^=1}
return {es,verts:[...verts],dim,key:key+":"+components+":"+extraVertices,ch:ch.reduce((a,b)=>a+b,0),odd}}
function shift(es,v){let s=xyz(v),out=0n;for(let[i,n]of es){let[u,w]=E[i],a=xyz(u).map((x,j)=>x-s[j]),b=xyz(w).map((x,j)=>x-s[j]);let k=Eid.get(key(id(...a),id(...b)));out+=BigInt(n)<<BigInt(4*k)}return out}
let seen=new Set,stats={},orb=0,total=0,modes=0,byOdd={},byCharge={};
for(let z of labels){if(seen.has(z))continue;let q=details(z),orbit=new Set(q.verts.map(v=>shift(q.es,v)));for(let w of orbit){if(!labels.has(w))throw Error("orbit missing");seen.add(w)}let st=q.verts.length/orbit.size;if(!Number.isInteger(st)||64%st)throw Error("stabilizer");let n=64/st;orb++;total+=n;modes+=n*q.dim;let k=q.key;if(!stats[k])stats[k]=[0,0,0];stats[k][0]+=n;stats[k][1]+=n*q.dim;stats[k][2]++;let o=q.odd;if(!byOdd[o])byOdd[o]=[0,0];byOdd[o][0]+=n;byOdd[o][1]+=n*q.dim;let ch=q.ch;if(!byCharge[ch])byCharge[ch]=[0,0];byCharge[ch][0]+=n;byCharge[ch][1]+=n*q.dim}
return {rootWalks:count,rootLabels:labels.size,translationOrbits:orb,total,modes,stats,byOdd,byCharge};

