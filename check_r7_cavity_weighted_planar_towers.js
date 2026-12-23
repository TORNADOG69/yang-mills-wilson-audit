// Exact local incidence and beta=1.12 bounds for isolated plane cube bumps.
const L=12,mod=x=>(x%L+L)%L,add=(x,mu,s=1)=>x.map((a,i)=>mod(a+(i===mu?s:0))),pk=(x,i,j)=>[...x,i,j].join(","),lk=(x,i)=>[...x,i].join(","),pp=s=>s.split(",").map(Number),links=s=>{let a=pp(s),x=a.slice(0,4),i=a[4],j=a[5];return [lk(x,i),lk(add(x,j),i),lk(x,j),lk(add(x,i),j)]},inc=s=>{let a=pp(s),x=a.slice(0,4),i=a[4],p=[];for(let j=0;j<4;j++)if(j!==i)p.push(pk(x,Math.min(i,j),Math.max(i,j)),pk(add(x,j,-1),Math.min(i,j),Math.max(i,j)));return p};
let C=new Set();for(let i=0;i<L;i++)for(let j=0;j<L;j++)C.add(pk([i,j,0,0],0,1));
function bump(C,x){C.delete(pk(x,0,1));C.add(pk(add(x,2),0,1));for(let i of [0,1]){let j=1-i;C.add(pk(x,i,2));C.add(pk(add(x,j),i,2))}}
function out(C){let K=new Set([...C].flatMap(links)),D=new Set([...K].flatMap(inc));for(let p of C)D.delete(p);return D}
let B=out(C),C1=new Set(C);bump(C1,[2,2,0,0]);let A=out(C1),added=[...A].filter(p=>!B.has(p)).length,lost=[...B].filter(p=>!A.has(p)).length;if(B.size!==8*C.size||added!==25||lost!==4||C1.size-C.size!==4)throw Error('incidence');
for(let h=2;h<=6;h++){bump(C1,[2,2,h-1,0]);let Q=out(C1),newN=[...Q].filter(p=>!B.has(p)).length;if(newN!==29*h-4||Q.size-B.size!==29*h-8||C1.size-C.size!==4*h)throw Error('tower incidence '+h)}
const gcd=(a,b)=>{if(a<0n)a=-a;while(b){let r=a%b;a=b;b=r}return a||1n};const F=(a,b=1)=>{a=BigInt(a);b=BigInt(b);let d=gcd(a,b);return [a/d,b/d]},plus=(a,b)=>F(a[0]*b[1]+b[0]*a[1],a[1]*b[1]),sub=(a,b)=>F(a[0]*b[1]-b[0]*a[1],a[1]*b[1]),mul=(a,b)=>F(a[0]*b[0],a[1]*b[1]),div=(a,b)=>F(a[0]*b[1],a[1]*b[0]),pow=(a,n)=>F(a[0]**BigInt(n),a[1]**BigInt(n)),gt=(a,b)=>a[0]*b[1]>b[0]*a[1];
const fac=n=>{let z=1n;for(let i=2;i<=n;i++)z*=BigInt(i);return z};
function I(n){let t=F(14n**BigInt(n),25n**BigInt(n)*fac(n)),S=t;for(let k=1;k<=6;k++){t=mul(t,F(196,625*k*(n+k)));S=plus(S,t)}t=mul(t,F(196,625*7*(n+7)));return {lo:S,hi:plus(S,div(t,sub(F(1),F(196,625*8*(n+8)))))}} 
const rhi=div(I(2).hi,I(1).lo),rlo=div(I(2).lo,I(1).hi),zhi=mul(F(25,14),I(1).hi),zlo=mul(F(25,14),I(1).lo),thi=mul(rhi,pow(zhi,8)),tlo=mul(rlo,pow(zlo,8)),whi=mul(pow(rhi,4),pow(zhi,25));
if(!gt(pow(F(954,1000),4),mul(pow(thi,4),plus(F(1),whi))))throw Error('weighted bump bound');
if(!gt(mul(pow(tlo,4),plus(F(1),pow(tlo,4))),F(1)))throw Error('uniform worst envelope');
const w=mul(pow(rhi,4),pow(zhi,29));if(!gt(F(1),w))throw Error('tower series');const S=div(div(w,sub(F(1),w)),pow(zlo,4));if(!gt(pow(F(985,1000),4),mul(pow(thi,4),plus(F(1),S))))throw Error('tower pressure');if(!gt(sub(F(1),pow(F(14,75),36)),pow(F(985,986),36)))throw Error('higher reps tail');
console.log('PASS incidence tower29h-4; all-height cavity tower family<.985^baseArea fundamental, <.986 all n>=2');
