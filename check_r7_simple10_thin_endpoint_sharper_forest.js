
const assert=(b,m)=>{if(!b)throw Error(m)},id=(x,y)=>(x+4)%4+4*((y+4)%4),E=[],A=Array.from({length:16},()=>[]);
for(let v=0;v<16;v++)for(let i of [0,1]){let p=[v%4,v>>2];p[i]++;let w=id(...p),j=E.length;E.push([v,w]);A[v].push([w,j]);A[w].push([v,j])}
const B=Array.from({length:16},()=>Array.from({length:13},()=>new Set)),C=Array.from({length:11},()=>new Set),vs=[1,2,5,6,10];
function go(v,prev,k,code){if(vs.includes(v)&&k>=1)B[v][k].add(code);if(k===12)return;for(let [w,j]of A[v])if(w!==prev)go(w,v,k+1,code+(1n<<BigInt(j*4)))}go(0,-1,0,0n);
for(let s=0;s<16;s++)for(let [w,j]of A[s]){function cgo(v,prev,k,code){if(v===s&&k>=4&&prev!==w)C[k].add(code);if(k===10)return;for(let[z,l]of A[v])if(z!==prev)cgo(z,v,k+1,code+(1n<<BigInt(4*l)))}cgo(w,s,1,1n<<BigInt(j*4))}
function factor(code){let es=[];for(let i=0;i<32;i++){let n=Number(code>>BigInt(4*i)&15n);if(n)es.push([i,n])}es.sort((a,b)=>b[1]-a[1]);let pa=Array.from({length:16},(_,i)=>i),root=x=>{while(pa[x]!==x)x=pa[x];return x};let z=1n;for(let[i,n]of es){let[u,v]=E[i],x=root(u),y=root(v);if(x===y)z*=BigInt((n+1)**2);else pa[x]=y}return z}
const lo={},counts={};
for(let v of vs){let S=Array.from({length:13},()=>new Set),rows={},q=Array(13).fill(0n);
for(let d=1;d<=12;d++){S[d]=new Set(B[v][d]);for(let k=4;k<d;k+=2)for(let x of S[d-k])for(let y of C[k])S[d].add(x+y);let sum=0n;for(let z of S[d])sum+=factor(z);q[d]=sum;if(S[d].size)rows[d]=[B[v][d].size,S[d].size,String(sum)]}lo[v]=q;counts[v]=rows;}
const edges=[];for(let v=0;v<16;v++)for(let [w]of A[v])edges.push([v,w]);
const adj=edges.map(([u,v])=>edges.map(([s,t],i)=>s===v&&t!==u?i:-1).filter(i=>i>=0)),N=40,As=vs.map(()=>Array(N+1).fill(0n)),Cs=Array(N+1).fill(0n);
let a=edges.map(([u,v])=>u===0?1n:0n),mat=Array.from({length:64},(_,i)=>Array.from({length:64},(_,j)=>i===j?1n:0n));
for(let l=1;l<=N;l++){if(l>1){let b=Array(64).fill(0n);for(let i=0;i<64;i++)for(let j of adj[i])b[j]+=a[i];a=b}for(let h=0;h<vs.length;h++)As[h][l]=a.reduce((s,c,i)=>s+(edges[i][1]===vs[h]?c:0n),0n);let next=Array.from({length:64},()=>Array(64).fill(0n));for(let i=0;i<64;i++)for(let j=0;j<64;j++)if(mat[i][j])for(let k of adj[j])next[i][k]+=mat[i][j];mat=next;Cs[l]=mat.reduce((s,r,i)=>s+r[i],0n)}
const S=10n**20n,ce=(a,b)=>(a+b-1n)/b,mp=(a,b)=>ce(a*b,S),p=x=>{let [a,b=""]=x.split(".");return BigInt(a||"0")*S+BigInt((b+"0".repeat(20)).slice(0,20))},
pw=(a,k)=>{let t=S;while(k--)t=mp(t,a);return t},rt=n=>{if(n===0n)return n;let x=1n<<BigInt(Math.ceil(n.toString(2).length/2));for(;;){let y=(x+n/x)>>1n;if(y>=x)return x*x===n?x:x+1n;x=y}},
den=1000n**40n,sum=(xs,start,base)=>xs.reduce((z,c,d)=>d<start?z:z+c*BigInt(base)**BigInt(d)*1000n**BigInt(40-d),0n);
assert(sum(Cs,1,200)*1000000n<460631n*den,"C(.2)");
assert(4n*3n**41n*5n*1000000000000n<2674n*3n*5n**41n*2n,"A tail");
assert(64n*3n**41n*5n*10000000000n<1284n*5n**41n*2n,"C tail");
const lowStart={1:5,2:4,5:4,6:5,10:6},tc={1:".10446",2:".13887",5:".13887",6:".06362",10:".02470"},out={};
for(let h=0;h<vs.length;h++){let v=vs[h],F=Array(N+1).fill(0n),A=As[h];assert(sum(A,1,200)*1000n<244n*den,"A(.2)");for(let l=1;l<=N;l++){F[l]=A[l];for(let k=4;k<l;k++)F[l]+=(Cs[k]/4n)*F[l-k]}let tail=ce(sum(F,13,121)*S,den)+ce(S*121n**41n,2n*200n**41n),l=0n;for(let d=lowStart[v];d<=12;d++)l+=lo[v][d]*pw(p(".2402"),2*d);let er=mp(p("11.55"),rt((tail+l)*S));assert(er<p(tc[v]),"endpoint tail "+v);out[v]={tail:Number(tail)/Number(S),low:Number(l)/Number(S),err:Number(er)/Number(S)}}
const lowCaps={"1,1":".252354","1,3":".117771","1,5":".051713","1,7":".003837","2,2":".082501","2,4":".037027","2,6":".011219","3,3":".027843","3,5":".013389","4,4":".008211"};
const final={"1,1":".406","1,3":".271","1,5":".205","1,7":".157","2,2":".270","2,4":".225","2,6":".199","3,3":".140","3,5":".126","4,4":".082"};
for(let key in final){let d=key[0],v=({1:1,2:2,3:6,4:10})[d];assert(p(lowCaps[key])+p(tc[v])+p(".04846")<p(final[key]),"final "+key)}
return {counts,out,final};
