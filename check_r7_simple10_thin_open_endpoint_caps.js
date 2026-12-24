
const assert=(b,m)=>{if(!b)throw Error(m)};
const id=(x,y)=>(x+4)%4+4*((y+4)%4),xy=v=>[v%4,v>>2],E=[],A=Array.from({length:16},()=>[]),em=new Map;
for(let v=0;v<16;v++)for(let d=0;d<2;d++){let p=xy(v);p[d]++;let w=id(...p),i=E.length;E.push([v,w]);em.set(Math.min(v,w)+"-"+Math.max(v,w),i);A[v].push([w,i]);A[w].push([v,i])}
const ei=(v,w)=>em.get(Math.min(v,w)+"-"+Math.max(v,w)),bit=i=>1n<<BigInt(i),face=[],conf=Array.from({length:32},(_,i)=>bit(i));
for(let v=0;v<16;v++){let p=xy(v),w=id(p[0]+1,p[1]),u=id(p[0],p[1]+1),q=id(p[0]+1,p[1]+1),es=[ei(v,w),ei(v,u),ei(w,q),ei(u,q)],m=es.reduce((a,b)=>a|bit(b),0n);face.push(m);for(let i of es)conf[i]|=m}
const area=new Map;for(let i=0;i<65536;i++){let m=0n,k=0;for(let j=0;j<16;j++)if(i>>j&1){m^=face[j];k++}if(!area.has(m)||area.get(m)>k)area.set(m,k)}
const S=10n**15n,ce=(a,b)=>(a+b-1n)/b,mp=(a,b)=>ce(a*b,S),p=x=>{let [a,b=""]=x.split(".");return BigInt(a||"0")*S+BigInt((b+"0".repeat(15)).slice(0,15))},
pw=(a,k)=>{let t=S;while(k--)t=mp(t,a);return t},rt=n=>{if(n===0n)return n;let x=1n<<BigInt(Math.ceil(n.toString(2).length/2));for(;;){let y=(x+n/x)>>1n;if(y>=x)return x*x===n?x:x+1n;x=y}},min=(a,b)=>a<b?a:b;
const fp=Array.from({length:9},(_,a)=>min(S,mp(p("1.000001"),pw(p(".402"),a))+mp(p(a===1?".55":".409"),pw(p(".402"),15-a))));
const f=m=>area.has(m)?fp[area.get(m)]:0n;
const mis=m=>{let es=[];for(let i=0;i<32;i++)if(m&bit(i))es.push(i);let best=0;function go(i,ban,k){if(i===es.length){if(k>best)best=k;return}go(i+1,ban,k);if(!(ban&bit(es[i])))go(i+1,ban|conf[es[i]],k+1)}go(0,0n,0);return best};
const paths=Array.from({length:16},()=>Array.from({length:8},()=>[]));
function go(v,seen,m,k){if(k){paths[v][k].push(m)}if(k===7)return;for(let[w,i]of A[v])if(!(seen&bit(w)))go(w,seen|bit(w),m|bit(i),k+1)}go(0,1n,0n,0);
const cache=new Map,norm=m=>{if(m===0n)return p(".04846");if(!cache.has(m)){let k=mis(m);cache.set(m,rt((S+3n*pw(p(".133746"),k))*S))}return cache.get(m)};
const caps={"1,1":".426","1,3":".292","1,5":".226","1,7":".178","2,2":".276","2,4":".230","2,6":".204","3,3":".141","3,5":".126","4,4":".295"},tails={1:".125",2:".144",3:".06370",4:".2381"},out={};
for(let [v,d,low]of [[1,1,[1,3]],[2,2,[2]],[5,2,[2]],[6,3,[3]],[10,4,[4]]])for(let k=d;k<=7;k+=2){if(k>8-d)continue;let max=0n,ac=paths[v][k].length,bc=paths[v][8-k].length;for(let a of paths[v][k])for(let b of paths[v][8-k]){let z=0n;for(let l of low)for(let g of paths[v][l])z+=mp(mp(pw(p(".2402"),l),f(a^g)),norm(b^g));if(z>max)max=z}let cap=caps[d+","+k];assert(max+p(tails[d])+p(".04846")<p(cap),"endpoint "+d+","+k);out[d+","+k+","+v]={max:Number(max)/Number(S),ac,bc,low:low.map(l=>paths[v][l].length),cap}}
const edges=[];for(let v=0;v<16;v++)for(let [w] of A[v])edges.push([v,w]);
const adj=edges.map(([u,v])=>edges.map(([s,t],i)=>s===v&&t!==u?i:-1).filter(i=>i>=0)),N=40,B=Array(N+1).fill(0n),C=Array(N+1).fill(0n);
let a=edges.map(([u,v])=>u===0?1n:0n),mat=Array.from({length:64},(_,i)=>Array.from({length:64},(_,j)=>i===j?1n:0n));
for(let l=1;l<=N;l++){if(l>1){let b=Array(64).fill(0n);for(let i=0;i<64;i++)for(let j of adj[i])b[j]+=a[i];a=b}B[l]=a.reduce((s,c,i)=>s+(edges[i][1]===10?c:0n),0n);let next=Array.from({length:64},()=>Array(64).fill(0n));for(let i=0;i<64;i++)for(let j=0;j<64;j++)if(mat[i][j])for(let k of adj[j])next[i][k]+=mat[i][j];mat=next;C[l]=mat.reduce((s,r,i)=>s+r[i],0n)}
const F=Array(N+1).fill(0n);for(let l=1;l<=N;l++){F[l]=B[l];for(let k=4;k<l;k++)F[l]+=(C[k]/4n)*F[l-k]}
const den=1000n**40n,sum=(xs,start,base)=>xs.reduce((z,c,d)=>d<start?z:z+c*BigInt(base)**BigInt(d)*1000n**BigInt(40-d),0n);
assert(sum(B,1,200)*10000n<490n*den,"A(.2)");
assert(sum(C,1,200)*1000000n<460631n*den,"C(.2)");
assert(4n*3n**41n*5n*1000000000000n<2674n*3n*5n**41n*2n,"A tail");
assert(64n*3n**41n*5n*10000000000n<1284n*5n**41n*2n,"C tail");
const tail=ce(sum(F,6,121)*S,den)+ce(S*121n**41n,2n*200n**41n);
assert(tail<p(".000424737"),"d4 tail");
assert(mp(p("11.55"),rt(tail*S))<p(".2381"),"d4 endpoint discarded");
return {out,tail:Number(tail)/Number(S)};

