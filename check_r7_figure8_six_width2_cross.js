
const id=(x,y,z)=>((x+4)%4)+4*((y+4)%4)+16*((z+4)%4),xyz=v=>[v%4,(v>>2)%4,v>>4],adj=Array.from({length:64},()=>[]),E=[],key=(a,b)=>Math.min(a,b)*64+Math.max(a,b);
for(let v=0;v<64;v++)for(let a=0;a<3;a++){let p=xyz(v);p[a]++;let w=id(...p),i=E.length;E.push([v,w,a]);adj[v].push([w,i,a,1]);adj[w].push([v,i,a,-1])}
let loops=[];for(let len of [4,6])for(let s=0;s<64;s++){function dfs(v,path,es,disp){if(path.length===len){for(let[w,e,a,d]of adj[v])if(w===s&&path[1]<v){let D=disp.slice();D[a]+=d;if(D.every(x=>x===0))loops.push({path,es:[...es,e],len})}return}for(let[w,e,a,d]of adj[v])if(w>s&&!path.includes(w)){let D=disp.slice();D[a]+=d;dfs(w,[...path,w],[...es,e],D)}}dfs(s,[s],[],[0,0,0])}
let bm=i=>1n<<BigInt(i),mask=es=>es.reduce((s,e)=>s|bm(e),0n),C=E.map((e,i)=>bm(i)),mp=new Map(E.map(([a,b],i)=>[key(a,b),i]));
for(let p of loops.filter(l=>l.len===4)){let m=mask(p.es);for(let e of p.es)C[e]|=m}
let memo=new Map;function mis(m){if(!m)return 0;let val=memo.get(m);if(val!==undefined)return val;let b=m&(-m),i=b.toString(2).length-1;val=Math.max(mis(m^b),1+mis(m&~C[i]));memo.set(m,val);return val}
function geom(l,a){let cs=[...new Set(l.path.map(v=>xyz(v)[a]))],lo=cs.length===1?cs[0]:cs.find(i=>!cs.includes((i+3)%4)),k=l.es.filter(e=>E[e][2]===a).length;if(cs.length!==2||k!==2)return {a,c:cs.length,lo,k};let hi=(lo+1)%4,top=l.es.filter(e=>E[e][2]!==a&&xyz(E[e][0])[a]===hi),bot=l.es.filter(e=>E[e][2]!==a&&xyz(E[e][0])[a]===lo),te=l.es.filter(e=>E[e][2]===a),bottom=te.map(e=>E[e].find((v,j)=>j<2&&xyz(v)[a]===lo)),X=xyz(bottom[0]),Y=xyz(bottom[1]),d=[0,1,2].filter(j=>j!==a).reduce((s,j)=>s+Math.min(Math.abs(X[j]-Y[j]),4-Math.abs(X[j]-Y[j])),0);let n0,n1,shared=false;
if(d===1){n0=top.length===1?.410:.194;n1=bot.length===1?.410:.194}else{let mt=mask(top.map(e=>{let p=xyz(E[e][0]),q=xyz(E[e][1]);p[a]=q[a]=lo;return mp.get(key(id(...p),id(...q)))})),mb=mask(bot);shared=mt===mb;n0=n1=shared?.212:.252}return {a,c:cs.length,lo,k,n0,n1,shared}}
for(let l of loops){l.mask=mask(l.es);l.v=1+3*.341953**mis(l.mask);if(l.len===6)l.g=[0,1,2].map(a=>geom(l,a))}

let P=loops.filter(l=>l.len===4),H=loops.filter(l=>l.len===6&&l.g.some(g=>g.c===3));let F=[];
for(let i=0;i<P.length;i++)for(let j=i+1;j<P.length;j++){let a=P[i],b=P[j],n=a.path.filter(v=>b.path.includes(v)).length;if(n!==1)continue;let m=a.mask|b.mask,axes=[0,1,2].filter(k=>a.es.some(e=>E[e][2]===k)&&b.es.some(e=>E[e][2]===k));F.push({a,b,m,axes})}
let conf=m=>{let out=0n;while(m){let b=m&(-m),i=b.toString(2).length-1;out|=C[i];m^=b}return out},pop=m=>{let i=0;while(m){m&=m-1n;i++}return i};
let fmp=new Map(F.map((f,i)=>[f.m,i])),seen=new Set,reps=[],perms=[[0,1,2],[0,2,1],[1,0,2],[1,2,0],[2,0,1],[2,1,0]];
for(let i=0;i<F.length;i++)if(!seen.has(i)){let q=F[i],orbit=new Set;
 for(let p of perms)for(let sg=0;sg<8;sg++)for(let t=0;t<64;t++){let shift=xyz(t),f=v=>{let z=xyz(v),a=p.map((k,j)=>shift[j]+(((sg>>j)&1)?-1:1)*z[k]);return id(...a)};let es=q.a.es.concat(q.b.es).map(e=>mp.get(key(f(E[e][0]),f(E[e][1])))),j=fmp.get(mask(es));if(j===undefined)throw Error("orbit");orbit.add(j)}
 for(let j of orbit)seen.add(j);reps.push([q,orbit.size])
}

const Q=10n**24n,ce=(a,b)=>(a+b-1n)/b,Pc=x=>{let[a,b=""]=String(x).split(".");return BigInt(a||"0")*Q+BigInt((b+"0".repeat(24)).slice(0,24))},mul=(a,b)=>ce(a*b,Q),pow=(a,n)=>{let p=Q;while(n--)p=mul(p,a);return p},min=(a,b)=>a<b?a:b,A=(b,m)=>{if(!b)throw Error(m)};
let total=0n,raws=[];for(let [f,n]of reps){let m=1000n*Q;for(let a of f.axes){let s=0n,N=0;for(let h of H){if(h.g[a].c!==3)continue;N++;
 let Vh=Q+3n*pow(Pc(".341953"),mis(h.mask)),Vf=Pc("1.17"),rt=Pc(".658048"),b=min(mul(Vh,Vf),4n*mul(pow(rt,2*mis(h.mask&~f.m)),Vf));for(let p of [f.a,f.b]){let sel=p.mask&~h.mask,k=pop(sel),M=k===4?Pc(".056"):k===3?Pc(".239"):null;if(M!==null){b=min(b,mul(M,Vh));b=min(b,4n*mul(M,pow(rt,2*mis((h.mask&~f.m)&~conf(sel)))))}}
 s+=b;}A(N===128,"width2");m=min(m,s)}total+=BigInt(n)*m;raws.push([n,Number(m)/Number(Q)])}
let weighted=mul(total,pow(Pc(".2402"),14));A(F.length===1920&&reps.length===2,"orbits");A(weighted<Pc(".0000271"),"width2 bound");
return {raws,total:Number(total)/Number(Q),weighted:Number(weighted)/Number(Q)};

