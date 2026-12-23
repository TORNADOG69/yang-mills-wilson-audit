// Exact all-width smooth binary torus height pressure via length-six Finner strips
const gcd=(a,b)=>{if(a<0n)a=-a;while(b){let r=a%b;a=b;b=r}return a||1n};const F=(a,b=1)=>{a=BigInt(a);b=BigInt(b);let d=gcd(a,b);return [a/d,b/d]},plus=(a,b)=>F(a[0]*b[1]+b[0]*a[1],a[1]*b[1]),sub=(a,b)=>F(a[0]*b[1]-b[0]*a[1],a[1]*b[1]),mul=(a,b)=>F(a[0]*b[0],a[1]*b[1]),div=(a,b)=>F(a[0]*b[1],a[1]*b[0]),pow=(a,n)=>F(a[0]**BigInt(n),a[1]**BigInt(n)),gt=(a,b)=>a[0]*b[1]>b[0]*a[1];
const fac=n=>{let z=1n;for(let i=2;i<=n;i++)z*=BigInt(i);return z};
function I(n){let t=F(14n**BigInt(n),25n**BigInt(n)*fac(n)),S=t;for(let k=1;k<=6;k++){t=mul(t,F(196,625*k*(n+k)));S=plus(S,t)}t=mul(t,F(196,625*7*(n+7)));return {lo:S,hi:plus(S,div(t,sub(F(1),F(196,625*8*(n+8)))))}} 

const r=div(I(2).hi,I(1).lo),zExact=mul(F(25,14),I(1).hi),z=F(11653,10000),a0=F(4912,10000),t0=F(9054,10000);
if(!gt(z,zExact)||!gt(a0,mul(r,pow(zExact,4)))||!gt(t0,mul(r,pow(zExact,8))))throw Error('base envelope');
function expLo(x){let term=F(1),sum=term;for(let k=1;k<=6;k++){term=div(mul(term,x),F(k));sum=plus(sum,term)}return sum}
const t=F(8255,10000),a=F(4691,10000),aY=F(3883,10000),zz=F(12905,10000),bx=F(9439,10000),by=F(9259,10000),cc=F(9561,10000);
if(!gt(mul(t,expLo(F(925,10000))),t0)||!gt(mul(a,expLo(F(4625,100000))),a0))throw Error('nearest recovery envelope');
if(!gt(pow(aY,4),pow(a,5))||!gt(pow(zz,3),pow(z,5)))throw Error('strip powers');
if(!gt(mul(bx,expLo(F(4625*5,100000*4))),F(1))||!gt(mul(by,expLo(F(4625*5,100000*3))),F(1))||!gt(mul(cc,expLo(F(36*5,1000*4))),F(1)))throw Error('strip recovery envelope');
function expUpper(x){let term=F(1),sum=term;for(let k=1;k<=8;k++){term=div(mul(term,x),F(k));sum=plus(sum,term)}term=div(mul(term,x),F(9));return plus(sum,div(term,sub(F(1),div(x,F(10)))))}
const wDom=mul(pow(r,6),pow(zExact,43)),g=plus(F(1),mul(expUpper(F(185,1000)),div(wDom,sub(F(1),wDom)))),gx=F(179,100),gy=F(240,100);
if(!gt(pow(gx,3),pow(g,5))||!gt(pow(gy,2),pow(g,5)))throw Error('domino star powers');
const m=5;
const n=1<<m,pop=x=>{let k=0;for(;x;x>>=1)k+=x&1;return k},ok=(u,v)=>{for(let j=0;j<m-1;j++){let a=(u>>j)&3,b=(v>>j)&3;if((a===1&&b===2)||(a===2&&b===1))return false}return true},adj=Array.from({length:n},(_,u)=>Array.from({length:n},(_,v)=>v).filter(v=>ok(u,v))),bit=(x,j)=>(x>>j)&1,bd=(u,v,j)=>{let q=[bit(u,j-1),bit(v,j-1),bit(u,j),bit(v,j)];return q.some(x=>x!==q[0])};
const states=[],ix=new Int32Array(n*n*n);ix.fill(-1);for(let u=0;u<n;u++)for(let v of adj[u])for(let w of adj[v]){ix[(u*n+v)*n+w]=states.length;states.push([u,v,w])}
const grid=1000000,cache=new Map();
let U=new Uint8Array(states.length*7);for(let [i,[u,v,w]] of states.entries()){let Px=pop(v^w),Py=pop((v^(v>>1))&((1<<(m-1))-1)),B=0,Ix=0,Iy=0,T=0,Dy=0;for(let j=1;j<m-1;j++){let q=bit(v,j),k=Number(bit(u,j)!==q)+Number(bit(w,j)!==q)+Number(bit(v,j-1)!==q)+Number(bit(v,j+1)!==q);if(k>0&&k<4)B++;if(bit(u,j)===bit(v,j)&&bd(u,v,j)&&bd(u,v,j+1))Iy++}
for(let j=1;j<m;j++){if(bit(v,j-1)===bit(v,j)&&bd(u,v,j)&&bd(v,w,j))Ix++;let cnt=bit(u,j-1)+bit(v,j-1)+bit(u,j)+bit(v,j);if(cnt===1||cnt===3)T++}
for(let j=1;j<m-2;j++)if(bit(v,j)&&bit(v,j+1)&&!bit(v,j-1)&&!bit(v,j+2)&&!bit(u,j)&&!bit(u,j+1)&&!bit(w,j)&&!bit(w,j+1))Dy++;
U.set([Px,Py,B,Ix,Iy,T,Dy],i*7)}
let size=0;for(let [u,v,w] of states)size+=adj[w].length;let off=new Int32Array(states.length+1),tar=new Int32Array(size),weights=new Uint32Array(size),at=0;
for(let [i,[u,v,w]] of states.entries()){off[i]=at;for(let s of adj[w]){let k=ix[(v*n+w)*n+s],Dx=0;for(let j=1;j<m-1;j++)if(bit(v,j)&&bit(w,j)&&!bit(u,j)&&!bit(s,j)&&!bit(v,j-1)&&!bit(v,j+1)&&!bit(w,j-1)&&!bit(w,j+1))Dx++;let [Px,Py,B,Ix,Iy,T,Dy]=U.subarray(7*k,7*k+7),key=[Px,Py,B,Ix,Iy,T,Dy,Dx].join(','),weight=cache.get(key);if(weight===undefined){let val=F(1);for(let [f,e] of [[a,Px],[aY,Py],[zz,B],[bx,Ix],[by,Iy],[cc,T],[gy,Dy],[gx,Dx]])val=mul(val,pow(f,e));let A=val[0]*BigInt(grid);weight=Number((A+val[1]-1n)/val[1]);if(weight<0||weight>10*grid)throw Error('weight range');cache.set(key,weight)}tar[at]=k;weights[at++]=weight;}}off[states.length]=at;

if(states.length!==13262||size!==275690)throw Error('state count');
let x=new Float64Array(states.length).fill(10000000),y=new Float64Array(states.length);
for(let it=0;it<100;it++){let max=0;for(let i=0;i<x.length;i++){let s=0;for(let j=off[i];j<off[i+1];j++)s+=weights[j]*x[tar[j]];y[i]=s;max=Math.max(max,s)}for(let i=0;i<x.length;i++)y[i]=Math.max(1,Math.round(y[i]/max*10000000));let tmp=x;x=y;y=tmp}
for(let i=0;i<x.length;i++){let s=0;for(let j=off[i];j<off[i+1];j++)s+=weights[j]*x[tar[j]];if(!Number.isSafeInteger(s)||!Number.isSafeInteger(s*100)||!Number.isSafeInteger(257*grid*x[i])||s*100>257*grid*x[i])throw Error('Collatz '+i)}
if(!gt(pow(F(998,1000),5*4096),mul(mul(pow(t,5*4096),pow(F(257,100),4096)),F(13262))))throw Error('finite trace');
if(!gt(sub(F(1),pow(F(14,75),36)),pow(F(998,999),36)))throw Error('label tail');
console.log('PASS all-width isolated domino high plateau component sum <.999^F0 at Lx>=4096');