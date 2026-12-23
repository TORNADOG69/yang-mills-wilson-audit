// Exact ternary nested SOS active-band width4 certificate
const gcd=(a,b)=>{if(a<0n)a=-a;while(b){let r=a%b;a=b;b=r}return a||1n};const F=(a,b=1)=>{a=BigInt(a);b=BigInt(b);let d=gcd(a,b);return [a/d,b/d]},plus=(a,b)=>F(a[0]*b[1]+b[0]*a[1],a[1]*b[1]),sub=(a,b)=>F(a[0]*b[1]-b[0]*a[1],a[1]*b[1]),mul=(a,b)=>F(a[0]*b[0],a[1]*b[1]),div=(a,b)=>F(a[0]*b[1],a[1]*b[0]),pow=(a,n)=>F(a[0]**BigInt(n),a[1]**BigInt(n)),gt=(a,b)=>a[0]*b[1]>b[0]*a[1];
const fac=n=>{let z=1n;for(let i=2;i<=n;i++)z*=BigInt(i);return z};
function I(n){let t=F(14n**BigInt(n),25n**BigInt(n)*fac(n)),S=t;for(let k=1;k<=6;k++){t=mul(t,F(196,625*k*(n+k)));S=plus(S,t)}t=mul(t,F(196,625*7*(n+7)));return {lo:S,hi:plus(S,div(t,sub(F(1),F(196,625*8*(n+8)))))}} 

const r=div(I(2).hi,I(1).lo),zExact=mul(F(25,14),I(1).hi),z=F(11653,10000),a=F(4912,10000),t=F(9054,10000),eU=F(9549,10000),eV1=F(8010,10000),eT1=F(9580,10000),eV2=F(8312,10000);
if(!gt(z,zExact)||!gt(a,mul(r,pow(zExact,4)))||!gt(t,mul(r,pow(zExact,8))))throw Error('base');
function expLo(x){let q=F(1),sum=q;for(let k=1;k<=8;k++){q=div(mul(q,x),F(k));sum=plus(sum,q)}return sum}
for(let [e,c] of [[eU,F(4625,100000)],[eV1,F(222,1000)],[eT1,F(43,1000)],[eV2,F(185,1000)]])if(!gt(mul(e,expLo(c)),F(1)))throw Error('recovery bound');
const m=4;
const n=3**m,digs=Array.from({length:n},(_,x)=>Array.from({length:m},(_,i)=>Math.floor(x/3**i)%3)),b=(u,j)=>j<0||j>=m?0:digs[u][j],ok=(u,v)=>{for(let j=0;j<m-1;j++)for(let k=0;k<2;k++){let a=b(u,j)>k,c=b(v,j)>k,d=b(u,j+1)>k,e=b(v,j+1)>k;if(a===e&&c===d&&a!==c)return false}return true},adj=Array.from({length:n},(_,u)=>Array.from({length:n},(_,v)=>v).filter(v=>ok(u,v))),ext=(u,v,j)=>{let x=[b(u,j-1),b(v,j-1),b(u,j),b(v,j)];return [Math.min(...x),Math.max(...x),x];}
let states=[],ix=new Int32Array(n*n);for(let u=0;u<n;u++)for(let v of adj[u]){ix[u*n+v]=states.length;states.push([u,v])}let size=0;for(let [u,v] of states)size+=adj[v].length;let off=new Int32Array(states.length+1),tar=new Int32Array(size),W=new Uint32Array(size),at=0,grid=1000000,cache=new Map();
for(let [i,[u,v]] of states.entries()){off[i]=at;for(let w of adj[v]){let P=0,B=0,Q=0,J=0,Eu=1,V1=0,V2=0,T1=0;
for(let j=0;j<m;j++)P+=Math.abs(b(v,j)-b(w,j))+Math.abs(b(v,j)-b(v,j+1));P+=b(v,0);
const edge=(a,c,L,H)=>Math.max(0,Math.min(a,c)-L-1)+Math.max(0,H-Math.max(a,c)-1);
for(let j=-1;j<=m;j++){let q=b(v,j),a=[b(u,j),b(w,j),b(v,j-1),b(v,j+1)],lo=Math.min(q,...a),hi=Math.max(q,...a);B+=hi-lo;Q+=Math.max(0,Math.min(...a)-q)+Math.max(0,q-Math.max(...a));let [l,h]=ext(u,v,j),[lt,ht]=ext(u,v,j+1);J+=edge(b(u,j),q,Math.min(l,lt),Math.max(h,ht));if(l===h&&lt===ht)Eu++}
for(let j=0;j<=m;j++){let [l,h,ss]=ext(u,v,j),[lr,hr]=ext(v,w,j),gap=h-l;if(gap===1){V1++;let high=ss.filter(x=>x===h).length;if(high===1||high===3)T1++}if(gap===2)V2++;J+=edge(b(v,j-1),b(v,j),Math.min(l,lr),Math.max(h,hr));if(l===h&&lr===hr)Eu++}
let key=[P,B+J-Q,Eu,V1,T1,V2].join(','),weight=cache.get(key);if(weight===undefined){let val=F(1);for(let [f,e] of [[a,P],[z,B+J-Q],[eU,Eu],[eV1,V1],[eT1,T1],[eV2,V2]])val=mul(val,pow(f,e));let A=val[0]*BigInt(grid);weight=Number((A+val[1]-1n)/val[1]);if(weight<0||weight>10*grid)throw Error('weight range');cache.set(key,weight)}tar[at]=ix[v*n+w];W[at++]=weight;
}}off[states.length]=at;

if(states.length!==3885||size!==196917)throw Error('count');let x=new Float64Array(states.length).fill(10000000),y=new Float64Array(states.length);
for(let it=0;it<100;it++){let max=0;for(let i=0;i<x.length;i++){let s=0;for(let j=off[i];j<off[i+1];j++)s+=W[j]*x[tar[j]];y[i]=s;max=Math.max(max,s)}for(let i=0;i<x.length;i++)y[i]=Math.max(1,Math.round(y[i]/max*10000000));let tmp=x;x=y;y=tmp}
for(let i=0;i<x.length;i++){let s=0;for(let j=off[i];j<off[i+1];j++)s+=W[j]*x[tar[j]];if(!Number.isSafeInteger(s)||!Number.isSafeInteger(s*100)||!Number.isSafeInteger(127*grid*x[i])||s*100>127*grid*x[i])throw Error('Collatz '+i)}
if(!gt(pow(F(96,100),6*128),mul(mul(pow(t,6*128),pow(F(127,100),128)),F(3885))))throw Error('trace');
if(!gt(sub(F(1),pow(F(14,75),36)),pow(F(960,961),36)))throw Error('label tail');
console.log('PASS fully nested ternary active-band width4 actual sum <.961^F0 Lx>=128');