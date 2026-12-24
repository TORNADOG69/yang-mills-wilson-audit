
const xyz=v=>[v%4,(v>>2)%4,v>>4],id=(x,y,z)=>((x+4)%4)+4*((y+4)%4)+16*((z+4)%4),key=(a,b)=>Math.min(a,b)*64+Math.max(a,b),E=[],adj=Array.from({length:64},()=>[]),Eid=new Map;
for(let v=0;v<64;v++)for(let a=0;a<3;a++){let p=xyz(v);p[a]++;let w=id(...p),i=E.length,c=1n<<BigInt(4*i);E.push([v,w,a]);Eid.set(key(v,w),i);adj[v].push([w,i,c]);adj[w].push([v,i,c])}

let loops=[];for(let L of[4,6])for(let s=0;s<64;s++){function dfs(v,path,es,disp){if(path.length===L){for(let[w,e]of adj[v])if(w===s&&path[1]<v){let ar=es.concat(e),ch=[0,0,0];for(let i of ar){let[u,t,a]=E[i];if(xyz(u)[a]===3&&xyz(t)[a]===0)ch[a]^=1}let n=ch.reduce((a,b)=>a+b,0),a=L===4?(n?"W":"P"):(n?"C":new Set(ar.map(i=>E[i][2])).size===2?"R":"N");if(a==="N"){let cnt=[0,1,2].map(k=>ar.filter(i=>E[i][2]===k).length);let shared=0;for(let k=0;k<3;k++){let cs=[...new Set(path.map(v=>xyz(v)[k]))],lo=cs.find(x=>!cs.includes((x+3)%4)),hi=(lo+1)%4;let top=ar.filter(i=>E[i][2]!==k&&xyz(E[i][0])[k]===hi),bot=ar.filter(i=>E[i][2]!==k&&xyz(E[i][0])[k]===lo);if(top.length===2&&bot.length===2){let mt=new Set(top.map(i=>{let[u,t]=E[i],p=xyz(u),q=xyz(t);p[k]=q[k]=lo;return Eid.get(key(id(...p),id(...q)))}));if(bot.every(i=>mt.has(i)))shared++}}a=shared?"H":"S"}let m=path.reduce((s,v)=>s|1n<<BigInt(v),0n);loops.push({L,path,ar,ch,type:a,m,counts:{}})}return}for(let[w,e]of adj[v])if(w>s&&!path.includes(w))dfs(w,path.concat(w),es.concat(e),disp)}dfs(s,[s],[],[])}


const Q=10n**18n,ce=(a,b)=>(a+b-1n)/b,P=x=>{let[a,b=""]=String(x).split(".");return BigInt(a||"0")*Q+BigInt((b+"0".repeat(18)).slice(0,18))},mp=(a,b)=>ce(a*b,Q),sq=a=>mp(a,a),pw=(a,n)=>{let b=Q;while(n--)b=mp(b,a);return b},min=(a,b)=>a<b?a:b,A0=(b,m)=>{if(!b)throw Error(m)},num=x=>Number(x)/Number(Q),bm=e=>1n<<BigInt(e),mask=e=>e.reduce((s,i)=>s|bm(i),0n),pop=m=>{let n=0;while(m){m&=m-1n;n++}return n};
let A=loops.filter(l=>l.L===4),B=loops.filter(l=>l.L===6),C=E.map((x,i)=>bm(i));for(let a of A){a.em=mask(a.ar);if(a.type==="P")for(let e of a.ar)C[e]|=a.em}
for(let b of B)b.em=mask(b.ar);
function conf(m){let q=0n;while(m){let b=m&(-m),i=b.toString(2).length-1;q|=C[i];m^=b}return q}
let rows=[],rowmap=new Map;for(let a of A)for(let b of B)if(!(a.em&b.em)&&pop(a.m&b.m)===2){
 let ch=a.ch.reduce((s,x,i)=>s+((x^b.ch[i])<<i),0),VA=a.type==="P"?P("1.434"):P("1.042"),VB=b.type==="C"?P("1.042"):P("1.351"),V=mp(VA,VB),opts=[];
 function add(m,M){if(M<V)opts.push({m,B:conf(m),M})}
 add(a.em,mp(sq(a.type==="P"?P(".6914"):P(".376")),VB));for(let e of a.ar)add(a.em^bm(e),mp(sq(a.type==="P"?P(".9014"):P(".570")),VB));
 for(let s=1;s<(1<<6);s++){let m=0n,good=true,n=0;for(let j=0;j<6;j++)if(s>>j&1){let e=b.ar[j];if(m&C[e]){good=false;break}m|=bm(e);n++}if(good)add(m,4n*mp(pw(P(".658048"),2*n),VA))}
 opts.sort((x,y)=>x.M<y.M?-1:x.M>y.M?1:0);let l={a,b,ch,V,opts,em:a.em|b.em},i=rows.length;rows.push(l);rowmap.set(a.em+":"+b.em,i)
}
A0(rows.length===5760,"four-path rows");
let perms=[[0,1,2],[0,2,1],[1,0,2],[1,2,0],[2,0,1],[2,1,0]],seen=new Set,reps=[];
for(let i=0;i<rows.length;i++)if(!seen.has(i)){let l=rows[i],os=new Set;for(let p of perms)for(let sg=0;sg<8;sg++)for(let t=0;t<64;t++){let sh=xyz(t),f=v=>{let c=xyz(v);return id(...p.map((a,j)=>sh[j]+(((sg>>j)&1)?-1:1)*c[a]))},em=a=>mask(a.ar.map(e=>Eid.get(key(f(E[e][0]),f(E[e][1]))))),j=rowmap.get(em(l.a)+":"+em(l.b));A0(j!==undefined,"orb hit");os.add(j)}for(let j of os)seen.add(j);reps.push([l,os.size])}
let total=[0n,0n],res=[];for(let [a,n]of reps){let s=0n,ct=0;for(let b of rows){if(a.ch!==b.ch)continue;ct++;let aa=a.opts.filter(x=>!(x.m&b.em)),bb=b.opts.filter(x=>!(x.m&a.em)),v=mp(a.V,b.V);
 if(aa.length)v=min(v,mp(aa[0].M,b.V));if(bb.length)v=min(v,mp(bb[0].M,a.V));
 for(let x of aa)for(let y of bb)if(!(x.B&y.m))v=min(v,mp(x.M,y.M));s+=v;}
 total[a.ch?1:0]+=BigInt(n)*s;res.push({n,charge:a.ch,a:a.a.type,b:a.b.type,ct,row:num(s)})
}
let r=P(".2402"),out=total.map(s=>mp(s,pw(r,20)));A0(out[0]<P(".000001262")&&out[1]<P(".000000274"),"subframe cap");
return {rows:rows.length,reps:res,total:total.map(num),E:out.map(num)};

