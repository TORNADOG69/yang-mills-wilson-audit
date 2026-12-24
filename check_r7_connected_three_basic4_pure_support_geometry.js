// Actual pure fundamental D12 graph support coverage after simple/2-cycle connected groups.
// Every even-degree support decomposes into edge-disjoint simple cycles, each length>=4.
// For D12 remaining connected supports must have a triple of basic four loops.
const xyz=v=>[v&3,(v>>2)&3,v>>4],id=c=>c.reduce((s,x,i)=>s+((x&3)<<(2*i)),0),E=[],adj=Array.from({length:64},()=>[]),Eid=new Map;
for(let v=0;v<64;v++)for(let a=0;a<3;a++){let p=xyz(v);p[a]++;let w=id(p),e=E.length;E.push([v,w,a]);adj[v].push([w,e]);adj[w].push([v,e]);Eid.set(Math.min(v,w)*64+Math.max(v,w),e)}
const bit=e=>1n<<BigInt(e),bits=m=>{let out=[];for(let i=0;i<192;i++)if(m&bit(i))out.push(i);return out},pop=m=>{let n=0;while(m){m&=m-1n;n++}return n}
let A=[];for(let s=0;s<64;s++){function dfs(v,path,es){if(path.length===4){for(let[w,e]of adj[v])if(w===s&&path[1]<v){let ar=es.concat(e),m=ar.reduce((s,e)=>s|bit(e),0n),vm=path.reduce((s,v)=>s|bit(v),0n);A.push({ar,m,vm})}return}
for(let[w,e]of adj[v])if(w>s&&!path.includes(w))dfs(w,path.concat(w),es.concat(e));}dfs(s,[s],[])}
if(A.length!==240)throw Error('basic count');
function vconn(a,b,c){let ab=!!(a.vm&b.vm),ac=!!(a.vm&c.vm),bc=!!(b.vm&c.vm);return ab&&ac||ab&&bc||ac&&bc;}
let seen=new Set,triples=0,ct=0,dup=0;
for(let i=0;i<A.length;i++)for(let j=i+1;j<A.length;j++){if(A[i].m&A[j].m)continue;let m=A[i].m|A[j].m;for(let k=j+1;k<A.length;k++){if(m&A[k].m)continue;triples++;if(!vconn(A[i],A[j],A[k]))continue;ct++;let x=m|A[k].m;if(seen.has(x))dup++;else seen.add(x);}}
function two(m){let ar=bits(m),g=Array.from({length:64},()=>[]);for(let e of ar){let[u,v]=E[e];g[u].push([v,e]);g[v].push([u,e]);}
function complementSimple(cm){let deg=new Uint8Array(64),n=0,start=-1;for(let e of ar)if(!(cm&bit(e))){let[u,v]=E[e];deg[u]++;deg[v]++;n++;start=u}if(!n||deg.some(x=>x&&x!==2))return false;let vis=new Set([start]),stack=[start];while(stack.length){let v=stack.pop();for(let[w,e]of g[v])if(!(cm&bit(e))&&!vis.has(w)){vis.add(w);stack.push(w)}}return vis.size===n;}
for(let s=0;s<64;s++)if(g[s].length){let visited=bit(s);function go(v,vis,em,len){for(let[w,e]of g[v]){if(w===s){if(len+1>=4&&(len+1)%2===0&&complementSimple(em|bit(e)))return true;}else if(w>s&&!(vis&bit(w))&&len+1<8){if(go(w,vis|bit(w),em|bit(e),len+1))return true;}}return false;}if(go(s,visited,0n,0))return true}
return false;}
let rows=[],tab={},covered=0;for(let m of seen){if(two(m)){covered++;continue}let ar=bits(m),deg=new Uint8Array(64),ch=0;for(let e of ar){let[u,v,a]=E[e];deg[u]++;deg[v]++;if(xyz(u)[a]===3&&xyz(v)[a]===0)ch^=1<<a}
if(deg.some(x=>x&&x!==2&&x!==4&&x!==6))throw Error('degree');
let d4=deg.filter(x=>x===4).length,d6=deg.filter(x=>x===6).length,dim=2**d4*5**d6,q=pop(BigInt(ch)),tag=[d4,d6,q].join(':');tab[tag]=(tab[tag]||0)+1;rows.push({m,ar,d4,d6,q,dim});}
console.log(JSON.stringify({totalEdgeDisjointTriples:triples,connectedTriples:ct,uniqueConnected:seen.size,decompDuplicates:dup,alreadyCovered:covered,residual:rows.length,modes:rows.reduce((s,x)=>s+x.dim,0),tab}));
// Exact support orbit and compatible private-mask covariance cap. 
const C=Array.from({length:192},(_,e)=>bit(e));for(let v=0;v<64;v++)for(let a=0;a<3;a++)for(let b=a+1;b<3;b++){let x=xyz(v),y=x.slice(),z=x.slice();y[a]++;z[b]++;let f=[v*3+a,v*3+b,id(y)*3+b,id(z)*3+a],m=f.reduce((s,e)=>s|bit(e),0n);for(let e of f)C[e]|=m;}
function choose(ar){let cm=ar.map(e=>ar.reduce((s,f,i)=>s+((C[e]&bit(f))?(1<<i):0),0));let memo=new Int16Array(1<<ar.length).fill(-1),sel=new Uint16Array(1<<ar.length);memo[0]=0;function go(m){if(memo[m]>=0)return memo[m];let q=m&-m,i=31-Math.clz32(q),x=m^q,y=m&~cm[i],a=go(x),b=1+go(y);if(b>a){memo[m]=b;sel[m]=sel[y]|q}else{memo[m]=a;sel[m]=sel[x]}return memo[m]}let m=(1<<ar.length)-1;go(m);return ar.filter((_,i)=>sel[m]>>i&1)}
const map=new Map(rows.map((x,i)=>[x.m,i]));for(let x of rows){x.sel=choose(x.ar);x.ch=0;for(let e of x.ar){let[u,v,a]=E[e];if(xyz(u)[a]===3&&xyz(v)[a]===0)x.ch^=1<<a}}
const PERM=[[0,1,2],[0,2,1],[1,0,2],[1,2,0],[2,0,1],[2,1,0]],trans=[];for(let p of PERM)for(let sg=0;sg<8;sg++)for(let t=0;t<64;t++){let sh=xyz(t),f=v=>{let c=xyz(v);return id(p.map((a,j)=>sh[j]+(((sg>>j)&1)?-1:1)*c[a]))};let em=new Uint8Array(192);for(let e=0;e<192;e++){let[u,v]=E[e],a=f(u),b=f(v);em[e]=Eid.get(Math.min(a,b)*64+Math.max(a,b))}trans.push(em)}
let done=new Set,reps=[];for(let i=0;i<rows.length;i++){if(done.has(i))continue;let A=rows[i],orb=new Set;for(let t of trans){let m=A.ar.reduce((s,e)=>s|bit(t[e]),0n),j=map.get(m);if(j===undefined)throw Error("orbit");orb.add(j)}for(let j of orb)done.add(j);reps.push({...A,n:orb.size})}
console.log("orbits",reps.length,"rows",done.size);
const U=10n**12n,D=10000n,ceil=(a,b)=>(a+b-1n)/b;
const rr=[0n,5390n,5390n,5450n,5500n,5550n,5600n,5640n,5670n,5710n,5740n,5755n,5770n],rho=658048n,R=[];
for(let m=0;m<=12;m++){let a=ceil(U*rho**BigInt(2*m),1000000n**BigInt(2*m));for(let j=1;j<=m;j++){let b=ceil(U*rr[j]**BigInt(2*j)*rho**BigInt(2*(m-j)),D**BigInt(2*j)*1000000n**BigInt(2*(m-j)));if(b<a)a=b}R.push(a)}
const V={4:ceil(4n*2026n**3n*U,1000n**3n),5:ceil(5n*2026n**3n*U,1000n**3n)},F=64n*U,cap=new Map,mins=(...x)=>x.reduce((a,b)=>a<b?a:b);
function getcap(d,e,a,b,c){let k=[d,e,a,b,c].join(',');if(cap.has(k))return cap.get(k);let j=Math.max(a,b,a+b-c),x=0n;for(let t=Math.max(0,j-b);t<=Math.min(j,a);t++){let z=ceil(R[t]*R[j-t],U);if(z>x)x=z}
let z=mins(ceil(V[d]*V[e],U),ceil(F*V[e]*R[a],U*U),ceil(F*V[d]*R[b],U*U),ceil(F*F*x,U*U));cap.set(k,z);return z}
function match(A,B){let m=B.map(f=>A.reduce((s,e,i)=>s+((C[e]&bit(f))?1<<i:0),0)),owner=new Int8Array(A.length).fill(-1);let n=0;for(let j=0;j<B.length;j++){let seen=0;function go(k){let b=m[k]&~seen;while(b){let z=b&-b,i=31-Math.clz32(z);b^=z;seen|=z;if(owner[i]<0||go(owner[i])){owner[i]=k;return true}}return false}if(go(j))n++}return n}
const tot=[0n,0n,0n,0n];let count=0;
for(let A of reps){let z=0n;for(let B of rows)if(A.ch===B.ch){let a=A.sel.filter(e=>!(B.m&bit(e))),b=B.sel.filter(e=>!(A.m&bit(e)));z+=getcap(A.dim,B.dim,a.length,b.length,match(a,b));count++}tot[A.q]+=z*BigInt(A.n)}
const w=x=>ceil(x*1201n**24n,5000n**24n),out=tot.map(w);console.log(JSON.stringify({pairChecks:count,sectorTotals:out.map(String),individual:out.map((x,i)=>String(ceil(x,BigInt(i===1||i===2?3:1)))),total:String(w(tot.reduce((a,b)=>a+b,0n))),unit:'1e-12'}));
