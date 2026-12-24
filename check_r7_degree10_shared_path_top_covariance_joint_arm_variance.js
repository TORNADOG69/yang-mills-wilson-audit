
const xyz=v=>[v%4,(v>>2)%4,v>>4],id=(x,y,z)=>((x+4)%4)+4*((y+4)%4)+16*((z+4)%4),key=(a,b)=>Math.min(a,b)*64+Math.max(a,b),E=[],adj=Array.from({length:64},()=>[]),Eid=new Map;
for(let v=0;v<64;v++)for(let a=0;a<3;a++){let p=xyz(v);p[a]++;let w=id(...p),i=E.length,c=1n<<BigInt(4*i);E.push([v,w,a]);Eid.set(key(v,w),i);adj[v].push([w,i,c]);adj[w].push([v,i,c])}

let loops=[];for(let L of[4,6])for(let s=0;s<64;s++){function dfs(v,path,es,disp){if(path.length===L){for(let[w,e]of adj[v])if(w===s&&path[1]<v){let ar=es.concat(e),ch=[0,0,0];for(let i of ar){let[u,t,a]=E[i];if(xyz(u)[a]===3&&xyz(t)[a]===0)ch[a]^=1}let n=ch.reduce((a,b)=>a+b,0),a=L===4?(n?"W":"P"):(n?"C":new Set(ar.map(i=>E[i][2])).size===2?"R":"N");if(a==="N"){let cnt=[0,1,2].map(k=>ar.filter(i=>E[i][2]===k).length);let shared=0;for(let k=0;k<3;k++){let cs=[...new Set(path.map(v=>xyz(v)[k]))],lo=cs.find(x=>!cs.includes((x+3)%4)),hi=(lo+1)%4;let top=ar.filter(i=>E[i][2]!==k&&xyz(E[i][0])[k]===hi),bot=ar.filter(i=>E[i][2]!==k&&xyz(E[i][0])[k]===lo);if(top.length===2&&bot.length===2){let mt=new Set(top.map(i=>{let[u,t]=E[i],p=xyz(u),q=xyz(t);p[k]=q[k]=lo;return Eid.get(key(id(...p),id(...q)))}));if(bot.every(i=>mt.has(i)))shared++}}a=shared?"H":"S"}let m=path.reduce((s,v)=>s|1n<<BigInt(v),0n);loops.push({L,path,ar,ch,type:a,m,counts:{}})}return}for(let[w,e]of adj[v])if(w>s&&!path.includes(w))dfs(w,path.concat(w),es.concat(e),disp)}dfs(s,[s],[],[])}


const bm=e=>1n<<BigInt(e),mask=es=>es.reduce((s,e)=>s|bm(e),0n),pop=m=>{let n=0;while(m){m&=m-1n;n++}return n},bi=b=>b.toString(2).length-1;
let A=loops.filter(l=>l.L===4),B=loops.filter(l=>l.L===6),C=E.map((x,i)=>bm(i));for(let a of A){a.em=mask(a.ar);if(a.type==="P")for(let e of a.ar)C[e]|=a.em}for(let b of B)b.em=mask(b.ar);
let rows=[],rowmap=new Map;for(let a of A)for(let b of B){let h=a.em&b.em;if(!h)continue;let k=pop(h),ch=a.ch.reduce((s,x,i)=>s+((x^b.ch[i])<<i),0),em=a.em|b.em,l={a,b,h,k,ch,em};rows.push(l);rowmap.set(em+":"+h,rows.length-1)}
if(rows.length!==61440||rowmap.size!==rows.length)throw Error("rows "+rows.length+" "+rowmap.size);
function rowVariance(l){let ar=[...new Set(l.a.ar.concat(l.b.ar))],L=ar.length,adj=ar.map(e=>ar.reduce((s,f,j)=>s+((C[e]&bm(f))?(1<<j):0),0)),Qv=10n**24n,rv=341953n,Dv=1000000n,v=48n*Qv/10n,ceilv=(a,b)=>(a+b-1n)/b,powv=n=>ceilv(Qv*rv**BigInt(n),Dv**BigInt(n));for(let mask=1;mask<(1<<L);mask++){let p=0,q=0,ok=true;for(let i=0;i<L;i++)if(mask>>i&1){if((l.h&bm(ar[i]))||((adj[i]&mask)!==(1<<i))){ok=false;break}if(l.a.em&bm(ar[i]))p++;else q++}if(ok){let x=powv(p),y=powv(q),z=Qv+2n*x+2n*y+7n*ceilv(x*y,Qv);if(z<v)v=z}}let tiers=[1350n,1565n,1745n,1860n,2200n,3187n,4800n],vv=tiers.findIndex(x=>x*Qv/1000n>=v);if(vv<0)throw Error('variance tier');return vv}
let perms=[[0,1,2],[0,2,1],[1,0,2],[1,2,0],[2,0,1],[2,1,0]],seen=new Set,reps=[];
for(let i=0;i<rows.length;i++)if(!seen.has(i)){let l=rows[i],os=new Set;for(let p of perms)for(let sg=0;sg<8;sg++)for(let t=0;t<64;t++){let sh=xyz(t),f=v=>{let c=xyz(v);return id(...p.map((a,j)=>sh[j]+(((sg>>j)&1)?-1:1)*c[a]))},em=a=>mask(a.ar.map(e=>Eid.get(key(f(E[e][0]),f(E[e][1]))))),a=em(l.a),b=em(l.b),j=rowmap.get((a|b)+":"+(a&b));if(j===undefined)throw Error("orb");os.add(j)}let vv=rowVariance(l);for(let j of os){seen.add(j);rows[j].v=vv}reps.push([l,os.size])}
function conf(m){let q=0n;while(m){let b=m&(-m),i=bi(b);q|=C[i];m^=b}return q}
for(let l of rows)l.conf=conf(l.em);
let memo=new Map,call=0;
function opt(m,h){if(!m)return 0;h&=m;let key=m+":"+h,v=memo.get(key);if(v!==undefined)return v;call++;
 let a=m&(-m),rest=m^a,i=bi(a),n=C[i]&rest,x=(a&h)?5:2;
 if(!n)v=x+opt(rest,h);
 else { // split disconnected conflict components; first component may small
  let c=a,front=a;
  while(front){let next=0n;while(front){let b=front&(-front);next|=C[bi(b)]&m;front^=b}front=next&~c;c|=front}
  if(c!==m)v=opt(c,h)+opt(m^c,h);
  else { // choose max degree within m
   let best=pop(n),q=rest;while(q){let b=q&(-q),j=bi(b),k=pop(C[j]&m)-1;if(k>best){best=k;a=b;i=j;if(k>=6)break}q^=b}
   x=(a&h)?5:2;v=Math.max(opt(m^a,h),x+opt(m&~C[i],h));
  }
 }
 if(memo.size<800000)memo.set(key,v);return v
}

const Q=10n**24n,ce=(a,b)=>(a+b-1n)/b,P=x=>{let[a,b=""]=String(x).split(".");return BigInt(a||"0")*Q+BigInt((b+"0".repeat(24)).slice(0,24))},mp=(a,b)=>ce(a*b,Q),pw=(a,n)=>{let b=Q;while(n--)b=mp(b,a);return b},num=x=>Number(x)/Number(Q),min=(a,b)=>a<b?a:b;
let r=P('.658048'),r1=P('.2402'),r2=P('.039227'),lambda=[mp(r2,pw(r1,8)),mp(pw(r2,2),pw(r1,6)),mp(pw(r2,3),pw(r1,4))],tots=[0n,0n,0n],VT=[1350n,1565n,1745n,1860n,2200n,3187n,4800n].map(x=>x*Q/1000n),pow=Array.from({length:61},(_,w)=>pw(r,w)),one=VT.map(v=>pow.map(p=>mp(12n*p,v))),joint=pow.map(p=>144n*p),VV=VT.map(v=>VT.map(u=>mp(v,u)));
for(let [a,n]of reps){let z=pop(BigInt(a.ch)),hist=Array(3).fill(0n);for(let b of rows){if(a.ch!==b.ch)continue;let x=a.em&~b.em,y=b.em&~a.em,w=opt(x|y,(a.h&x)|(b.h&y)),wa=opt(x,a.h&x),wb=opt(y,b.h&y),v=min(VV[a.v][b.v],min(one[b.v][wa],min(one[a.v][wb],joint[w])));hist[b.k-1]+=v}
for(let k=0;k<3;k++)tots[z]+=BigInt(n)*mp(hist[k],mp(lambda[a.k-1],lambda[k]));}
if(!(tots[0]<P('.000048858')&&tots[1]<P('.000008734')&&tots[2]<P('.000000022404')))throw Error('theta10 row variance guard');return {orbits:reps.length,calls:call,tots:tots.map(num),total:num(tots.reduce((a,b)=>a+b,0n))};
