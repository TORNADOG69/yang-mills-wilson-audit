# Odd 3³ provisional full degree8 support classification and exact geometry
25 Dec 2026. Finite actual PW Haar geometry only, no covariance estimate, finite seed or continuum claim.

Total twice-spin degree8. Odd-label support Eulerian with even size 0,4,6,8 (min cycle3; 2 impossible). 
- Zero odd: all labels even, divide by2; degree4 support must elementary square each n2. Three-edge winding triangle with one raised label n4 fails degree2 invariant; extra edge cannot avoid leaf (no chord). 81 neutral.
- Four odd: simple elementary square. Four remaining label units cannot raise existing label(s) alone (degree2 mismatch) or add one n2/n4 edge (no chord), including mixed raise+edge. Only two distinct n2 edges forming a path via external vertex between existing square endpoints; isolated even edges or two-edge cycle forbidden. Exact graph census 324 neutral, the reverse wrap path of each adjacent square side. Each intermediate vertex degree2 equal labels2; endpoints 1⊗1→2 multiplicity1.
- Six odd: simple6 or two disjoint-edge winding triangles. Remaining2 units either raise one odd edge n3 (fails equality at least one degree2 endpoint; two triangles share at most one vertex), or add one n2 chord between existing vertices. Exact census simple6 chords 810 neutral,216 per double; two disjoint winding triangles chord counts neutral162,54 per double; shared triangle pair no chord. Chord endpoints 1⊗1→2 multiplicity1.
- Eight odd: pure fundamental. Eulerian decomposes one simple8, or disjoint-edge 3+5,4+4 (three cycles require≥9). Exact graph census confirms two constituent cycles share at most one vertex. Hence union support unique decomposition, with one scalar Haar mode if vertices disjoint, two orthonormal singlets if one vertex shared.

Counts per neutral / each double center charge:
simple8 5427/4320
W3×D5 disjoint vertex 2268/1080
W3×D5 shared vertex supports 0/648 (2 modes)
P4×P4 disjoint 1944/0
P4×P4 shared vertex supports 810/0 (2 modes)
simple6+n2 chord 810/216
dual winding triangle+n2 chord 162/54
square+reverse-wrap adjoint 324/0
adjoint elementary P4 81/0
TOTAL modes neutral12636, each double6966, total33534. No single/triple by degree parity. This is geometry and invariant multiplicity only; actual Wilson covariance of each family remains open. 
Standalone exact enumeration source follows; all simple-cycle counts and charge lift logic identical to root D7 census.
```js
const n=3,N=27,d=3,id=p=>p.reduce((v,x,i)=>v+((x+n)%n)*n**i,0),xyz=v=>Array.from({length:d},(_,i)=>Math.floor(v/n**i)%n),adj=Array.from({length:N},()=>[]),E=[];
const mask=es=>es.reduce((m,e)=>m|(1n<<BigInt(e)),0n);
for(let v=0;v<N;v++)for(let a=0;a<d;a++){let p=xyz(v);p[a]++;let w=id(p),e=E.length;E.push([v,w,a]);adj[v].push([w,e,a,1]);adj[w].push([v,e,a,-1])}
function cycles(L){let out=[];for(let v=0;v<N;v++){function go(w,path,es,disp){if(path.length===L){for(let[u,e,a,s]of adj[w])if(u===v&&path[1]<w){let D=disp.slice();D[a]+=s;if(!D.every(x=>x%3===0))throw Error('disp');let q=D.reduce((q,x,i)=>q^((Math.abs(x/3)%2)<<i),0),els=es.concat(e);out.push({path,es:els,m:mask(els),q})}return}for(let[u,e,a,s]of adj[w])if(u>v&&!path.includes(u)){let D=disp.slice();D[a]+=s;go(u,path.concat(u),es.concat(e),D)}}go(v,[v],[],[0,0,0])}if(new Set(out.map(x=>String(x.m))).size!==out.length)throw Error('duplicate');return out}
let c3=cycles(3),c4=cycles(4),c5=cycles(5),c6=cycles(6),c8=cycles(8);let cnt={};
function add(k){cnt[k]=(cnt[k]||0)+1}
for(let a of c3)for(let b of c5)if(!(a.m&b.m))add("35:"+a.path.filter(v=>b.path.includes(v)).length+":"+(a.q^b.q));
for(let i=0;i<c4.length;i++)for(let j=0;j<i;j++){let a=c4[i],b=c4[j];if(!(a.m&b.m))add("44:"+a.path.filter(v=>b.path.includes(v)).length+":"+(a.q^b.q))}
let six=[];for(let a of c6)six.push({path:a.path,m:a.m,q:a.q,k:"simple"});for(let i=0;i<c3.length;i++)for(let j=0;j<i;j++){let a=c3[i],b=c3[j];if(!(a.m&b.m))six.push({path:[...new Set([...a.path,...b.path])],m:a.m|b.m,q:a.q^b.q,k:a.path.some(x=>b.path.includes(x))?"shared33":"disj33"})}
for(let a of six)for(let e=0;e<E.length;e++){let [u,v]=E[e];if(a.path.includes(u)&&a.path.includes(v)&&!(a.m&(1n<<BigInt(e))))add("6chord:"+a.k+":"+a.q)}
for(let a of c4)for(let e=0;e<E.length;e++)for(let f=0;f<e;f++){if(a.m&((1n<<BigInt(e))|(1n<<BigInt(f))))continue;let [u,v]=E[e],[w,z]=E[f];let shared=[u,v].filter(x=>x===w||x===z);if(shared.length!==1||a.path.includes(shared[0]))continue;let x=u===shared[0]?v:u,y=w===shared[0]?z:w;if(a.path.includes(x)&&a.path.includes(y))add("4path:"+a.q)}
console.log(JSON.stringify({simple8:c8.reduce((o,a)=>(o[a.q]=(o[a.q]||0)+1,o),{}),cnt}));
```
Exact output: {"simple8":{"0":5427,"3":4320,"5":4320,"6":4320},"cnt":{"35:1:3":648,"35:1:5":648,"35:0:0":2268,"35:0:5":1080,"35:0:3":1080,"35:1:6":648,"35:0:6":1080,"44:1:0":810,"44:0:0":1944,"6chord:simple:0":810,"6chord:simple:3":216,"6chord:simple:5":216,"6chord:simple:6":216,"6chord:disj33:0":162,"6chord:disj33:6":54,"6chord:disj33:5":54,"6chord:disj33:3":54,"4path:0":324}}.

Provisional D9 geometry follow-up from independent exact raw support union census (no covariance): all odd9 supports deduplicated across simple9, edge-disjoint3+6/4+5/3+3+3 decompositions; Haar modes per support product Catalan factors 1,2,5 for valence2,4,6. Per single30,198 supports34,302 modes, triple18,891 supports22,077 modes. Pure-simple modes per single16,776,triple14,760. Some union supports admit both 36 and45 decompositions (648 modes/single), counted once by mask. Odd7+n2 chord: per single2700 simple7 support modes and864 W3+P4 support modes (existing degree4 node gives2 singlets or attached n2 gives3). Odd5+4 budget: only two n2 edges forming length2 path via external vertex, per single540; unique D5 chord n4 incompatible 1⊗1, raised n3 can't have both endpoints repaired by a distinct single chord. Odd3+6: three n3 edges winding triangle all raised9/single; n2 winding triangle edge-disjoint, sharing vertex gives2 singlets, contributes288/single; three n2 edges forming length3 adjoint detour between two W vertices via external interiors gives108/single. Other mixtures fail bivalent equality/leaf; an external vertex cannot neighbor two line vertices. Provisional total D9 modes per single38,811, triple22,077. Geometry only; no omitted-covariance closure.
