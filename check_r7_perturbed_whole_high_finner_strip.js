// Exact all-width smooth binary torus height pressure via length-six Finner strips
const gcd=(a,b)=>{if(a<0n)a=-a;while(b){let r=a%b;a=b;b=r}return a||1n};const F=(a,b=1)=>{a=BigInt(a);b=BigInt(b);let d=gcd(a,b);return [a/d,b/d]},plus=(a,b)=>F(a[0]*b[1]+b[0]*a[1],a[1]*b[1]),sub=(a,b)=>F(a[0]*b[1]-b[0]*a[1],a[1]*b[1]),mul=(a,b)=>F(a[0]*b[0],a[1]*b[1]),div=(a,b)=>F(a[0]*b[1],a[1]*b[0]),pow=(a,n)=>F(a[0]**BigInt(n),a[1]**BigInt(n)),gt=(a,b)=>a[0]*b[1]>b[0]*a[1];
const fac=n=>{let z=1n;for(let i=2;i<=n;i++)z*=BigInt(i);return z};
function I(n){let t=F(14n**BigInt(n),25n**BigInt(n)*fac(n)),S=t;for(let k=1;k<=6;k++){t=mul(t,F(196,625*k*(n+k)));S=plus(S,t)}t=mul(t,F(196,625*7*(n+7)));return {lo:S,hi:plus(S,div(t,sub(F(1),F(196,625*8*(n+8)))))}} 

const r=div(I(2).hi,I(1).lo),zExact=mul(F(25,14),I(1).hi),z=F(11653,10000),a0=F(4917,10000),t0=F(9063,10000);
if(!gt(z,zExact)||!gt(a0,mul(F(1000,999),mul(r,pow(zExact,4))))||!gt(t0,mul(F(1000,999),mul(r,pow(zExact,8)))))throw Error('base envelope');
function expLo(x){let term=F(1),sum=term;for(let k=1;k<=6;k++){term=div(mul(term,x),F(k));sum=plus(sum,term)}return sum}
const t=F(8263,10000),a=F(4644,10000),aY=F(3984,10000),zz=F(1258,1000),bx=F(9461,10000),by=F(9331,10000),cc=F(9295,10000);
if(!gt(mul(t,expLo(F(925,10000))),t0)||!gt(mul(a,expLo(F(5725,100000))),a0))throw Error('nearest recovery envelope');
if(!gt(pow(aY,5),pow(a,6))||!gt(pow(zz,2),pow(z,3)))throw Error('strip powers');
if(!gt(mul(bx,expLo(F(555,10000))),F(1))||!gt(mul(by,expLo(F(69375,1000000))),F(1))||!gt(mul(cc,expLo(F(732,10000))),F(1)))throw Error('strip recovery envelope');
const f4=F(1530,1000),f3=F(1135,1000),f2=F(1058,1000),F4=F(1893,1000),F3=F(1210,1000),F2=F(1089,1000);if(!gt(pow(F4,2),pow(f4,3))||!gt(pow(F3,2),pow(f3,3))||!gt(pow(F2,2),pow(f2,3)))throw Error('shape factor exponent');
const m=6,n=1<<m,pop=x=>{let k=0;for(;x;x>>=1)k+=x&1;return k},ok=(u,v)=>{for(let j=0;j<m-1;j++){let a=(u>>j)&3,b=(v>>j)&3;if((a===1&&b===2)||(a===2&&b===1))return false}return true},adj=Array.from({length:n},(_,u)=>Array.from({length:n},(_,v)=>v).filter(v=>ok(u,v))),bit=(x,j)=>(x>>j)&1,bd=(u,v,j)=>{let q=[bit(u,j-1),bit(v,j-1),bit(u,j),bit(v,j)];return q.some(x=>x!==q[0])};
const states=[],ix=new Int32Array(n*n);for(let u=0;u<n;u++)for(let v of adj[u]){ix[u*n+v]=states.length;states.push([u,v])}
let size=0;for(let [u,v] of states)size+=adj[v].length;let off=new Int32Array(states.length+1),tar=new Int32Array(size),weights=new Uint32Array(size),at=0,cache=new Map(),grid=1000000;
for(let [i,[u,v]] of states.entries()){off[i]=at;for(let w of adj[v]){let Px=pop(v^w),Py=pop((v^(v>>1))&((1<<(m-1))-1)),B=0,Ix=0,Iy=0,T=0,Q4=0,Q3=0,Q2=0;
for(let j=1;j<m-1;j++){let q=bit(v,j),k=Number(bit(u,j)!==q)+Number(bit(w,j)!==q)+Number(bit(v,j-1)!==q)+Number(bit(v,j+1)!==q);if(k>0&&k<4)B++;if(q===1&&k===4)Q4++;if(q===1&&k===3)Q3++;if(q===1&&k===2){let d=[bit(u,j)!==q,bit(v,j+1)!==q,bit(w,j)!==q,bit(v,j-1)!==q];if(d.some((x,i)=>x&&d[(i+1)%4]))Q2++;}if(bit(u,j)===bit(v,j)&&bd(u,v,j)&&bd(u,v,j+1))Iy++}
for(let j=1;j<m;j++){if(bit(v,j-1)===bit(v,j)&&bd(u,v,j)&&bd(v,w,j))Ix++;let cnt=bit(u,j-1)+bit(v,j-1)+bit(u,j)+bit(v,j);if(cnt===1||cnt===3)T++}
let key=[Px,Py,B,Ix,Iy,T,Q4,Q3,Q2].join(','),weight=cache.get(key);if(weight===undefined){let val=mul(mul(pow(a,Px),pow(aY,Py)),mul(pow(zz,B),mul(pow(bx,Ix),mul(pow(by,Iy),pow(cc,T)))));val=mul(val,mul(pow(F4,Q4),mul(pow(F3,Q3),pow(F2,Q2))));let A=val[0]*BigInt(grid);weight=Number((A+val[1]-1n)/val[1]);if(weight<0||weight>10*grid)throw Error('weight range');cache.set(key,weight)}
tar[at]=ix[v*n+w];weights[at++]=weight;
}}off[states.length]=at;
if(states.length!==2258||size!==85126)throw Error('state count');
let x=new Float64Array(states.length).fill(10000000),y=new Float64Array(states.length);
for(let it=0;it<100;it++){let max=0;for(let i=0;i<x.length;i++){let s=0;for(let j=off[i];j<off[i+1];j++)s+=weights[j]*x[tar[j]];y[i]=s;max=Math.max(max,s)}for(let i=0;i<x.length;i++)y[i]=Math.max(1,Math.round(y[i]/max*10000000));let tmp=x;x=y;y=tmp}
for(let i=0;i<x.length;i++){let s=0;for(let j=off[i];j<off[i+1];j++)s+=weights[j]*x[tar[j]];if(!Number.isSafeInteger(s)||!Number.isSafeInteger(s*100)||!Number.isSafeInteger(297*grid*x[i])||s*100>297*grid*x[i])throw Error('Collatz '+i)}
if(!gt(pow(F(997,1000),6*256),mul(mul(pow(t,6*256),pow(F(297,100),256)),F(2258))))throw Error('finite trace');
if(!gt(sub(F(1),pow(F(14,75),4096)),mul(F(8,5),pow(F(997,998),4096))))throw Error('sea plus label tail');
console.log('PASS all-width whole-high-component uniform raises <.998^F0, anchored low base');
