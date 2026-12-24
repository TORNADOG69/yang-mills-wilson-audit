
const Q=10n**18n,ceil=(a,b)=> (a+b-1n)/b,dec=x=>{let [a,b=""]=String(x).split(".");return BigInt(a||"0")*Q+BigInt((b+"0".repeat(18)).slice(0,18))},mul=(a,b)=>ceil(a*b,Q),sq=a=>mul(a,a),pw=(a,n)=>{let b=Q;while(n--)b=mul(b,a);return b},A=(b,m)=>{if(!b)throw Error(m)},min=(a,b)=>a<b?a:b;
const rr=dec(".2402"),t=sq(rr);
// Degree second moment, bound finite terms plus geometric-polynomial tail using ratio <=.07 from d>=40.
let m=mul(dec(".01336"),dec("16"));for(let d=6;d<=40;d+=2)m+=mul(dec("52"),mul(pw(rr,d),dec(String(d*d-16))));
m+=ceil(mul(dec("52"),mul(pw(rr,42),dec(String(42*42-16))))*100n,93n);A(m<dec(".444222"),"degree square");
A(sq(dec("8.063"))>=dec("65"),"sqrt65");
A(dec(".886904")+ceil(4n*dec(".444222"),32n)+mul(dec("8.063"),dec(".00001195"))<dec(".942529"),"same bond");
A(sq(dec(".02956")-mul(dec("32"),sq(dec(".004808"))))>sq(dec(".019613"))+mul(sq(dec(".52")),dec(".001649")),"adjacent");
A(sq(dec(".00902")-mul(dec("32"),sq(dec(".004808"))))>sq(dec(".000739741"))+mul(dec(".029"),sq(dec(".019613")))+mul(sq(dec(".0145")),sq(dec(".52"))),"opposite");
A(dec(".942529")+2n*dec(".02956")+dec(".00902")<dec("1.011"),"all temporal");
const xyz=v=>[v%4,(v>>2)%4,v>>4],id=(x,y,z)=>((x+4)%4)+4*((y+4)%4)+16*((z+4)%4),adj=Array.from({length:64},()=>[]),E=[];
for(let v=0;v<64;v++)for(let a=0;a<3;a++){let p=xyz(v);p[a]++;let w=id(...p),i=E.length;E.push([v,w,a]);adj[v].push([w,i,a,1]);adj[w].push([v,i,a,-1])}
const loops=[],P=[];for(let N of [4,8])for(let s=0;s<64;s++){function dfs(v,path,edges,disp){if(path.length===N){for(let[w,e,a,d]of adj[v])if(w===s&&path[1]<v){let D=disp.slice();D[a]+=d;let l={path,es:[...edges,e],par:D.map(x=>Math.abs(x)/4%2)};if(N===8)loops.push(l);else if(!l.par.some(Boolean))P.push(l)}return}for(let[w,e,a,d]of adj[v])if(w>s&&!path.includes(w)){let D=disp.slice();D[a]+=d;dfs(w,[...path,w],[...edges,e],D)}}dfs(s,[s],[],[0,0,0])}
A(loops.length===39840&&P.length===192,"counts");
const bm=e=>1n<<BigInt(e),mask=l=>l.es.reduce((m,e)=>m|bm(e),0n),C=E.map((e,i)=>bm(i));
for(let p of P){let m=mask(p);for(let e of p.es)C[e]|=m}
function mis(m){if(!m)return 0;let b=m&(-m),i=b.toString(2).length-1;return Math.max(mis(m^b),1+mis(m&~C[i]))}
const r=dec(".0145"),h4=dec(".000000174"),ep=dec(".000192"),K=[dec("1.421"),dec("1.218")],sqrtK=[dec("1.1921"),dec("1.1037")],sqrtKV=[dec("1.262"),dec("1.169")],VN=dec("1.12002");
for(let i=0;i<2;i++){A(sq(sqrtK[i])>=K[i],"sqrt K");A(sq(sqrtKV[i])>=mul(K[i],VN),"sqrt KV")}
const caps={"1:1":".440","1:3":".322","1:5":".272","2:2":".339","2:4":".260","3:3":".176"};
let count=[0,0,0],sum=[0n,0n,0n],sub=[[0n,0n],[0n,0n],[0n,0n]];
for(let g of loops){let ch=g.par.reduce((a,b)=>a+b,0);count[ch]++;if(ch===2)continue;let k=K[ch],sk=sqrtK[ch],skv=sqrtKV[ch],N=ch?4n:16n,sn=ch?2n:4n,V=Q+3n*pw(dec(".341953"),mis(mask(g)));A(V+16n*h4<VN,"V");
 let best=1000n*Q;
 for(let a=0;a<3;a++){
  let cs=[...new Set(g.path.map(v=>xyz(v)[a]))],nt=g.es.filter(e=>E[e][2]===a).length;
  if(cs.length===1){
   // same slice correction: K+16Nh4; distant mean error 16 h4 (1+h4)
   let err=sn*mul(16n*h4,Q+h4);
   let val=mul(k+16n*N*h4,V)+2n*sq(mul(skv,r+pw(r,3))+err)+sq(mul(skv,2n*sq(r))+err);
   best=min(best,val);continue;
  }
  if(cs.length!==2||nt!==2)continue;let lo=cs.find(i=>!cs.includes((i+3)%4)),hi=(lo+1)%4,top=g.es.filter(e=>E[e][2]!==a&&xyz(E[e][0])[a]===hi).length,bottom=6-top;
  let temporal=g.es.filter(e=>E[e][2]===a),ee=temporal.map(e=>E[e].find((v,j)=>j<2&&xyz(v)[a]===lo)),X=xyz(ee[0]),Y=xyz(ee[1]),d=[0,1,2].filter(j=>j!==a).reduce((s,j)=>s+Math.min(Math.abs(X[j]-Y[j]),4-Math.abs(X[j]-Y[j])),0);
  let a0=caps[d+":"+top],a1=caps[d+":"+bottom];A(a0&&a1,"endpoint classes");let n0=dec(a0),n1=dec(a1),err=sn*ep;
  let val=sq(mul(sk,n0)+err)+sq(mul(sk,n1)+err)+sq(mul(sk,mul(r,n0)+mul(sq(r),n1))+err)+sq(mul(sk,mul(r,n1)+mul(sq(r),n0))+err);
  best=min(best,val);
 }
 A(best<1000n*Q,"axis");let tm=ch?0n:mul(dec("1.011"),V);sum[ch]+=best+tm;sub[ch][0]+=best;sub[ch][1]+=tm;
}
A(count.join(",")==="13248,23616,2976","sectors");
A(sum[0]<dec("18840"),"neutral sum");A(sum[1]<dec("9000"),"single sum");
A(mul(sum[0],pw(rr,12))<dec(".000695"),"neutral weighted");A(mul(sum[1],pw(rr,12))<dec(".000333"),"single weighted");
A(mul(sum[0]+sum[1],pw(rr,12))<dec(".001004"),"total weighted");
console.log({count,sum:sum.map(x=>Number(x)/Number(Q)),weighted:Number(mul(sum[0]+sum[1],pw(rr,12)))/Number(Q),status:"PASS"})

