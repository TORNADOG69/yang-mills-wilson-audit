# Exact parity affine cycle space high-label forest tail for four external endpoints
Author analytic+directed exact arithmetic; independent audit requested. This is actual normalized 2D open diagonal bound, not yet full same-bond covariance.
Prior NB support census through D10 unchanged (admissible ranks, exact low label forest penalty). For high D>=11 replace crude NB walk count entirely. Each odd parity mask m has boundary = four marked endpoint sites and seam charge q (same as edge highest weights mod2), with 2^10=1024 masks per external placement. For fixed parity mask choose spanning tree on full 3×3 spatial graph maximizing number odd edges, i.e. greedy include odd edges first then other edges. Number odd edges in tree = rank f of odd subgraph, its total edges8, chord size10. Let o=#odd edges. The tree has 8−f even, f odd; chords 10−o+f even, o−f odd. Gauge fit this tree to identity. Evaluation trace on covariant spin tensor (dim16) times chord Peter-Weyl finite band is ≤16∏chord(n+1)^2, independently of actual label admissibility; padding unused tree edges n=0 is harmless. Sum over ALL n≥0 of specified parity (dropping triangle constraints safely). Weighted by r1^(2n) since r_n≤r1^n. 
Generating coefficient count product
tree even: 1/(1-z²), tree odd: z/(1-z²), chord even: (1+6z²+z⁴)/(1-z²)^3, chord odd: 4z(1+z²)/(1-z²)^3.
Raise to counts above, multiply by16 and number masks of same (q,o,f). Exact positive integer coefficients through D24; beyond use closed rational evaluation at z=.2 and ratio (r1²/.2)^25. No infinite floating truncation. Charge-resolved high tail summing exact parity mask classes:
max all four charge sum over endpoint orbit D>=11 <.000012365747 (old NB tail .001228198, about 99× sharper);
max single seam class D>=11 <.000006556625. 
Combine exact D<=10 label census with each seam charge separately. Maximum across 5 external site orbits and 4 charge classes D>=3 .000929284770; D>=4 .000276597889; D>=5 .000276597889; D>=6 .000079655529; D>=7 .000079655529; D>=8 .000007194364. Note even/odd parity fixes which D appear. Tables printed by checker. For low D>=3, D3 leading supports may be projected explicitly then use D>=4 tail (M sqrt(.0002766)≈.0446). For D>=5 tail after exact D2-D4 low projection, same cap; charge parity often much smaller. New tail allows actual low path projections to be attempted; same-bond correlation not yet proved. Method extends to any fixed external spin labels via external tensor dimension and parity constraints (even endpoint case needs admissibility of low labels separately).
Exact standalone replay:
```js
const id=(x,y)=>(x+3)%3+3*((y+3)%3),xy=v=>[v%3,Math.floor(v/3)],adj=Array.from({length:9},()=>[]),E=[];
for(let v=0;v<9;v++)for(let a=0;a<2;a++){let p=xy(v);p[a]++;let w=id(...p),i=E.length;E.push([v,w,a]);adj[v].push([w,i]);adj[w].push([v,i])}
const low=10,N=42,add=e=>1n<<BigInt(4*e),r=.2402,z=.125;
const Q=10n**30n,ce=(a,b)=>(a+b-1n)/b,P=x=>{let[a,b=""]=String(x).split(".");return BigInt(a||"0")*Q+BigInt((b+"0".repeat(30)).slice(0,30))},mul=(a,b)=>ce(a*b,Q),pow=(a,n)=>{let p=Q;while(n--)p=mul(p,a);return p},num=x=>Number(x)/Number(Q);

let cyc=Array.from({length:low+1},()=>new Set),pc=new Map;for(let s=0;s<9;s++){let paths=Array.from({length:9},()=>Array.from({length:low+1},()=>new Set));function rec(v,prev,code,l,first){if(l){paths[v][l].add(code);if(v===s&&l>=3&&prev!==first)cyc[l].add(code)}if(l===low)return;for(let[w,e]of adj[v])if(w!==prev)rec(w,v,code+add(e),l+1,l?first:w)}rec(s,-1,0n,0,-1);for(let v=0;v<9;v++)pc.set(s*9+v,paths[v])}
function pen(code,ext){let ed=[],deg=Array(9).fill(0),lab=Array.from({length:9},()=>[]);for(let i=0;i<18;i++){let n=Number((code>>BigInt(4*i))&15n);if(n){ed.push([i,n]);let[u,v]=E[i];deg[u]+=n;deg[v]+=n;lab[u].push(n);lab[v].push(n)}}for(let v of ext){deg[v]++;lab[v].push(1)}
function inv(ns){let d=[1];for(let n of ns){let out=Array(d.length+n).fill(0);for(let j=0;j<d.length;j++)if(d[j])for(let k=Math.abs(j-n);k<=j+n;k+=2)out[k]+=d[j];d=out}return d[0]||0}
let rank=lab.reduce((a,b)=>a*inv(b),1);if(!rank)return 0;
ed.sort((a,b)=>b[1]-a[1]);let ds=Array.from({length:9},(_,i)=>i),rt=i=>{while(ds[i]!==i)i=ds[i];return i},p=1;for(let[i,n]of ed){let[u,v]=E[i],a=rt(u),b=rt(v);if(a!==b)ds[a]=b;else p*=(n+1)**2}return p===1?rank:16*p}
let D=adj.flatMap((row,u)=>row.map(([v])=>[u,v])),NB=D.map(([u,v])=>D.map(([a,b],j)=>a===v&&b!==u?j:-1).filter(i=>i>=0)),AA=new Map,cc=Array(N+1).fill(0n);
for(let s=0;s<9;s++){let x=D.map(([u])=>u===s?1n:0n),a=Array.from({length:9},()=>Array(N+1).fill(0n));for(let l=1;l<=N;l++){if(l>1){let y=x.map(()=>0n);for(let i=0;i<36;i++)for(let j of NB[i])y[j]+=x[i];x=y}for(let j=0;j<36;j++)a[D[j][1]][l]+=x[j]}for(let v=0;v<9;v++)AA.set(s*9+v,a[v])}
let mat=Array.from({length:36},(_,i)=>Array.from({length:36},(_,j)=>i===j?1n:0n));for(let l=1;l<=N;l++){let y=mat.map(r=>r.map(()=>0n));for(let i=0;i<36;i++)for(let j=0;j<36;j++)if(mat[i][j])for(let k of NB[j])y[i][k]+=mat[i][j];mat=y;cc[l]=mat.reduce((s,r,i)=>s+r[i],0n)/3n}
let reps=new Map,ts=[];for(let t=0;t<9;t++)for(let g=0;g<4;g++)for(let p of [[0,1],[1,0]]){let d=xy(t);ts.push(v=>id(...p.map((a,i)=>d[i]+((g>>i)&1?-1:1)*xy(v)[a])))}
for(let a=0;a<9;a++)for(let b=a+1;b<9;b++)for(let c=b+1;c<9;c++)for(let d=c+1;d<9;d++){let e=[a,b,c,d],k=Math.min(...ts.map(f=>e.reduce((s,v)=>s+(1<<f(v)),0)));if(!reps.has(k))reps.set(k,e)}
for(let ext of reps.values()){let [a,b,c,d]=ext,rows=Array.from({length:low+1},()=>new Set),aa=Array(N+1).fill(0n);for(let [u,v,w,x]of [[a,b,c,d],[a,c,b,d],[a,d,b,c]]){let A=pc.get(u*9+v),B=pc.get(w*9+x),Ac=AA.get(u*9+v),Bc=AA.get(w*9+x);for(let l=2;l<=N;l++)for(let k=1;k<l;k++)aa[l]+=Ac[k]*Bc[l-k];for(let l=2;l<=low;l++)for(let k=1;k<l;k++)for(let f of A[k])for(let g of B[l-k])rows[l].add(f+g)}
for(let l=2;l<=low;l++)for(let k=3;k<l;k++)for(let f of cyc[k])for(let g of rows[l-k])rows[l].add(f+g);
let pens=Array.from({length:4},()=>Array(low+1).fill(0));for(let d=0;d<=low;d++)for(let v of rows[d]){let q=0;for(let i=0;i<18;i++)if((v>>BigInt(4*i))&1n){let [a,b,j]=E[i];if(Math.abs(xy(a)[j]-xy(b)[j])===2)q^=1<<j}pens[q][d]+=pen(v,ext)}
let counts=new Map,ep=ext.reduce((p,v)=>p^(1<<v),0);
for(let m=0;m<(1<<18);m++){let p=0,q=0,o=0;for(let i=0;i<18;i++)if(m>>i&1){let[u,v,a]=E[i];p^=(1<<u)^(1<<v);if(Math.abs(xy(u)[a]-xy(v)[a])===2)q^=1<<a;o++}if(p!==ep)continue;
let ds=Array.from({length:9},(_,i)=>i),find=v=>{while(ds[v]!==v)v=ds[v];return v},f=0;for(let i=0;i<18;i++)if(m>>i&1){let[a,b]=E[i],x=find(a),y=find(b);if(x!==y){ds[x]=y;f++}}
let key=q+","+o+","+f;counts.set(key,(counts.get(key)||0)+1)}
if([...counts.values()].reduce((a,b)=>a+b,0)!==1024)throw Error("parity dimension");
let high=Array(4).fill(0n),T=24,X=P(".2"),D=Q*Q-X*X,ratio=ce(P(".2402")**2n,X),factors=[ce(Q**3n,D),ce(X*Q**2n,D),ce((Q**4n+6n*X*X*Q*Q+X**4n)*Q**3n,D**3n),ce(4n*X*(Q*Q+X*X)*Q**4n,D**3n)];
for(let [key,count]of counts){let[q,o,f]=key.split(",").map(Number),ns=[8-f,f,10-o+f,o-f],g=Array(T+1).fill(0n);g[0]=1n;for(let k=0;k<4;k++)for(let j=0;j<ns[k];j++){let h=g.map(()=>0n);for(let d=0;d<=T;d++)if(g[d])for(let n=k%2;n+d<=T;n+=2)h[d+n]+=g[d]*BigInt(k<2?1:(n+1)**2);g=h}let lo=0n,F=Q;for(let d=11;d<=T;d++)lo+=g[d]*pow(P(".2402"),2*d);for(let k=0;k<4;k++)F=mul(F,pow(factors[k],ns[k]));high[q]+=16n*BigInt(count)*(lo+mul(F,pow(ratio,T+1)))}
let all=high.reduce((a,b)=>a+b,0n),ts=pens.map((row,q)=>[3,4,5,6,7,8].map(k=>{let p=high[q];for(let d=k;d<=low;d++)p+=BigInt(row[d])*pow(P(".2402"),2*d);return num(p)}));
console.log(JSON.stringify({ext,pens,high:high.map(num),totalHigh:num(all),tails:ts}));
}

```