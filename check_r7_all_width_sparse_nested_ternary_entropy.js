// All-width spatially sparse nested ternary entropy, width4 exact Finner tilt
const gcd=(a,b)=>{if(a<0n)a=-a;while(b){let r=a%b;a=b;b=r}return a||1n};const F=(a,b=1)=>{a=BigInt(a);b=BigInt(b);let d=gcd(a,b);return [a/d,b/d]},plus=(a,b)=>F(a[0]*b[1]+b[0]*a[1],a[1]*b[1]),sub=(a,b)=>F(a[0]*b[1]-b[0]*a[1],a[1]*b[1]),mul=(a,b)=>F(a[0]*b[0],a[1]*b[1]),div=(a,b)=>F(a[0]*b[1],a[1]*b[0]),pow=(a,n)=>F(a[0]**BigInt(n),a[1]**BigInt(n)),gt=(a,b)=>a[0]*b[1]>b[0]*a[1];
const fac=n=>{let z=1n;for(let i=2;i<=n;i++)z*=BigInt(i);return z};
function I(n){let t=F(14n**BigInt(n),25n**BigInt(n)*fac(n)),S=t;for(let k=1;k<=6;k++){t=mul(t,F(196,625*k*(n+k)));S=plus(S,t)}t=mul(t,F(196,625*7*(n+7)));return {lo:S,hi:plus(S,div(t,sub(F(1),F(196,625*8*(n+8)))))}} 


const r=div(I(2).hi,I(1).lo),ze=mul(F(25,14),I(1).hi),z=F(11653,10000),a=F(4912,10000),t=F(9054,10000),ay=F(3876,10000),zx=F(12263,10000),zy=F(13580,10000),eX=F(8619,10000),eY=F(8002,10000),e1=F(7429,10000),eT=F(6977,10000),e21=F(5828,10000),e22=F(4591,10000),e2T=F(6014,10000),tilt=F(5489,10000);
if(!gt(z,ze)||!gt(a,mul(r,pow(ze,4)))||!gt(t,mul(r,pow(ze,8)))||!gt(pow(ay,3),pow(a,4))||!gt(pow(zx,3),pow(z,4))||!gt(zy,pow(z,2)))throw Error('powers');
function expLo(x){let q=F(1),sum=q;for(let k=1;k<=10;k++){q=div(mul(q,x),F(k));sum=plus(sum,q)}return sum}
function expHi(x){let q=F(1),sum=q;for(let k=1;k<=10;k++){q=div(mul(q,x),F(k));sum=plus(sum,q)}q=div(mul(q,x),F(11));return plus(sum,div(q,sub(F(1),div(x,F(12)))))}
for(let [e,v] of [[eX,F(1115*4,10000*3)],[eY,F(223,1000)],[e1,F(223*4,1000*3)],[eT,F(270*4,1000*3)],[e21,F(405*4,1000*3)],[e22,F(584*4,1000*3)],[e2T,F(3815*4,10000*3)],[tilt,F(6,10)]])if(!gt(mul(e,expLo(v)),F(1)))throw Error('exp envelope');
const loss=F(102123,100000);if(!gt(loss,expHi(plus(F(21,1000),F(2,100000*64)))))throw Error('tilt and cycles removal');
const m=4,n=3**m,digs=Array.from({length:n},(_,x)=>Array.from({length:m},(_,i)=>Math.floor(x/3**i)%3)),b=(u,j)=>digs[u][j],ok=(u,v)=>{for(let j=0;j<m-1;j++)for(let k=0;k<2;k++){let a=b(u,j)>k,c=b(v,j)>k,d=b(u,j+1)>k,e=b(v,j+1)>k;if(a===e&&c===d&&a!==c)return false}return true},adj=Array.from({length:n},(_,u)=>Array.from({length:n},(_,v)=>v).filter(v=>ok(u,v))),ext=(u,v,j)=>{let x=[b(u,j-1),b(v,j-1),b(u,j),b(v,j)];return [Math.min(...x),Math.max(...x),x]};
let states=[],ix=new Int32Array(n*n);for(let u=0;u<n;u++)for(let v of adj[u]){ix[u*n+v]=states.length;states.push([u,v])}let size=0;for(let [u,v] of states)size+=adj[v].length;let off=new Int32Array(states.length+1),tar=new Int32Array(size),W=new Uint32Array(size),at=0,grid=1000000,cache=new Map();
for(let [i,[u,v]] of states.entries()){off[i]=at;for(let w of adj[v]){let Px=0,Py=0,B=0,Q=0,Jx=0,Jy=0,EuX=0,EuY=0,G1=0,GT=0,G21=0,G22=0,G2T=0,N2=0;for(let j=0;j<m;j++){Px+=Math.abs(b(v,j)-b(w,j));if(b(v,j)===2)N2++;}for(let j=0;j<m-1;j++)Py+=Math.abs(b(v,j)-b(v,j+1));
const edge=(a,c,L,H)=>Math.max(0,Math.min(a,c)-L-1)+Math.max(0,H-Math.max(a,c)-1);
for(let j=1;j<m-1;j++){let q=b(v,j),a=[b(u,j),b(w,j),b(v,j-1),b(v,j+1)],lo=Math.min(q,...a),hi=Math.max(q,...a);B+=hi-lo;Q+=Math.max(0,Math.min(...a)-q)+Math.max(0,q-Math.max(...a));let [l,h]=ext(u,v,j),[lt,ht]=ext(u,v,j+1);Jy+=edge(b(u,j),q,Math.min(l,lt),Math.max(h,ht));if(l===h&&lt===ht)EuY++}
for(let j=1;j<m;j++){let q=b(v,j),[l,h,ss]=ext(u,v,j),[lr,hr]=ext(v,w,j);Jx+=edge(b(v,j-1),q,Math.min(l,lr),Math.max(h,hr));if(l===h&&lr===hr)EuX++;let d=h-l;if(d===1){let n=ss.filter(x=>x===h).length;if(n===1||n===3)GT++;else G1++}if(d===2){let n0=ss.filter(x=>x===0).length,n1=ss.filter(x=>x===1).length;if(n1===2)G22++;else if(n1===1)G21++;else if(n0===2)G1++;else G2T++}}
let key=[Px,Py,B+Jy-Q,Jx,EuX,EuY,G1,GT,G21,G22,G2T,N2].join(','),weight=cache.get(key);if(weight===undefined){let val=F(1);for(let [f,e] of [[a,Px],[ay,Py],[zy,B+Jy-Q],[zx,Jx],[eX,EuX],[eY,EuY],[e1,G1],[eT,GT],[e21,G21],[e22,G22],[e2T,G2T],[tilt,N2]])val=mul(val,pow(f,e));let A=val[0]*BigInt(grid);weight=Number((A+val[1]-1n)/val[1]);if(weight<0||weight>10*grid)throw Error('weight');cache.set(key,weight)}
tar[at]=ix[v*n+w];W[at++]=weight;
}}off[states.length]=at;
if(states.length!==3885||size!==196917)throw Error('states');
let x=new Float64Array(states.length).fill(10000000),y=new Float64Array(states.length);for(let it=0;it<120;it++){let max=0;for(let i=0;i<x.length;i++){let s=0;for(let j=off[i];j<off[i+1];j++)s+=W[j]*x[tar[j]];y[i]=s;max=Math.max(max,s)}for(let i=0;i<x.length;i++)y[i]=Math.max(1,Math.round(y[i]/max*10000000));let tmp=x;x=y;y=tmp}
for(let i=0;i<x.length;i++){let s=0;for(let j=off[i];j<off[i+1];j++)s+=W[j]*x[tar[j]];if(!Number.isSafeInteger(s)||!Number.isSafeInteger(s*100)||!Number.isSafeInteger(135*grid*x[i])||s*100>135*grid*x[i])throw Error('Collatz '+i)}
if(!gt(pow(F(998,1000),4*2048),mul(mul(pow(mul(t,loss),4*2048),pow(F(135,100),2048)),F(3885))))throw Error('finite pressure');
if(!gt(sub(F(1),pow(F(14,75),36)),pow(F(998,999),36)))throw Error('label tail');
console.log('PASS all-width ternary profiles with <=3.5% height2, actual normalized <.999^F0 Lx>=2048 Ly>=64');