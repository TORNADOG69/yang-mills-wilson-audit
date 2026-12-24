
const id=(x,y,z)=>((x+4)%4)+4*((y+4)%4)+16*((z+4)%4),xyz=v=>[v%4,(v>>2)%4,v>>4],adj=Array.from({length:64},()=>[]),E=[],key=(a,b)=>Math.min(a,b)*64+Math.max(a,b);
for(let v=0;v<64;v++)for(let a=0;a<3;a++){let p=xyz(v);p[a]++;let w=id(...p),i=E.length;E.push([v,w,a]);adj[v].push([w,i,a,1]);adj[w].push([v,i,a,-1])}
let loops=[];for(let len of [4,6])for(let s=0;s<64;s++){function dfs(v,path,es,disp){if(path.length===len){for(let[w,e,a,d]of adj[v])if(w===s&&path[1]<v){let D=disp.slice();D[a]+=d;if(D.every(x=>x===0))loops.push({path,es:[...es,e],len})}return}for(let[w,e,a,d]of adj[v])if(w>s&&!path.includes(w)){let D=disp.slice();D[a]+=d;dfs(w,[...path,w],[...es,e],D)}}dfs(s,[s],[],[0,0,0])}
let bm=i=>1n<<BigInt(i),mask=es=>es.reduce((s,e)=>s|bm(e),0n),C=E.map((e,i)=>bm(i)),mp=new Map(E.map(([a,b],i)=>[key(a,b),i]));
for(let p of loops.filter(l=>l.len===4)){let m=mask(p.es);for(let e of p.es)C[e]|=m}
let memo=new Map;function mis(m){if(!m)return 0;let val=memo.get(m);if(val!==undefined)return val;let b=m&(-m),i=b.toString(2).length-1;val=Math.max(mis(m^b),1+mis(m&~C[i]));memo.set(m,val);return val}
function geom(l,a){let cs=[...new Set(l.path.map(v=>xyz(v)[a]))],lo=cs.length===1?cs[0]:cs.find(i=>!cs.includes((i+3)%4)),k=l.es.filter(e=>E[e][2]===a).length;if(cs.length!==2||k!==2)return {a,c:cs.length,lo,k};let hi=(lo+1)%4,top=l.es.filter(e=>E[e][2]!==a&&xyz(E[e][0])[a]===hi),bot=l.es.filter(e=>E[e][2]!==a&&xyz(E[e][0])[a]===lo),te=l.es.filter(e=>E[e][2]===a),bottom=te.map(e=>E[e].find((v,j)=>j<2&&xyz(v)[a]===lo)),X=xyz(bottom[0]),Y=xyz(bottom[1]),d=[0,1,2].filter(j=>j!==a).reduce((s,j)=>s+Math.min(Math.abs(X[j]-Y[j]),4-Math.abs(X[j]-Y[j])),0);let n0,n1,shared=false;
if(d===1){n0=top.length===1?.410:.194;n1=bot.length===1?.410:.194}else{let mt=mask(top.map(e=>{let p=xyz(E[e][0]),q=xyz(E[e][1]);p[a]=q[a]=lo;return mp.get(key(id(...p),id(...q)))})),mb=mask(bot);shared=mt===mb;n0=n1=shared?.212:.252}return {a,c:cs.length,lo,k,n0,n1,shared}}
for(let l of loops){l.mask=mask(l.es);l.v=1+3*.341953**mis(l.mask);if(l.len===6)l.g=[0,1,2].map(a=>geom(l,a))}
let S=loops.filter(l=>l.len===6&&l.g[2].c===2&&l.g[2].k===2&&l.g[2].lo===0);let O=S.filter(l=>!l.g[2].shared);

const Q=10n**24n,ce=(a,b)=>(a+b-1n)/b,P=x=>{let[a,b=""]=String(x).split(".");return BigInt(a||"0")*Q+BigInt((b+"0".repeat(24)).slice(0,24))},mul=(a,b)=>ce(a*b,Q),pow=(a,n)=>{let p=Q;while(n--)p=mul(p,a);return p},root=a=>{let l=0n,h=Q;while(h*h<a*Q)h*=2n;while(h-l>1n){let m=(h+l)/2n;if(m*m>=a*Q)h=m;else l=m}return h},min=(a,b)=>a<b?a:b,A=(b,m)=>{if(!b)throw Error(m)};
for(let l of loops){l.V=Q+3n*pow(P(".341953"),mis(l.mask));if(l.len===6)for(let g of l.g)if(g.n0!==undefined){g.N0=P(g.n0);g.N1=P(g.n1)}}
let r=P(".0145"),h2=P(".000824"),h3=P(".00001195"),h4=P(".000000174"),rt=P(".658048"),inf=100n*Q;
function tf(a,b,j){let x=a.g[j],y=b.g[j],d=(y.lo-x.lo+4)%4;if(x.c===2&&x.k===2&&y.c===2&&y.k===2){if(d===0)return inf;if(d===1)return mul(x.N1,y.N0)+16n*(h2+mul(h3,h3));if(d===3)return mul(x.N0,y.N1)+16n*(h2+mul(h3,h3));return mul(r,mul(x.N0,y.N1)+mul(x.N1,y.N0))+16n*(h2+mul(h3,h3))}
if(x.c===1&&y.c===1&&d!==0)return mul(pow(r,d)+pow(r,4-d),root(mul(a.V+16n*h4,b.V+16n*h4)))+16n*mul(h4,Q+h4);
if(x.c===1&&y.c===2&&y.k===2){let z=(x.lo-y.lo+4)%4,fac=z===0?y.N0:z===1?y.N1:z===2?mul(r,y.N1)+mul(pow(r,2),y.N0):mul(r,y.N0)+mul(pow(r,2),y.N1);return mul(root(a.V+16n*h4),fac)+16n*mul(h3,Q+h4)}
if(y.c===1&&x.c===2&&x.k===2)return tf(b,a,j);return inf}
function bound(a,b){let x=a.mask&~b.mask,y=b.mask&~a.mask,local=min(root(mul(a.V,b.V)),4n*pow(rt,mis(a.mask^b.mask)));local=min(local,2n*mul(pow(rt,mis(x)),root(b.V)));local=min(local,2n*mul(pow(rt,mis(y)),root(a.V)));return min(min(local,tf(a,b,0)),min(tf(a,b,1),tf(a,b,2)))}
let SK=O.filter(l=>l.g.every(g=>g.n0===.252&&g.n1===.252));let max=0n;for(let a of SK){let s=0n;for(let b of SK)s+=bound(a,b);if(s>max)max=s}A(SK.length===64,"skew geometry");A(max<P("8.5"),"skew row");return Number(max)/Number(Q);
