# Sharper chord evaluation factor from residual diagonal conjugation
Independent analytic PASS (reviewer 04:12 UTC). Author exact recomputation of earlier orbit census and profile spectra. At gauge-fitted spanning tree, original covariant fixed-link-label L² subspace isometrically embeds in full fixed chord Peter-Weyl band H valued in external tensor W. Tree gauge fitting leaves residual simultaneous conjugation at root; thus every function corresponds to equivariant linear coefficient map T:H→W (orthonormal PW basis). Decompose H=⊕_j V_j⊗M_j, W=⊕_j V_j⊗N_j. In full equivariant HS space orthonormal maps are I_Vj/√dimVj ⊗ |n><m|. For evaluation Riesz vector w at given chord holonomies, sum ||T w||² over maps =Σ_j (dimN_j/d_j)||P_j w||² ≤ max_j(mult_W(j)/d_j) × ∏ chord(n_e+1)². Actual fixed tree-label subspace is a subspace of equivariant maps, its eval diagonal no larger. Acyclic support exact vertex-rank product unaffected. 
Factors: four half W=2V0⊕3V2⊕V4 ->2 instead16; [1,1,2] ->V0⊕2V2⊕V4 factor1 instead12; two adj1 instead9; single adj1/3 instead3; two halves1 (explains old two-half theorem); null1. This is not just a rank multiplicity bound, it includes dimension d_j in HS normalization.
Replayed four-endpoint exact parity high-tail (D>10 all charge sum max .000001545719 vs .000012365747), per-charge maxima D>=3 .000803663859, D>=4 .000122268683, D>=5 .000045938931, D>=6 .000011457389, D>=7 .000002815723, D>=8 .000000907642. 
Replayed 12 coincident profiles exact D<=12 label enumeration, high fixed-forest parity. To represent factor1/3 single adj exact, integer penalty scaled3 and divide outward by3. Triple [1,1,2] per-charge maxima D>=0 .003422706280, D>=3 .000408265892, D>=4 .000093873249, D>=5 .000024144925, D>=6 .000005224214, D>=7 .000001128783, D>=8 .000000207551. Full max single adj .000266681249 => op<.044; adj pair adjacent .003434281903 -> op<.158; adj pair diag .000070226854 -> op<.023. Triple op<.157. 
These stronger spectra not yet substituted into actual same-bond D8 or mixed D8. Next wave use them, especially reduced thermal and adjoint channels. No finite seed/continuum claim.
Exact replays:
## four-half
```js
const id=(x,y)=>(x+3)%3+3*((y+3)%3),xy=v=>[v%3,Math.floor(v/3)],adj=Array.from({length:9},()=>[]),E=[];
for(let v=0;v<9;v++)for(let a=0;a<2;a++){let p=xy(v);p[a]++;let w=id(...p),i=E.length;E.push([v,w,a]);adj[v].push([w,i]);adj[w].push([v,i])}
const low=10,N=42,add=e=>1n<<BigInt(4*e),r=.2402,z=.125;
const Q=10n**30n,ce=(a,b)=>(a+b-1n)/b,P=x=>{let[a,b=""]=String(x).split(".");return BigInt(a||"0")*Q+BigInt((b+"0".repeat(30)).slice(0,30))},mul=(a,b)=>ce(a*b,Q),pow=(a,n)=>{let p=Q;while(n--)p=mul(p,a);return p},num=x=>Number(x)/Number(Q);

let cyc=Array.from({length:low+1},()=>new Set),pc=new Map;for(let s=0;s<9;s++){let paths=Array.from({length:9},()=>Array.from({length:low+1},()=>new Set));function rec(v,prev,code,l,first){if(l){paths[v][l].add(code);if(v===s&&l>=3&&prev!==first)cyc[l].add(code)}if(l===low)return;for(let[w,e]of adj[v])if(w!==prev)rec(w,v,code+add(e),l+1,l?first:w)}rec(s,-1,0n,0,-1);for(let v=0;v<9;v++)pc.set(s*9+v,paths[v])}
function pen(code,ext){let ed=[],deg=Array(9).fill(0),lab=Array.from({length:9},()=>[]);for(let i=0;i<18;i++){let n=Number((code>>BigInt(4*i))&15n);if(n){ed.push([i,n]);let[u,v]=E[i];deg[u]+=n;deg[v]+=n;lab[u].push(n);lab[v].push(n)}}for(let v of ext){deg[v]++;lab[v].push(1)}
function inv(ns){let d=[1];for(let n of ns){let out=Array(d.length+n).fill(0);for(let j=0;j<d.length;j++)if(d[j])for(let k=Math.abs(j-n);k<=j+n;k+=2)out[k]+=d[j];d=out}return d[0]||0}
let rank=lab.reduce((a,b)=>a*inv(b),1);if(!rank)return 0;
ed.sort((a,b)=>b[1]-a[1]);let ds=Array.from({length:9},(_,i)=>i),rt=i=>{while(ds[i]!==i)i=ds[i];return i},p=1;for(let[i,n]of ed){let[u,v]=E[i],a=rt(u),b=rt(v);if(a!==b)ds[a]=b;else p*=(n+1)**2}return p===1?rank:2*p}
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
for(let [key,count]of counts){let[q,o,f]=key.split(",").map(Number),ns=[8-f,f,10-o+f,o-f],g=Array(T+1).fill(0n);g[0]=1n;for(let k=0;k<4;k++)for(let j=0;j<ns[k];j++){let h=g.map(()=>0n);for(let d=0;d<=T;d++)if(g[d])for(let n=k%2;n+d<=T;n+=2)h[d+n]+=g[d]*BigInt(k<2?1:(n+1)**2);g=h}let lo=0n,F=Q;for(let d=11;d<=T;d++)lo+=g[d]*pow(P(".2402"),2*d);for(let k=0;k<4;k++)F=mul(F,pow(factors[k],ns[k]));high[q]+=2n*BigInt(count)*(lo+mul(F,pow(ratio,T+1)))}
let all=high.reduce((a,b)=>a+b,0n),ts=pens.map((row,q)=>[3,4,5,6,7,8].map(k=>{let p=high[q];for(let d=k;d<=low;d++)p+=BigInt(row[d])*pow(P(".2402"),2*d);return num(p)}));
console.log(JSON.stringify({ext,pens,high:high.map(num),totalHigh:num(all),tails:ts}));
}

```
## coincident
```js
const Q=10n**30n,ce=(a,b)=>(a+b-1n)/b,P=x=>{let[a,b=""]=String(x).split(".");return BigInt(a||"0")*Q+BigInt((b+"0".repeat(30)).slice(0,30))},mul=(a,b)=>ce(a*b,Q),pow=(a,n)=>{let p=Q;while(n--)p=mul(p,a);return p},num=x=>Number(x)/Number(Q);
const id=(x,y)=>(x+3)%3+3*((y+3)%3),xy=v=>[v%3,Math.floor(v/3)],E=[],adj=Array.from({length:9},()=>[]),ts=[];for(let v=0;v<9;v++)for(let a=0;a<2;a++){let p=xy(v);p[a]++;let w=id(...p),i=E.length;E.push([v,w,a]);adj[v].push(i);adj[w].push(i)}
for(let t=0;t<9;t++)for(let g=0;g<4;g++)for(let p of [[0,1],[1,0]]){let d=xy(t);ts.push(v=>id(...p.map((a,i)=>d[i]+((g>>i)&1?-1:1)*xy(v)[a])))}
let profiles=new Map;function add(ext){let c=ts.map(f=>{let z=Array(9).fill(0);for(let i=0;i<9;i++)z[f(i)]=ext[i];return z.join("")}).sort()[0];profiles.set(c,c.split("").map(Number))}
for(let a=0;a<9;a++)for(let b=a+1;b<9;b++)for(let c=0;c<9;c++)if(c!==a&&c!==b){let e=Array(9).fill(0);e[a]=e[b]=1;e[c]=2;add(e)}
for(let a=0;a<9;a++){let e=Array(9).fill(0);e[a]=2;add(e);for(let b=a+1;b<9;b++){e=Array(9).fill(0);e[a]=e[b]=2;add(e);e=Array(9).fill(0);e[a]=e[b]=1;add(e)}}add(Array(9).fill(0));console.log("profiles",profiles.size);
let masks=Array.from({length:512},()=>[]);for(let m=0;m<1<<18;m++){let p=0,q=0,o=0,ds=Array.from({length:9},(_,i)=>i),find=v=>{while(ds[v]!==v)v=ds[v];return v},f=0;for(let i=0;i<18;i++)if(m>>i&1){let[u,v,a]=E[i];p^=(1<<u)^(1<<v);if(Math.abs(xy(u)[a]-xy(v)[a])===2)q^=1<<a;o++;let x=find(u),y=find(v);if(x!==y){ds[x]=y;f++}}masks[p].push({m,q,o,f})}
let cacheI=new Map;function inv(ns){let k=ns.slice().sort((a,b)=>a-b).join(",");if(cacheI.has(k))return cacheI.get(k);let d=[1];for(let n of ns){let a=Array(d.length+n).fill(0);for(let j=0;j<d.length;j++)if(d[j])for(let k=Math.abs(j-n);k<=j+n;k+=2)a[k]+=d[j];d=a}cacheI.set(k,d[0]||0);return d[0]||0}
const CUT=12,T=24,X=P(".2"),den=Q*Q-X*X,ratio=ce(P(".2402")**2n,X),fac=[ce(Q**3n,den),ce(X*Q**2n,den),ce((Q**4n+6n*X*X*Q*Q+X**4n)*Q**3n,den**3n),ce(4n*X*(Q*Q+X*X)*Q**4n,den**3n)];
let cacheGF=new Map;function highGF(o,f){let k=o+","+f;if(cacheGF.has(k))return cacheGF.get(k);let ns=[8-f,f,10-o+f,o-f],g=Array(T+1).fill(0n);g[0]=1n;for(let k=0;k<4;k++)for(let j=0;j<ns[k];j++){let h=g.map(()=>0n);for(let d=0;d<=T;d++)if(g[d])for(let n=k%2;n+d<=T;n+=2)h[d+n]+=g[d]*BigInt(k<2?1:(n+1)**2);g=h}
let lo=0n,F=Q;for(let d=CUT+1;d<=T;d++)lo+=g[d]*pow(P(".2402"),2*d);for(let k=0;k<4;k++)F=mul(F,pow(fac[k],ns[k]));let ans=lo+mul(F,pow(ratio,T+1));cacheGF.set(k,ans);return ans}
for(let [key,ext]of profiles){let singleAdj=ext.filter(n=>n===2).length===1&&ext.filter(n=>n===1).length===0,facNum=singleAdj?1n:3n,ep=ext.reduce((p,n,i)=>p^((n%2)<<i),0),pen=Array.from({length:4},()=>Array(CUT+1).fill(0n)),high=Array(4).fill(0n);
for(let {m,q,o,f}of masks[ep]){high[q]+=facNum*highGF(o,f);if(o>CUT)continue;let ns=E.map((_,i)=>(m>>i)&1);
function evalRank(D){for(let v=0;v<9;v++){let a=adj[v].map(e=>ns[e]);a.push(ext[v]);let s=a.reduce((x,y)=>x+y,0);if(2*Math.max(...a)>s)return}
let ds=Array.from({length:9},(_,i)=>i),find=v=>{while(ds[v]!==v)v=ds[v];return v},ed=E.map((_,i)=>i).filter(i=>ns[i]).sort((a,b)=>ns[b]-ns[a]),p=1n;for(let i of ed){let[u,v]=E[i],x=find(u),y=find(v);if(x!==y)ds[x]=y;else p*=BigInt((ns[i]+1)**2)}
if(p===1n){for(let v=0;v<9;v++)p*=BigInt(inv(adj[v].map(e=>ns[e]).concat(ext[v])));p*=3n}else p*=facNum;pen[q][D]+=p}
function rec(start,D){evalRank(D);if(D+2>CUT)return;for(let i=start;i<18;i++){ns[i]+=2;rec(i,D+2);ns[i]-=2}}rec(0,o)}
let tail=pen.map((a,q)=>[0,1,2,3,4,5,6,7,8].map(k=>{let p=high[q];for(let d=k;d<=CUT;d++)p+=a[d]*pow(P(".2402"),2*d);return num(ce(p,3n))}));console.log(JSON.stringify({key,pen:pen.map(r=>r.map(String)),tail,high:high.map(x=>num(ce(x,3n)))}))}

```

