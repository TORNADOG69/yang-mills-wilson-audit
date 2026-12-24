
const xyz=v=>[v%4,(v>>2)%4,v>>4],id=(x,y,z)=>((x+4)%4)+4*((y+4)%4)+16*((z+4)%4),key=(a,b)=>Math.min(a,b)*64+Math.max(a,b),E=[],adj=Array.from({length:64},()=>[]),Eid=new Map;
for(let v=0;v<64;v++)for(let a=0;a<3;a++){let p=xyz(v);p[a]++;let w=id(...p),i=E.length,c=1n<<BigInt(4*i);E.push([v,w,a]);Eid.set(key(v,w),i);adj[v].push([w,i,c]);adj[w].push([v,i,c])}

let loops=[];for(let L of[4,6,8])for(let s=0;s<64;s++){function dfs(v,path,es,disp){if(path.length===L){for(let[w,e]of adj[v])if(w===s&&path[1]<v){let ar=es.concat(e),ch=[0,0,0];for(let i of ar){let[u,t,a]=E[i];if(xyz(u)[a]===3&&xyz(t)[a]===0)ch[a]^=1}let n=ch.reduce((a,b)=>a+b,0),a=L===4?(n?"W":"P"):(n?"C":new Set(ar.map(i=>E[i][2])).size===2?"R":"N");if(a==="N"){let cnt=[0,1,2].map(k=>ar.filter(i=>E[i][2]===k).length);let shared=0;for(let k=0;k<3;k++){let cs=[...new Set(path.map(v=>xyz(v)[k]))],lo=cs.find(x=>!cs.includes((x+3)%4)),hi=(lo+1)%4;let top=ar.filter(i=>E[i][2]!==k&&xyz(E[i][0])[k]===hi),bot=ar.filter(i=>E[i][2]!==k&&xyz(E[i][0])[k]===lo);if(top.length===2&&bot.length===2){let mt=new Set(top.map(i=>{let[u,t]=E[i],p=xyz(u),q=xyz(t);p[k]=q[k]=lo;return Eid.get(key(id(...p),id(...q)))}));if(bot.every(i=>mt.has(i)))shared++}}a=shared?"H":"S"}let m=path.reduce((s,v)=>s|1n<<BigInt(v),0n);loops.push({L,path,ar,ch,type:a,m,counts:{}})}return}for(let[w,e]of adj[v])if(w>s&&!path.includes(w))dfs(w,path.concat(w),es.concat(e),disp)}dfs(s,[s],[],[])}


const bm=e=>1n<<BigInt(e),mask=ar=>ar.reduce((s,e)=>s|bm(e),0n),pop=m=>{let n=0;while(m){m&=m-1n;n++}return n};for(let l of loops)l.em=mask(l.ar);
let A=loops.filter(l=>l.L===4),B=loops.filter(l=>l.L===6),C8=loops.filter(l=>l.L===8);

const bi=b=>b.toString(2).length-1,Cf=E.map((x,i)=>bm(i));for(let a of A)if(a.type==="P")for(let e of a.ar)Cf[e]|=a.em;
function classify(a,b){let h=a.em&b.em;if(!h)return null;let k=pop(h),v=pop(a.m&b.m);if(v!==k+2)return null;let rem=h,p=0;while(rem){let seed=rem&(-rem),todo=seed;rem^=seed;p++;while(todo){let bt=todo&(-todo),i=bi(bt),[x,y]=E[i];todo^=bt;for(let [z,e]of adj[x].concat(adj[y])){let b0=bm(e);if(rem&b0){rem^=b0;todo|=b0}}}}if(p!==1&&p!==2)throw Error('path components');return {h,k,p,x:v-k-p}}
let rows=[],rowmap=new Map,pairs={};for(let typ of [48,66]){let X=typ===48?A:B,Y=typ===48?C8:B;for(let i=0;i<X.length;i++){let a=X[i];for(let j=typ===48?0:i+1;j<Y.length;j++){let b=Y[j],c=classify(a,b);if(!c)continue;let {h,k,p,x}=c;if(!(p===1&&x===1||p===2&&x===0))throw Error('class');let q=a.ch.reduce((s,u,i)=>s+((u^b.ch[i])<<i),0),em=a.em|b.em,key=em+':'+h;let tag=[typ,p,k].join(':');pairs[tag]=(pairs[tag]||0)+1;let old=rowmap.get(key);if(old===undefined){let l={a,b,h,k,p,q,em,typ,dups:0};rowmap.set(key,rows.length);rows.push(l)}else{let l=rows[old];if(l.p!==p||l.q!==q||l.k!==k)throw Error('duplicate inconsistent');l.dups++;}}}}
let nr=0,tab={};for(let l of rows){let key=[l.p,l.k,pop(BigInt(l.q))].join(':');tab[key]=(tab[key]||0)+1;nr+=l.p===1?2:1;let deg=Array.from({length:64},()=>[]);let m=l.em;while(m){let u=m&(-m),e=bi(u),[a,b]=E[e],n=l.h&u?2:1;deg[a].push(n);deg[b].push(n);m^=u}let four=0,tri=0;for(let ar of deg){if(!ar.length)continue;ar.sort();let s=ar.join(',');if(s==='1,1,1,1')four++;else if(s==='1,1,2')tri++;else if(s!=='1,1'&&s!=='2,2')throw Error('bad deg '+s)}if(four!==(l.p===1?1:0)||tri!==2*l.p)throw Error('topology')}
let perms=[[0,1,2],[0,2,1],[1,0,2],[1,2,0],[2,0,1],[2,1,0]],trans=[];for(let p of perms)for(let sg=0;sg<8;sg++)for(let t=0;t<64;t++){let sh=xyz(t),f=v=>{let c=xyz(v);return id(...p.map((a,j)=>sh[j]+(((sg>>j)&1)?-1:1)*c[a]))},em=new Uint8Array(192);for(let e=0;e<192;e++)em[e]=Eid.get(key(f(E[e][0]),f(E[e][1])));trans.push(em)}
function tm(m,t){let r=0n;while(m){let b=m&(-m),e=bi(b);r|=bm(t[e]);m^=b}return r}
let reps=[],seen=new Set;for(let i=0;i<rows.length;i++)if(!seen.has(i)){let l=rows[i],orb=new Set;for(let t of trans){let j=rowmap.get(tm(l.em,t)+':'+tm(l.h,t));if(j===undefined)throw Error('missing orbit');orb.add(j)}for(let j of orb)seen.add(j);reps.push([l,orb.size]);}
if(rows.length!==73920||nr!==131520||reps.length!==44)throw Error('geometry');
function best(a,b){let ar=[...new Set(a.ar.concat(b.ar))],h=a.em&b.em,L=ar.length,adj=ar.map(e=>ar.reduce((s,f,j)=>s+((Cf[e]&bm(f))?(1<<j):0),0)),w=ar.map(e=>(h&bm(e))?5:2),dp=Array(1<<L).fill(-1),sel=Array(1<<L).fill(0);dp[0]=0;function f(m){if(dp[m]>=0)return dp[m];let t=m&-m,i=31-Math.clz32(t),x=m^t,y=m&~adj[i],a=f(x),b=w[i]+f(y);if(b>a){dp[m]=b;sel[m]=sel[y]|t}else{dp[m]=a;sel[m]=sel[x]}return dp[m]}let wmax=f((1<<L)-1),m=sel[(1<<L)-1];return {w:wmax,edges:ar.map((e,i)=>({e,w:w[i]})).filter((_,i)=>m>>i&1)}}

const groups=new Map(),NR=9,NQ=NR*NR*64,ADD=new Uint8Array(4096),DIF=new Uint8Array(4096);
for(let a=0;a<64;a++)for(let b=0;b<64;b++){let x=xyz(a),y=xyz(b);ADD[a*64+b]=id(...x.map((z,i)=>z+y[i]));DIF[a*64+b]=id(...x.map((z,i)=>z-y[i]));}
const edgeCharge=e=>{let [u,v,a]=E[e];return xyz(u)[a]===3&&xyz(v)[a]===0?1<<a:0};
for(let [rep,n] of reps){let edges=[...new Set(rep.a.ar.concat(rep.b.ar))],s=best(rep.a,rep.b),w=s.w,shared=rep.h;for(let tid=0;tid<trans.length;tid+=64){let tr=trans[tid],q=0;for(let e of edges)if(!(shared&bm(e)))q^=edgeCharge(tr[e]);let key=[q,rep.k,w,rep.p].join(':'),g=groups.get(key);if(!g){g={N:0,first:new Float64Array(NR),second:new Float64Array(NQ)};groups.set(key,g)}g.N+=n;
let atoms=edges.map(e=>{let f=tr[e];return [6+f%3,f/3|0]});for(let {e,w} of s.edges){let f=tr[e];atoms.push([f%3+(w===5?3:0),f/3|0]);}
for(let [t,v] of atoms){g.first[t]+=n;for(let [u,y] of atoms)g.second[(t*NR+u)*64+DIF[y*64+v]]+=n;}
}}
const P=Array.from({length:NR},()=>[]),C=Array.from({length:NR},()=>[]);
for(let a=0;a<3;a++)for(let i=0;i<2;i++){let t=3*i+a,w=i?5:2;P[t].push([6+a,0,w]);P[6+a].push([t,0,w]);for(let f=0;f<192;f++)if(f!==a&&(Cf[a]&bm(f)))for(let j=0;j<2;j++){let v=3*j+f%3,z=f/3|0;C[t].push([v,z,Math.min(w,j?5:2)])}}
function mult(g,C){let d=new Float64Array(NQ);for(let t=0;t<NR;t++)for(let u=0;u<NR;u++)for(let z=0;z<64;z++){let x=g.second[(t*NR+u)*64+z];if(!x)continue;for(let [v,delta,w] of C[u]){let k=(t*NR+v)*64+ADD[z*64+delta];d[k]+=w*x;if(!Number.isSafeInteger(d[k]))throw Error('unsafe incidence')}}return d}
const DP={},DC={},out={};for(let [key,g] of groups){DP[key]=mult(g,P);DC[key]=mult(g,C)}
function first(a,b,C){let m=0n;for(let t=0;t<NR;t++)for(let [u,d,w] of C[t])m+=BigInt(a.first[t])*BigInt(b.first[u])*BigInt(w);return 64n*m}
function second(A,B){let m=0n;for(let t=0;t<NR;t++)for(let u=0;u<NR;u++)for(let d=0;d<64;d++)m+=BigInt(A[(t*NR+u)*64+d])*BigInt(B[(u*NR+t)*64+DIF[d]]);return 64n*m}
const den=3072n**2n;let check=0;
for(let [ka,a] of groups){let na=a.N/48; if(!Number.isInteger(na))throw Error('N');check+=na;for(let [kb,b] of groups){if(ka.split(':')[0]!==kb.split(':')[0])continue;let nb=b.N/48; if(!Number.isInteger(nb))throw Error('N');let M=[BigInt(na)*BigInt(nb)*den,first(a,b,P),first(a,b,C),second(DP[ka],DP[kb]),second(DP[ka],DC[kb]),second(DC[ka],DC[kb])];out[ka+'|'+kb]={M:M.map(String),den:String(den)}}}
if(check!==rows.length)throw Error('θ normalization');return {N:rows.length,rows:reps.length,groups:groups.size,nMom:Object.keys(out).length,M:out};
