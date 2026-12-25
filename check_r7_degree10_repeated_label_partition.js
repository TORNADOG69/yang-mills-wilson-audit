
const xyz=v=>[v%4,(v>>2)%4,v>>4],id=(x,y,z)=>((x+4)%4)+4*((y+4)%4)+16*((z+4)%4),key=(a,b)=>Math.min(a,b)*64+Math.max(a,b),E=[],adj=Array.from({length:64},()=>[]),Eid=new Map;
for(let v=0;v<64;v++)for(let a=0;a<3;a++){let p=xyz(v);p[a]++;let w=id(...p),i=E.length,c=1n<<BigInt(4*i);E.push([v,w,a]);Eid.set(key(v,w),i);adj[v].push([w,i,c]);adj[w].push([v,i,c])}

const N=10,Ds=Array.from({length:64},(_,v)=>xyz(v).reduce((s,x)=>s+Math.min(x,4-x),0)),labels=new Set,counts=new Uint8Array(192),path=new Uint8Array(N);let walks=0;
let f=id(1,0,0),i=Eid.get(key(0,f));for(let ff of [id(2,0,0),id(1,1,0)]){let ii=Eid.get(key(f,ff));counts[i]=counts[ii]=1;path[0]=i;path[1]=ii;function dfs(v,prev,d,rep){if(Ds[v]>N-d)return;if(d===N){if(v===0&&prev!==f&&rep>=1){let z=0n;for(let j=0;j<N;j++)z+=1n<<BigInt(4*path[j]);labels.add(z.toString(16));walks++}return}for(let[w,e]of adj[v])if(w!==prev&&Ds[w]<=N-d-1){let n=counts[e];counts[e]++;path[d]=e;dfs(w,v,d+1,rep+(n!==0));counts[e]--}}dfs(ff,f,2,0);counts[i]=counts[ii]=0}
function assert(x,m){if(!x)throw Error(m)}
const shift=Array.from({length:64},(_,v)=>{let s=xyz(v);return E.map(([a,b])=>{let x=xyz(a).map((z,k)=>z-s[k]),y=xyz(b).map((z,k)=>z-s[k]);return Eid.get(key(id(...x),id(...y)))})});
function details(k){let z=BigInt("0x"+k),es=[],verts=new Set,vg=Array.from({length:64},()=>[]),ns=[];for(let i=0;i<192;i++){let n=Number((z>>BigInt(4*i))&15n);if(!n)continue;es.push([i,n]);let[u,v]=E[i];verts.add(u);verts.add(v);vg[u].push([v,i,n]);vg[v].push([u,i,n]);ns.push(n)}
let dim=1;for(let v of verts){let m=new Map([[0,1]]);for(let [u,e,n]of vg[v]){let q=new Map;for(let[j,c]of m)for(let k=Math.abs(j-n);k<=j+n;k+=2)q.set(k,(q.get(k)||0)+c);m=q}assert(m.get(0)>0,"invalid label");dim*=m.get(0)}
let q=0;for(let [e,n]of es)if(n%2){let[u,v,a]=E[e];if(xyz(u)[a]===3&&xyz(v)[a]===0)q^=1<<a}
return {es,verts:[...verts],vg,dim,q,ns:ns.sort((a,b)=>b-a).join("")}}
function translate(es,v){let z=0n;for(let[e,n]of es)z+=BigInt(n)<<BigInt(4*shift[v][e]);return z.toString(16)}
// canonical simple cycles inside occupied graph, sorted mask, by length4/6 only
function cycles(q,L){let out=[];for(let s of q.verts){function rec(path,ee){let u=path.at(-1);if(path.length===L){for(let[v,e]of q.vg[u])if(v===s&&path[1]<u){out.push(ee.concat(e))}return}for(let[v,e]of q.vg[u])if(v>s&&!path.includes(v))rec(path.concat(v),ee.concat(e))}rec([s],[])}return out}
function isCycle(edges){if(edges.length<4)return false;let g=new Map;for(let e of edges){let [u,v]=E[e];if(!g.has(u))g.set(u,[]);if(!g.has(v))g.set(v,[]);g.get(u).push(v);g.get(v).push(u)}if([...g.values()].some(a=>a.length!==2))return false;let seen=new Set,go=[g.keys().next().value];while(go.length){let u=go.pop();if(seen.has(u))continue;seen.add(u);go.push(...g.get(u))}return seen.size===g.size}
function classify(q){let nMax=q.es.reduce((s,x)=>Math.max(s,x[1]),0);assert(nMax<=2,"D10 max label");let doubled=q.es.filter(([e,n])=>n===2).map(x=>x[0]);for(let c of cycles(q,4)){if(!doubled.every(e=>c.includes(e)))continue;let leftover=q.es.filter(([e,n])=>n-(c.includes(e)?1:0)>0).map(x=>x[0]);if(isCycle(leftover)&&leftover.length===6)return "pair-top";}
if(doubled.length===1){let e=doubled[0],uv=E[e].slice(0,2),oe=q.es.filter(([e,n])=>n===1).map(x=>x[0]),g=new Map;for(let f of oe){let[u,v]=E[f];if(!g.has(u))g.set(u,[]);if(!g.has(v))g.set(v,[]);g.get(u).push(v);g.get(v).push(u)}if([...g.values()].every(x=>x.length===2)&&g.has(uv[0])&&g.has(uv[1])){let seen=new Set,go=[uv[0]];while(go.length){let v=go.pop();if(seen.has(v))continue;seen.add(v);go.push(...g.get(v));}if(seen.size===4&&!seen.has(uv[1])&&g.size===8)return "barbell";}}
return "other";}
function topo(q){let br=q.verts.filter(v=>q.vg[v].length!==2),idx=new Map(br.map((v,i)=>[v,i])),seen=new Set,paths=[];for(let v of br)for(let [w,e,n]of q.vg[v])if(!seen.has(e)){seen.add(e);let prev=v,u=w,l=1;while(!idx.has(u)){let ns=q.vg[u],next=ns.find(x=>x[0]!==prev);assert(next&&next[2]===n,"path labels");seen.add(next[1]);prev=u;u=next[0];l++}paths.push([idx.get(v),idx.get(u),n,l])}assert(seen.size===q.es.length,"collapse all edges");
let best=null,ids=br.map((_,i)=>i);function rec(p,rem){if(!rem.length){let s=paths.map(([u,v,n,l])=>Math.min(p[u],p[v])+":"+Math.max(p[u],p[v])+":"+n+":"+l).sort().join("|");if(best===null||s<best)best=s;return}for(let i=0;i<rem.length;i++)rec(p.concat(rem[i]),rem.slice(0,i).concat(rem.slice(i+1)))}rec([],ids);return best}
const perms=[[0,1,2],[0,2,1],[1,0,2],[1,2,0],[2,0,1],[2,1,0]],rot=[];for(let p of perms)for(let b=0;b<8;b++){let V=Array.from({length:64},(_,v)=>id(...p.map((i,j)=>((b>>j)&1?-1:1)*xyz(v)[i])));rot.push({V,em:E.map(([u,v])=>Eid.get(key(V[u],V[v])))})}
let seen=new Set,stats={},byClass={},byOdd={},byTopo={},reps=[];for(let z of labels){if(seen.has(z))continue;let q=details(z),orb=new Set;
for(let {V,em}of rot){let es=q.es.map(([e,n])=>[em[e],n]);for(let v of q.verts)orb.add(translate(es,V[v]))}
for(let x of orb)if(labels.has(x))seen.add(x);
let n=64*orb.size/q.verts.length;assert(Number.isInteger(n),"orbit count");let cl=classify(q),key=cl+":"+q.ns,odd=q.es.filter(([e,n])=>n%2).length;
for(let [M,k]of [[stats,key],[byClass,cl],[byOdd,odd]]){let a=M[k]||(M[k]=[0,0,0]);a[0]+=n;a[1]+=n*q.dim;a[2]++}
if(cl!=="pair-top"){let t=topo(q),k=cl+":"+t+":"+q.dim,arr=byTopo[k]||(byTopo[k]=[0,0,0]);arr[0]+=n;arr[1]+=n*q.dim;arr[2]++;if(cl==="other")reps.push({es:q.es,q:q.q,dim:q.dim,n,cl,t})}}
assert(seen.size===labels.size,"orbit partition");
console.log(JSON.stringify({walks,rootLabels:labels.size,stats,byClass,byOdd,byTopo,reps}));
