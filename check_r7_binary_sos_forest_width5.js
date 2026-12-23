// Width5 forest gauge recovery exact integer-grid Collatz certificate
const gcd=(a,b)=>{if(a<0n)a=-a;while(b){let r=a%b;a=b;b=r}return a||1n};const F=(a,b=1)=>{a=BigInt(a);b=BigInt(b);let d=gcd(a,b);return [a/d,b/d]},plus=(a,b)=>F(a[0]*b[1]+b[0]*a[1],a[1]*b[1]),sub=(a,b)=>F(a[0]*b[1]-b[0]*a[1],a[1]*b[1]),mul=(a,b)=>F(a[0]*b[0],a[1]*b[1]),div=(a,b)=>F(a[0]*b[1],a[1]*b[0]),pow=(a,n)=>F(a[0]**BigInt(n),a[1]**BigInt(n)),gt=(a,b)=>a[0]*b[1]>b[0]*a[1];
const fac=n=>{let z=1n;for(let i=2;i<=n;i++)z*=BigInt(i);return z};
function I(n){let t=F(14n**BigInt(n),25n**BigInt(n)*fac(n)),S=t;for(let k=1;k<=6;k++){t=mul(t,F(196,625*k*(n+k)));S=plus(S,t)}t=mul(t,F(196,625*7*(n+7)));return {lo:S,hi:plus(S,div(t,sub(F(1),F(196,625*8*(n+8)))))}} 
const r=div(I(2).hi,I(1).lo),rlo=div(I(2).lo,I(1).hi),zExact=mul(F(25,14),I(1).hi),zlo=mul(F(25,14),I(1).lo),z=F(11653,10000),a=F(4912,10000),t=F(9054,10000);
if(!gt(z,zExact)||!gt(a,mul(r,pow(zExact,4)))||!gt(t,mul(r,pow(zExact,8))))throw Error('rational envelope');
const beta=F(28,25),q2=mul(beta,pow(r,2)),q4=mul(beta,pow(r,4)),qlo=mul(beta,pow(rlo,2));
function expUpper(x){let term=F(1),S=term;for(let k=1;k<=5;k++){term=div(mul(term,x),F(k));S=plus(S,term)}term=div(mul(term,x),F(6));return plus(S,div(term,sub(F(1),div(x,F(7)))))}
const E2=F(1084,1000),E4=F(1006,1000),facD=[F(1),F(892,1000),F(859,1000),F(842,1000),F(833,1000)],ef=F(927,1000),cc=F(794,1000);
if(!gt(E2,expUpper(q2))||!gt(E4,expUpper(q4)))throw Error('positive exponent');
const expLo=plus(plus(F(1),qlo),plus(div(pow(qlo,2),F(2)),div(pow(qlo,3),F(6))));
if(!gt(mul(mul(cc,zlo),expLo),F(1)))throw Error('negative exponent');
for(let d=1;d<=4;d++)if(!gt(pow(facD[d],d+1),pow(cc,d)))throw Error('degree exponent');
if(!gt(pow(ef,3),cc))throw Error('separator exponent');


const width=5;
const n=1<<width, pop=x=>{let k=0;for(;x;x>>=1)k+=x&1;return k},ok=(u,v)=>{for(let j=0;j<width-1;j++){let a=(u>>j)&3,b=(v>>j)&3;if((a===1&&b===2)||(a===2&&b===1))return false}return true},adj=Array.from({length:n},(_,u)=>Array.from({length:n},(_,v)=>v).filter(v=>ok(u,v)));
const states=[],ix=new Map();for(let u=0;u<n;u++)for(let v of adj[u])for(let w of adj[v]){ix.set((u*n+v)*n+w,states.length);states.push([u,v,w])}
const bit=(x,j)=>j<0||j>=width?0:(x>>j)&1,bd=(u,v,j)=>{let a=[bit(u,j-1),bit(v,j-1),bit(u,j),bit(v,j)];return a.some(y=>y!==a[0])};
const widthGrid=1000000,cache=new Map();let rows=states.map(([u,v,w])=>{let rr=[];for(let s of adj[w]){
// current column v; degree vertices at left boundary of v; local horizontal diagonal corners involve u/v plus previous column? choose boundary between v,w using u,v,w,s instead.
let P=bit(w,0)+bit(w,width-1)+pop((w^(w>>1))&((1<<(width-1))-1))+pop(w^s),B=0,Q=0,N=0,R4=0,deg=[];
for(let j=-1;j<=width;j++){let q=bit(w,j),diff=[bit(v,j),bit(w,j+1),bit(s,j),bit(w,j-1)].map(y=>y!==q);if(diff.some(Boolean))B++;if(diff.every(Boolean))Q++;if(diff.filter(Boolean).length===2){if(diff.some((x,k)=>x&&diff[(k+1)%4]))N++;else R4++;}}
for(let j=0;j<=width;j++)if(bit(w,j-1)===bit(w,j)&&bd(v,w,j)!==bd(w,s,j))N++;
for(let j=-1;j<=width;j++)if(bit(v,j)===bit(w,j)&&bd(v,w,j)!==bd(v,w,j+1))N++;
let C=[u,v,w,s];let H=(i,j)=>bit(C[i],j),Bv=(i,j)=>bd(C[i-1],C[i],j);let D=Array.from({length:width+3},()=>[0,0]); // vertex column boundary x=2, y=-1..width+1
for(let j=-1;j<=width+1;j++){let d=D[j+1];for(let [dx,dy] of [[-1,0],[1,0],[0,-1],[0,1]]){
 let i=dx===-1?1:2,k=dy===-1?j-1:j, q, other, xx=2+dx,yy=j+dy;
 if(dx){q=H(i,j-1);other=H(i,j)}else{q=H(1,k);other=H(2,k)}
 if(q===other&&Bv(2,j)!==Bv(xx,yy))d[Bv(2,j)?1-q:q]++
 }
 // horizontal diagonal p at adjacent square corners; diff N/E/S/W order previous formula
 for(let [i,k,A,B] of [[1,j-1,1,2],[1,j,2,3],[2,j-1,0,1],[2,j,0,3]]){let q=H(i,k),df=[H(i-1,k),H(i,k+1),H(i+1,k),H(i,k-1)].map(y=>y!==q);if(df.filter(Boolean).length===2&&df.some((x,l)=>x&&df[(l+1)%4])&&df[A]!==df[B])d[1-q]++}
 }
 let ds=[0,0,0,0,0],de=0;for(let j=0;j<D.length;j++){for(let d of D[j]){if(d>4)throw Error('degree');if(j===0||j===D.length-1){if(d>1)throw Error('separator degree');de+=d;}else ds[d]++}}
 const key=[P,B-Q,N,R4,de,...ds.slice(1)].join(',');
 let weight=cache.get(key);if(weight===undefined){let val=mul(mul(pow(a,P),pow(z,B-Q)),mul(pow(E2,N),pow(E4,R4)));val=mul(val,pow(ef,de));for(let d=1;d<=4;d++)val=mul(val,pow(facD[d],ds[d]));const A=val[0]*BigInt(widthGrid);weight=Number((A+val[1]-1n)/val[1]);if(weight<0||weight>2*widthGrid)throw Error('weight range');cache.set(key,weight)}
 rr.push([ix.get((v*n+w)*n+s),weight]);
 }return rr});

if(states.length!==13262)throw Error('state count');
// Find potential vector numerically, but verify every row using bounded exact integers.
let x=states.map(()=>10000000);
for(let it=0;it<100;it++){let y=rows.map(row=>row.reduce((s,[j,w])=>s+w*x[j],0));let norm=Math.max(...y);x=y.map(u=>Math.max(1,Math.round(u/norm*10000000)))}
for(let i=0;i<rows.length;i++){let s=rows[i].reduce((q,[j,w])=>q+w*x[j],0);if(!Number.isSafeInteger(s)||!Number.isSafeInteger(s*100)||s*100>174*widthGrid*x[i])throw Error('Collatz row '+i)}
if(!gt(pow(F(987,1000),7*256),mul(mul(pow(t,7*256),pow(F(174,100),256)),F(13262))))throw Error('finite trace');
if(!gt(sub(F(1),pow(F(14,75),36)),pow(F(987,988),36)))throw Error('label tail');
console.log('PASS all width5 local transfer weights and 13262 exact integer Collatz rows, Lx>=256, all labels<.988^F0');
