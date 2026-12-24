
const xyz=v=>[v%4,(v>>2)%4,v>>4],id=(x,y,z)=>((x+4)%4)+4*((y+4)%4)+16*((z+4)%4),key=(a,b)=>Math.min(a,b)*64+Math.max(a,b),E=[],adj=Array.from({length:64},()=>[]),Eid=new Map;
for(let v=0;v<64;v++)for(let a=0;a<3;a++){let p=xyz(v);p[a]++;let w=id(...p),i=E.length,c=1n<<BigInt(4*i);E.push([v,w,a]);Eid.set(key(v,w),i);adj[v].push([w,i,c]);adj[w].push([v,i,c])}

const N=12,Ds=Array.from({length:64},(_,v)=>xyz(v).reduce((s,x)=>s+Math.min(x,4-x),0)),labels=new Set,counts=new Uint8Array(192),path=new Uint8Array(N);let walks=0;
for(let [f,i]of adj[0]){counts[i]=1;path[0]=i;function dfs(v,prev,d,rep){if(Ds[v]>N-d)return;if(d===N){if(v===0&&prev!==f&&rep){let z=0n;for(let j=0;j<N;j++)z+=1n<<BigInt(4*path[j]);labels.add(z.toString(16));walks++}return}for(let[w,e]of adj[v])if(w!==prev&&Ds[w]<=N-d-1){let n=counts[e];counts[e]++;path[d]=e;dfs(w,v,d+1,rep||n!==0);counts[e]--}}dfs(f,0,1,false);counts[i]=0}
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
function classify(q){let nMax=q.es.reduce((x,[e,n])=>Math.max(x,n),0),odd=q.es.filter(([e,n])=>n%2).length;
if(q.verts.every(v=>q.vg[v].length===2))return "high-simple";
if(odd===10&&nMax===2&&q.verts.length===10)return "row10-base";
if(nMax<=2){let doubled=q.es.filter(([e,n])=>n===2).map(x=>x[0]);for(let L of [4,6])for(let c of cycles(q,L)){if(!doubled.every(e=>c.includes(e)))continue;let leftover=q.es.filter(([e,n])=>n-(c.includes(e)?1:0)>0).map(x=>x[0]);if(isCycle(leftover))return odd===10?"row10-extra-pair":"pair-top"}}
if(odd===10&&nMax===2)return "row10-other";
if(nMax===2&&odd===8){let ee=q.es.filter(([e,n])=>n===2).map(x=>x[0]),oe=q.es.filter(([e,n])=>n===1).map(x=>x[0]);if(ee.length===2){let uv=E[ee[0]].slice(0,2),ab=E[ee[1]].slice(0,2),mid=uv.find(v=>ab.includes(v)),ov=new Set(oe.flatMap(e=>E[e].slice(0,2)));if(mid!==undefined&&!ov.has(mid)){let ends=uv.concat(ab).filter(v=>v!==mid);if(ends.every(v=>ov.has(v))&&(()=>{let g=new Map;for(let e of oe){let[u,v]=E[e];if(!g.has(u))g.set(u,[]);if(!g.has(v))g.set(v,[]);g.get(u).push(v);g.get(v).push(u)}if([...g.values()].some(x=>x.length!==2))return false;let seen=new Set,go=[ends[0]];while(go.length){let u=go.pop();if(seen.has(u))continue;seen.add(u);go.push(...g.get(u))}return seen.size===4&&!seen.has(ends[1])})())return "barbell2"}}}
let c4=cycles(q,4);for(let i=0;i<c4.length;i++)for(let j=i;j<c4.length;j++)for(let k=j;k<c4.length;k++){let m=new Map;for(let e of c4[i].concat(c4[j],c4[k]))m.set(e,(m.get(e)||0)+1);if(q.es.every(([e,n])=>m.get(e)===n))return "triple-four"}
return "remaining";
}
function topo(q){let br=q.verts.filter(v=>q.vg[v].length!==2),idx=new Map(br.map((v,i)=>[v,i])),seen=new Set,paths=[];for(let v of br)for(let [w,e,n]of q.vg[v])if(!seen.has(e)){seen.add(e);let prev=v,u=w,l=1;while(!idx.has(u)){let ns=q.vg[u],next=ns.find(x=>x[0]!==prev);assert(next&&next[2]===n,"path labels");seen.add(next[1]);prev=u;u=next[0];l++}paths.push([idx.get(v),idx.get(u),n,l])}assert(seen.size===q.es.length,"collapse all edges");
let best=null,ids=br.map((_,i)=>i);function rec(p,rem){if(!rem.length){let s=paths.map(([u,v,n,l])=>Math.min(p[u],p[v])+":"+Math.max(p[u],p[v])+":"+n+":"+l).sort().join("|");if(best===null||s<best)best=s;return}for(let i=0;i<rem.length;i++)rec(p.concat(rem[i]),rem.slice(0,i).concat(rem.slice(i+1)))}rec([],ids);return best}
let seen=new Set,stats={},byClass={},byOdd={},byTopo={},reps=[];for(let z of labels){if(seen.has(z))continue;let q=details(z),orb=new Set(q.verts.map(v=>translate(q.es,v)));for(let x of orb){assert(labels.has(x),"missing orbit");seen.add(x)}let stab=q.verts.length/orb.size;assert(Number.isInteger(stab)&&64%stab===0,"stabilizer");let n=64/stab,cl=classify(q),key=cl+":"+q.ns,odd=q.es.filter(([e,n])=>n%2).length;for(let [M,k]of [[stats,key],[byClass,cl],[byOdd,odd]]){let a=M[k]||(M[k]=[0,0,0]);a[0]+=n;a[1]+=n*q.dim;a[2]++}if(cl==="row10-extra-pair"||cl==="row10-other"){let t=topo(q),k=cl+":"+t+":"+q.dim,arr=byTopo[k]||(byTopo[k]=[0,0,0]);arr[0]+=n;arr[1]+=n*q.dim;arr[2]++;reps.push({es:q.es,q:q.q,dim:q.dim,n,cl,t})}}
assert(seen.size===labels.size,"orbit partition");
console.log(JSON.stringify({walks,rootLabels:labels.size,stats,byClass,byOdd,byTopo,reps}));
