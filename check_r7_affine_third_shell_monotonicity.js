// Exact numerical ingredients for nearest-group restoration at beta=28/25
const gcd=(a,b)=>{if(a<0n)a=-a;while(b){let r=a%b;a=b;b=r}return a||1n};const F=(a,b=1)=>{a=BigInt(a);b=BigInt(b);let d=gcd(a,b);return [a/d,b/d]},plus=(a,b)=>F(a[0]*b[1]+b[0]*a[1],a[1]*b[1]),sub=(a,b)=>F(a[0]*b[1]-b[0]*a[1],a[1]*b[1]),mul=(a,b)=>F(a[0]*b[0],a[1]*b[1]),div=(a,b)=>F(a[0]*b[1],a[1]*b[0]),pow=(a,n)=>F(a[0]**BigInt(n),a[1]**BigInt(n)),gt=(a,b)=>a[0]*b[1]>b[0]*a[1];
function I(n,x){let x2=div(pow(x,2),F(4)),q=div(pow(div(x,F(2)),n),F(fac(n))),sum=q;for(let k=1;k<=50;k++){q=div(mul(q,x2),F(k*(n+k)));sum=plus(sum,q)}q=div(mul(q,x2),F(51*(n+51)));return {lo:sum,hi:plus(sum,div(q,sub(F(1),div(x2,F(52*(n+52))))))}}
function fac(n){let t=1n;for(let k=1;k<=n;k++)t*=BigInt(k);return t}
for(let j=0;j<150;j++){let x=F(j,10),y=F(j+1,10),ru=div(I(2,y).hi,I(1,y).lo),rp=sub(sub(F(1),div(mul(F(3),ru),y)),pow(ru,2)),lu=j===0?F(1,4):div(div(I(2,x).hi,I(1,x).lo),x);if(!gt(rp,mul(F(28,100),mul(F(25,4),pow(lu,2)))))throw Error('scaled covariance '+j)}
if(!gt(F(987,1000),div(F(1),plus(F(1),F(14,1000)))))throw Error('affine norm');
if(!gt(F(1),mul(F(125),pow(F(28,100),6)))||!gt(F(1),mul(F(125),pow(F(375,1000),6)))||!gt(mul(F(125),pow(F(625,1000),6)),F(1)))throw Error('branch thresholds');
const ratioBound=(v,T)=>{let x=div(mul(F(4),v),T),d=F(1);for(let [k,c] of [[1,4],[2,12],[3,24],[4,24]])d=plus(d,mul(F(c),pow(x,k)));return div(F(1),d)};
const t=F(15),ru=div(I(2,t).hi,I(1,t).lo),rp=sub(sub(F(1),mul(F(3),div(ru,t))),pow(ru,2));
if(!gt(rp,F(635,100000))||!gt(F(902,1000),ru))throw Error('radial and mean');
// Modified second shell and third shell numerical constants.
const q1=ratioBound(F(28,100),F(125)),T=mul(F(5),pow(F(4804,1000),2)),q2=ratioBound(F(127,10000),T);
if(!gt(F(963,1000),mul(q1,q2)))throw Error('modified q12');
const mono=sub(F(1),div(mul(F(4),pow(F(5,2),2)),F(32)));
if(mono[0]!==7n||mono[1]!==32n)throw Error('monotonic');
let e3=F(1),term=F(1);for(let j=1;j<=18;j++){term=div(mul(term,F(3)),F(j));e3=plus(e3,term)}term=div(mul(term,F(3)),F(19));e3=plus(e3,div(term,sub(F(1),F(3,20))));
if(!gt(F(21),e3))throw Error('exp3');
const z15=div(mul(F(2),I(1,F(15)).hi),F(15));if(!gt(F(43751),z15))throw Error('z4(15)');
const vv=div(mul(mul(mul(mul(pow(mono,2),F(1,21)),F(7,11)),F(97,100)),mul(F(2,3),pow(F(1,5),3))),F(43751));
const nu=F(16,100000000000);
if(!gt(vv,nu)||!gt(F(24,25),pow(F(97,100),2)))throw Error('variance');
const q3=ratioBound(nu,T);if(!gt(sub(F(1),F(2,100000000000)),q3))throw Error('q3');
const E=(j,s=1)=>Array.from({length:4},(_,i)=>i===j?s:0),add=(a,b)=>a.map((x,i)=>x+b[i]),neg=a=>a.map(x=>-x),key=a=>a.join(','),link=(a,b)=>[key(a),key(b)].sort().join('|'),plaquette=(x,i,j)=>{let y=add(x,E(i)),z=add(x,E(j)),w=add(y,E(j));return [link(x,y),link(y,w),link(z,w),link(x,z)]};
const dirs=[];for(let j=1;j<4;j++)for(let s of [-1,1])dirs.push(E(j,s));
for(let omit=0;omit<6;omit++)for(let de=1;de<4;de++)for(let ro=1;ro<4;ro++)if(de!==ro){
 const gs=new Map,types=new Map;
 function put(k,g,type){if(gs.has(k))throw Error('duplicate');gs.set(k,g);types.set(k,type)}
 for(let a=0;a<6;a++){
  let v=dirs[a];put(link(v,add(v,E(0))),a,'S');
  if(a===omit)continue;
  let n=0;
  for(let [j,lay] of [[de,0],[ro,1]])for(let s of [-1,1]){let d=E(j,s);if(key(d)===key(v)||key(d)===key(neg(v)))continue;let x=add(v,E(0,lay));put(link(x,add(x,d)),a,'old');n++}
  if(n!==2&&n!==4)throw Error('k');
  let w=add(v,v);put(link(w,add(w,E(0))),a,'new')
 }
 let counts=new Map;
 for(let x0=-1;x0<=1;x0++)for(let x1=-3;x1<=3;x1++)for(let x2=-3;x2<=3;x2++)for(let x3=-3;x3<=3;x3++)for(let i=0;i<4;i++)for(let j=i+1;j<4;j++){
  let p=plaquette([x0,x1,x2,x3],i,j).filter(k=>gs.has(k));
  if(new Set(p.map(k=>gs.get(k))).size>1)throw Error('cross group');
  let m=p.filter(k=>types.get(k)==='new');if(m.length){let k=m[0],other=p.filter(q=>q!==k);if(other.length>1||other.some(q=>types.get(q)!=='S'))throw Error('new non-S interaction');if(other.length)counts.set(k,(counts.get(k)||0)+1)}
 }
 if(counts.size!==5||[...counts.values()].some(n=>n!==1))throw Error('new-S uniqueness');
}
console.log('PASS modified q12<.963, monotonic 7/32, variance >1.6e-10, q3<1-2e-11, all 36 three-shell geometries');
// Fourth shared-link skew-transport witness geometry and Haar coefficient.
const delta=E(1),rho=E(2),eta=E(3),z=add(delta,eta),ML=link(z,add(z,E(0))),L=link(eta,z),RB=link(add(eta,E(0)),add(z,E(0)));
const changed=new Set([RB]);for(let v of [neg(delta),rho,neg(rho)])for(let d of [eta,neg(eta)])changed.add(link(v,add(v,d)));
let lcount=0,own=0;
for(let x0=-1;x0<=1;x0++)for(let x1=-2;x1<=2;x1++)for(let x2=-2;x2<=2;x2++)for(let x3=-2;x3<=2;x3++)for(let i=0;i<4;i++)for(let j=i+1;j<4;j++){
 let p=plaquette([x0,x1,x2,x3],i,j);
 if(!p.includes(L))continue;lcount++;if(p.includes(ML)){own++;if(!p.includes(RB))throw Error('right transport')}else if(p.some(k=>changed.has(k)))throw Error('modified other staple');
}
if(lcount!==6||own!==1)throw Error('L incidence');
// Right multiplication J=q1 on quaternion coordinates (1,J,q2,q3) maps
// (m0,m1,m2,m3) -> (-m1,m0,m3,-m2); the determinant on first two coordinate rows
// paired with q2,q3 is m0²+m1². Haar projection moment each 1/4.
if(!gt(mul(F(5,4),plus(F(1,4),F(1,4))),F(0))||mul(F(5,4),F(1,2))[0]!==5n||mul(F(5,4),F(1,2))[1]!==8n)throw Error('skew coeff');
console.log('PASS fourth skew determinant witness raw L incidence and Haar coefficient 5/8');