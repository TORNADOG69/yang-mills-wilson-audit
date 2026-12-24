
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
let memo=new Map,call=0;
function opt(m,h){if(!m)return 0;h&=m;let key=m+":"+h,v=memo.get(key);if(v!==undefined)return v;call++;
 let a=m&(-m),rest=m^a,i=bi(a),n=Cf[i]&rest,x=(a&h)?5:2;
 if(!n)v=x+opt(rest,h);
 else { // split disconnected conflict components; first component may small
  let c=a,front=a;
  while(front){let next=0n;while(front){let b=front&(-front);next|=Cf[bi(b)]&m;front^=b}front=next&~c;c|=front}
  if(c!==m)v=opt(c,h)+opt(m^c,h);
  else { // choose max degree within m
   let best=pop(n),q=rest;while(q){let b=q&(-q),j=bi(b),k=pop(Cf[j]&m)-1;if(k>best){best=k;a=b;i=j;if(k>=6)break}q^=b}
   x=(a&h)?5:2;v=Math.max(opt(m^a,h),x+opt(m&~Cf[i],h));
  }
 }
 if(memo.size<800000)memo.set(key,v);return v
}

const Q=10n**24n,ce=(a,b)=>(a+b-1n)/b,P=x=>{let[a,b=""]=String(x).split(".");return BigInt(a||"0")*Q+BigInt((b+"0".repeat(24)).slice(0,24))},mp=(a,b)=>ce(a*b,Q),pw=(a,n)=>{let b=Q;while(n--)b=mp(b,a);return b},num=x=>Number(x)/Number(Q),min=(a,b)=>a<b?a:b,r=P('.658048'),r1=P('.2402'),r2=P('.039227'),kappa=ce(Q+3n*P('.341953'),4n),F=[0n,ce(64n*Q,3n),16n*Q],V=F.map(f=>mp(f,kappa)),lambda=[0n,...[1,2,3].map(k=>mp(pw(r2,k),pw(r1,12-2*k)))],pow=Array.from({length:61},(_,w)=>pw(r,w)),tab0=Array.from({length:3},(_,a)=>F.map((f,b)=>mp(V[a],V[b]))),tabA=F.map(f=>V.map(v=>pow.map(p=>mp(mp(f,v),p)))),tabJ=F.map(f=>F.map(g=>pow.map(p=>mp(mp(f,g),p)))),tots=[0n,0n,0n];
for(let [a,n]of reps){let z=pop(BigInt(a.q)),hist=Array(4).fill(0n);for(let b of rows){if(a.q!==b.q)continue;let x=a.em&~b.em,y=b.em&~a.em,w=opt(x|y,(a.h&x)|(b.h&y)),wa=opt(x,a.h&x),wb=opt(y,b.h&y),v=min(tab0[a.p][b.p],min(tabA[a.p][b.p][wa],min(tabA[b.p][a.p][wb],tabJ[a.p][b.p][w])));hist[b.k]+=v}for(let k=1;k<=3;k++)tots[z]+=BigInt(n)*mp(hist[k],mp(lambda[a.k],lambda[k]));}
return {pairs,rows:rows.length,modes:nr,tab,orbits:reps.length,dups:rows.reduce((s,l)=>s+l.dups,0),calls:call,tots:tots.map(num),total:num(tots.reduce((a,b)=>a+b,0n))};