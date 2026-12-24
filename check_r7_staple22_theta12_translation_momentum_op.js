console.log((function(){
const xyz=v=>[v%4,(v>>2)%4,v>>4],id=(x,y,z)=>((x+4)%4)+4*((y+4)%4)+16*((z+4)%4),key=(a,b)=>Math.min(a,b)*64+Math.max(a,b),E=[],adj=Array.from({length:64},()=>[]),Eid=new Map;
for(let v=0;v<64;v++)for(let a=0;a<3;a++){let p=xyz(v);p[a]++;let w=id(...p),i=E.length,c=1n<<BigInt(4*i);E.push([v,w,a]);Eid.set(key(v,w),i);adj[v].push([w,i,c]);adj[w].push([v,i,c])}

let loops=[];for(let L of[4,6,8])for(let s=0;s<64;s++){function dfs(v,path,es,disp){if(path.length===L){for(let[w,e]of adj[v])if(w===s&&path[1]<v){let ar=es.concat(e),ch=[0,0,0];for(let i of ar){let[u,t,a]=E[i];if(xyz(u)[a]===3&&xyz(t)[a]===0)ch[a]^=1}let n=ch.reduce((a,b)=>a+b,0),a=L===4?(n?"W":"P"):(n?"C":new Set(ar.map(i=>E[i][2])).size===2?"R":"N");if(a==="N"){let cnt=[0,1,2].map(k=>ar.filter(i=>E[i][2]===k).length);let shared=0;for(let k=0;k<3;k++){let cs=[...new Set(path.map(v=>xyz(v)[k]))],lo=cs.find(x=>!cs.includes((x+3)%4)),hi=(lo+1)%4;let top=ar.filter(i=>E[i][2]!==k&&xyz(E[i][0])[k]===hi),bot=ar.filter(i=>E[i][2]!==k&&xyz(E[i][0])[k]===lo);if(top.length===2&&bot.length===2){let mt=new Set(top.map(i=>{let[u,t]=E[i],p=xyz(u),q=xyz(t);p[k]=q[k]=lo;return Eid.get(key(id(...p),id(...q)))}));if(bot.every(i=>mt.has(i)))shared++}}a=shared?"H":"S"}let m=path.reduce((s,v)=>s|1n<<BigInt(v),0n);loops.push({L,path,ar,ch,type:a,m,counts:{}})}return}for(let[w,e]of adj[v])if(w>s&&!path.includes(w))dfs(w,path.concat(w),es.concat(e),disp)}dfs(s,[s],[],[])}


const bm=e=>1n<<BigInt(e),mask=ar=>ar.reduce((s,e)=>s|bm(e),0n),pop=m=>{let n=0;while(m){m&=m-1n;n++}return n};for(let l of loops)l.em=mask(l.ar);
let A=loops.filter(l=>l.L===4),B=loops.filter(l=>l.L===6),C8=loops.filter(l=>l.L===8);

const bi=b=>b.toString(2).length-1,Cf=E.map((x,i)=>bm(i));for(let a of A)if(a.type==="P")for(let e of a.ar)Cf[e]|=a.em;
const N=1601280,aid=new Uint16Array(N),bid=new Uint16Array(N),gcode=new Uint8Array(N),type=new Uint8Array(N),ec=new Uint32Array(192),gc=new Uint32Array(5*8);let cnt=0;
function ch(a,b){return a.ch.reduce((s,x,k)=>s+((x^b.ch[k])<<k),0)}
function qualifies(a,b){let h=a.em&b.em;if(!h)return 0;let k=pop(h);return pop(a.m&b.m)===k+1?k:0}
for(let typ=0;typ<2;typ++){let X=typ?B:A,Y=typ?B:C8;for(let i=0;i<X.length;i++){let a=X[i];for(let j=typ?i+1:0;j<Y.length;j++){let b=Y[j],k=qualifies(a,b);if(!k)continue;let g=k*8+ch(a,b);if(cnt>=N)throw Error("overflow");aid[cnt]=i;bid[cnt]=j;gcode[cnt]=g;type[cnt]=typ;cnt++;gc[g]++;for(let e of a.ar)ec[e]++;for(let e of b.ar)if(!(a.em&bm(e)))ec[e]++}}}
if(cnt!==N)throw Error("count "+cnt);
let off=new Uint32Array(193);for(let i=0;i<192;i++)off[i+1]=off[i]+ec[i];let cur=off.slice(),inv=new Uint32Array(off[192]);for(let i=0;i<N;i++){let a=type[i]?B[aid[i]]:A[aid[i]],b=type[i]?B[bid[i]]:C8[bid[i]];for(let e of a.ar)inv[cur[e]++]=i;for(let e of b.ar)if(!(a.em&bm(e)))inv[cur[e]++]=i}
let perms=[[0,1,2],[0,2,1],[1,0,2],[1,2,0],[2,0,1],[2,1,0]],trans=[];for(let p of perms)for(let sg=0;sg<8;sg++)for(let t=0;t<64;t++){let sh=xyz(t),f=v=>{let c=xyz(v);return id(...p.map((a,j)=>sh[j]+(((sg>>j)&1)?-1:1)*c[a]))},em=new Uint8Array(192);for(let e=0;e<192;e++)em[e]=Eid.get(key(f(E[e][0]),f(E[e][1])));trans.push(em)}
function tm(l,t){return mask(l.ar.map(e=>t[e]))}
function orbits(X,Y,typ){let mx=new Map(X.map((x,i)=>[x.em,i])),my=new Map(Y.map((y,i)=>[y.em,i])),seen=new Set,reps=[];for(let i=0;i<X.length;i++)if(!seen.has(i)){let a=X[i],os=new Set,stab=[];for(let t of trans){let m=tm(a,t),j=mx.get(m);if(j===undefined)throw Error("A orb");os.add(j);if(j===i)stab.push(t)}for(let j of os)seen.add(j);let by=new Set;for(let j=0;j<Y.length;j++){if(by.has(j)||!qualifies(a,Y[j]))continue;let b=Y[j],s=new Set;for(let t of stab){let l=my.get(tm(b,t));if(l===undefined||!qualifies(a,Y[l]))throw Error("B orb");s.add(l)}for(let l of s)by.add(l);let n=os.size*s.size/(typ?2:1);if(!Number.isInteger(n))throw Error("half");reps.push({a,b,n,k:qualifies(a,b),ch:ch(a,b)})}}return reps}
let reps=orbits(A,C8,0).concat(orbits(B,B,1)),nrep=reps.reduce((s,x)=>s+x.n,0);if(nrep!==N)throw Error("orbit total "+nrep);
function best(a,b){let ar=[...new Set(a.ar.concat(b.ar))],h=a.em&b.em,L=ar.length,adj=ar.map(e=>ar.reduce((s,f,j)=>s+((Cf[e]&bm(f))?(1<<j):0),0)),w=ar.map(e=>(h&bm(e))?5:2),dp=Array(1<<L).fill(-1),sel=Array(1<<L).fill(0);dp[0]=0;function f(m){if(dp[m]>=0)return dp[m];let t=m&-m,i=31-Math.clz32(t),x=m^t,y=m&~adj[i],a=f(x),b=w[i]+f(y);if(b>a){dp[m]=b;sel[m]=sel[y]|t}else{dp[m]=a;sel[m]=sel[x]}return dp[m]}let wmax=f((1<<L)-1),m=sel[(1<<L)-1];return {w:wmax,edges:ar.map((e,i)=>({e,w:w[i]})).filter((_,i)=>m>>i&1)}}


const U=10n**18n,RR=608000n,D=1000000n,r1=1201n,r1d=5000n,r2=39227n,r2d=1000000n,ceil=(a,b)=>(a+b-1n)/b;
function rt(n){let l=0n,h=U*16n;while(l+1n<h){let m=(l+h)>>1n;if(m*m>=n)h=m;else l=m}return h}
if(287000n**2n*1000000n**3n>RR**5n || 597000n>RR)throw Error("effective scalar bound");
const pow=w=>ceil(U*RR**BigInt(w),D**BigInt(w)),V=48n*U/10n;
const cap=new Map();function capA(a,b,j){let k=a+","+b+","+j;if(cap.has(k))return cap.get(k);let z=[ceil(V*V,U),ceil(12n*V*RR**BigInt(a),D**BigInt(a)),ceil(12n*V*RR**BigInt(b),D**BigInt(b)),ceil(144n*U*RR**BigInt(j),D**BigInt(j))].reduce((x,y)=>x<y?x:y),v=ceil(rt(z*U),1000000n);cap.set(k,Number(v));return Number(v)}
// 12-digit amplitudes, exact rational; common kinetic denominator.
const totals=Array.from({length:4},()=>Array(5).fill(0n)),count=Array(4).fill(0);
for(let rep of reps){let es=[...new Set(rep.a.ar.concat(rep.b.ar))],su=Array(192).fill(false);for(let e of es)su[e]=true;let m=best(rep.a,rep.b),sel=m.edges,sz=sel.length;if(sz>11)throw Error("staple moment count");let h=rep.ch.toString(2).replace(/0/g,"").length,st=0;
for(let t=0;t<64;t++){let tr=trans[t],rev=trans[id(...xyz(t).map(x=>-x))],La=sel.filter(e=>!su[rev[e.e]]),Lb=sel.filter(e=>!su[tr[e.e]]).map(e=>({e:tr[e.e],w:e.w}));let aw=La.reduce((s,x)=>s+x.w,0),bw=Lb.reduce((s,x)=>s+x.w,0),nb=La.map(a=>Lb.reduce((s,b,j)=>s+((Cf[a.e]&bm(b.e))?1<<j:0),0)),wb=new Uint8Array(1<<Lb.length),wa=new Uint8Array(1<<La.length),forbid=new Uint16Array(1<<La.length);for(let j=1;j<wb.length;j++){let q=j&-j;wb[j]=wb[j^q]+Lb[31-Math.clz32(q)].w}let keep=bw,full=wb.length-1;for(let j=1;j<wa.length;j++){let q=j&-j,i=31-Math.clz32(q);wa[j]=wa[j^q]+La[i].w;forbid[j]=forbid[j^q]|nb[i];keep=Math.max(keep,wa[j]+wb[full&~forbid[j]])}st+=capA(aw,bw,keep)}
if(!Number.isSafeInteger(st))throw Error('unsafe sum');totals[h][rep.k]+=BigInt(rep.n)*BigInt(st);count[h]+=rep.n;}
let out=[];for(let h=0;h<4;h++){let w=0n;for(let k=1;k<=4;k++){if(totals[h][k]===0n)continue;w+=ceil(totals[h][k]*r1**BigInt(12-2*k)*r2**BigInt(k),64n*BigInt(h===1||h===2?3:1)*r1d**BigInt(12-2*k)*r2d**BigInt(k))}out.push(w)}
return {count,totals:totals.map(r=>r.map(String)),out:out.map(String),eta:out.map(x=>Number(x)/1e12)};

})())
