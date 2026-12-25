# Exact degree-eight support partition on periodic 3³ SU(2)
Proof author exact graph census; independent review requested. No full seed conclusion.
Total degree D=sum edge highest weights n. At each vertex gauge invariance requires even sum, so odd-degree edge support is Eulerian. For D8 the odd edge count can be 0,4,6,8; 2 impossible, odd excluded by total degree even. With ≤8 odd edges, cycle decomposition either simple length4/6/8, or two cycles 3+3 (D6), 3+5 or4+4 (D8); three cycles min9. Pure fundamental support rank product at vertices degree2 rank1, degree4 rank2, no higher vertex. Enumeration exact simple paths min vertex and orientation; edge-disjoint unions unique by support mask; each cycle length counts and winding mod2 from net displacement.
If odd count0, even labels sum8, support has min degree2 (no singleton nontrivial spin at leaf). Only all-adjoint (n2) 4-cycles; triangle with n uneven fails equal bivalent labels.
If odd count4, base square, excess4. No unused chord between square vertices on 3-torus; no isolated edge attaching outside; only two n2 edges forming path length2 via new vertex joining square endpoints (wrap detour along any edge). n3 upgrade without n2 support breaks bivalent equality, and one n2 cannot form a chord in square. Endpoints 1,1,2 unique invariant, new vertex 2,2 unique.
If odd count6, excess2. One n3 upgrade requires both endpoints odd-degree4; simple6 no such vertices and two winding3 lines intersect at most one vertex. Thus only unused n2 chord with endpoints in odd support. Endpoint rank 1 for (1,1,2), 3 for (1,1,1,1,2); unchanged rank2 at any other degree4 vertex. Exact census finds no rank>1 among such mixed supports.
Odd count8 all n1.
Results support/mode counts:
simple8 neutral 5427 (5022 nonplanar two thin axes,405 planar); each double charge4320 (4212 thin along nonwinding axis,108 planar).
3+5 neutral 2268 supports/modes; each double1728 supports/2376 modes (1080 disjoint,648 one vertex shared).
4+4 neutral2754 supports/3564 modes.
4+n2 path neutral324; 6+n2 chord neutral972 and each double270; adj4 neutral81.
No other labels. Exact JS follows.
```js
const id=(x,y,z)=>((x+3)%3)+3*((y+3)%3)+9*((z+3)%3),xyz=v=>[v%3,Math.floor(v/3)%3,Math.floor(v/9)],adj=Array.from({length:27},()=>[]),E=[];
for(let v=0;v<27;v++)for(let a=0;a<3;a++){let p=xyz(v);p[a]++;let w=id(...p),i=E.length;E.push([v,w,a]);adj[v].push([w,i,a,1]);adj[w].push([v,i,a,-1])}
let all={};
for(let L=3;L<=8;L++){let out=[];for(let v=0;v<27;v++){function rec(w,path,es,disp){if(path.length===L){for(let [u,e,a,d]of adj[w])if(u===v&&path[1]<w){let D=disp.slice();D[a]+=d;let q=D.reduce((q,x,i)=>q^((Math.abs(x/3)%2)<<i),0);out.push({path,es:es.concat(e),q})}return}for(let[u,e,a,d]of adj[w])if(u>v&&!path.includes(u)){let D=disp.slice();D[a]+=d;rec(u,path.concat(u),es.concat(e),D)}}rec(v,[v],[],[0,0,0]);}all[L]=out}
const count=(a,f)=>a.reduce((s,x)=>(s[f(x)]=(s[f(x)]||0)+1,s),{});for(let L in all)console.log("degree",L,count(all[L],x=>x.q),all[L].length);
let p=[];for(let i=0;i<all[3].length;i++)for(let j=0;j<i;j++){let a=all[3][i],b=all[3][j];if(a.es.some(e=>b.es.includes(e)))throw Error("3 lines shared edge");p.push({q:a.q^b.q,common:a.path.some(v=>b.path.includes(v))})}
console.log("D6 two line pairs",count(p,x=>x.q+";"+(x.common?"shared":"disjoint")));

const modes={};for(let a of all[8]){let n=[0,0,0];for(let e of a.es)n[E[e][2]]++;let t=[];for(let i=0;i<3;i++){let cs=new Set(a.path.map(v=>xyz(v)[i]));if(cs.size===2&&n[i]===2)t.push(i)}let k=a.q+";"+n.sort((a,b)=>a-b).join(",")+";thin="+t.length;modes[k]=(modes[k]||0)+1}console.log(modes);

const mask=es=>es.reduce((m,e)=>m|(1n<<BigInt(e)),0n), bit=e=>1n<<BigInt(e),deg=es=>{let d=Array(27).fill(0);for(let e of es){d[E[e][0]]++;d[E[e][1]]++}return d},Q8=new Map,Q6=new Map,rank=(d)=>d.reduce((p,n)=>p*(n===4?2:1),1);
for(let a of all[8])Q8.set(mask(a.es),{es:a.es,q:a.q,kind:"simple8",rank:1});
for(let [l,m]of [[3,5],[4,4]])for(let i=0;i<all[l].length;i++)for(let j=l===m?i+1:0;j<all[m].length;j++){let a=all[l][i],b=all[m][j];if(a.es.some(e=>b.es.includes(e)))continue;let es=a.es.concat(b.es),key=mask(es),d=deg(es),v={es,q:a.q^b.q,kind:l+"+"+m,rank:rank(d)};if(Q8.has(key)){let p=Q8.get(key);if(p.rank!==v.rank||p.q!==v.q)throw Error("conflict");p.kind="multi";}else Q8.set(key,v)}
for(let a of all[6])Q6.set(mask(a.es),{es:a.es,q:a.q});for(let i=0;i<all[3].length;i++)for(let j=0;j<i;j++){let a=all[3][i],b=all[3][j],es=a.es.concat(b.es);Q6.set(mask(es),{es,q:a.q^b.q})}
let out={};function add(k,q,r){let p=out[k+";"+q]||[0,0];p[0]++;p[1]+=r;out[k+";"+q]=p}
for(let a of Q8.values())add(a.kind,a.q,a.rank);
for(let a of all[4]){let A=new Set(a.path);for(let v=0;v<27;v++)if(!A.has(v)){let c=adj[v].filter(([w])=>A.has(w));for(let i=0;i<c.length;i++)for(let j=i+1;j<c.length;j++){if(c[i][0]===c[j][0])continue;add("4+n2path",0,1)}}}
for(let a of Q6.values()){let d=deg(a.es),M=mask(a.es);for(let e=0;e<E.length;e++){if(M&bit(e))continue;let [u,v]=E[e];if(!d[u]||!d[v])continue;let r=rank(d);if(d[u]===4)r=r/2*3;if(d[v]===4)r=r/2*3;add("6+n2chord",a.q,r)}}
for(let a of all[4])add("adj4",0,1);
console.log("D8 support/mode by kind",out);

```