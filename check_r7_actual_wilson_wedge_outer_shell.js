// Exact numerical ingredients for nearest-group restoration at beta=28/25
const gcd=(a,b)=>{if(a<0n)a=-a;while(b){let r=a%b;a=b;b=r}return a||1n};const F=(a,b=1)=>{a=BigInt(a);b=BigInt(b);let d=gcd(a,b);return [a/d,b/d]},plus=(a,b)=>F(a[0]*b[1]+b[0]*a[1],a[1]*b[1]),sub=(a,b)=>F(a[0]*b[1]-b[0]*a[1],a[1]*b[1]),mul=(a,b)=>F(a[0]*b[0],a[1]*b[1]),div=(a,b)=>F(a[0]*b[1],a[1]*b[0]),pow=(a,n)=>F(a[0]**BigInt(n),a[1]**BigInt(n)),gt=(a,b)=>a[0]*b[1]>b[0]*a[1];
function I(n,x){let x2=div(pow(x,2),F(4)),q=div(pow(div(x,F(2)),n),F(fac(n))),sum=q;for(let k=1;k<=50;k++){q=div(mul(q,x2),F(k*(n+k)));sum=plus(sum,q)}q=div(mul(q,x2),F(51*(n+51)));return {lo:sum,hi:plus(sum,div(q,sub(F(1),div(x2,F(52*(n+52))))))}}
function fac(n){let t=1n;for(let k=1;k<=n;k++)t*=BigInt(k);return t}
// Exact uniform scalar covariance: t in [0,15].
// second moment E X²= λ+(1−4λ)c², Var X= λ+(r'−λ)c².
const lam0=F(1,4),v0=F(6,100),slope=F(7,100);
for(let j=0;j<150;j++){
 let a=F(j,10),b=F(j+1,10);
 let ru=div(I(2,b).hi,I(1,b).lo),rl=div(I(2,b).lo,I(1,b).hi);
 let lamLo=div(rl,b),lamHi=j===0?lam0:div(div(I(2,a).hi,I(1,a).lo),a);
 let rpLo=sub(sub(F(1),mul(F(3),div(ru,b))),pow(ru,2));
 if(!gt(lamLo,v0)||!gt(plus(rpLo,mul(slope,sub(F(1),mul(F(3),lamHi)))),v0))throw Error('covariance '+j);
}
function R2upper(x){return div(mul(x,pow(plus(F(6),div(x,F(8))),2)),pow(plus(F(24),mul(F(3,2),x)),2))}
for(let j=180;j<1235;j++){
 let d0=F(j,1000),d1=F(j+1,1000),x=mul(F(25,4),sub(mul(F(132,25),d1),F(18,25)));
 if(!gt(mul(F(81,100),d0),R2upper(x)))throw Error('matrix ratio '+j);
}
if(!gt(mul(F(81,100),F(1235,1000)),F(1)))throw Error('tail');
if(!gt(F(532,1000),pow(F(81,100),3)))throw Error('cube');
// Verify all 20 selected triples for all choices delta,rho distinct.
const E=(j,s=1)=>Array.from({length:4},(_,i)=>i===j?s:0),add=(a,b)=>a.map((x,i)=>x+b[i]),neg=a=>a.map(x=>-x),key=a=>a.join(','),link=(a,b)=>[key(a),key(b)].sort().join('|'),plaquette=(x,i,j)=>{let y=add(x,E(i)),z=add(x,E(j)),w=add(y,E(j));return [link(x,y),link(y,w),link(z,w),link(x,z)]};
const dirs=[];for(let j=1;j<4;j++)for(let s of [-1,1])dirs.push(E(j,s));
for(let a=0;a<6;a++)for(let b=a+1;b<6;b++)for(let c=b+1;c<6;c++)for(let de=1;de<4;de++)for(let ro=1;ro<4;ro++)if(de!==ro){
 let leaves=[dirs[a],dirs[b],dirs[c]],selected=new Set();
 for(let v of leaves){let n=0;for(let [j,lay] of [[de,0],[ro,1]])for(let s of [-1,1]){let d=E(j,s);if(key(d)===key(neg(v)))continue;let x=add(v,E(0,lay));selected.add(link(x,add(x,d)));n++}if(n<3)throw Error('three per group')}
 for(let x0=-1;x0<=1;x0++)for(let x1=-3;x1<=3;x1++)for(let x2=-3;x2<=3;x2++)for(let x3=-3;x3<=3;x3++)for(let i=0;i<4;i++)for(let j=i+1;j<4;j++){let p=plaquette([x0,x1,x2,x3],i,j);if(p.filter(k=>selected.has(k)).length>1)throw Error('shared plaquette')}
 let hit=0;for(let v of dirs)for(let d of dirs)if(key(d)!==key(neg(v))){let x=v,y=add(v,d),lx=add(v,E(0)),ly=add(y,E(0)),p=[link(x,y),link(y,ly),link(ly,lx),link(lx,x)];let nh=p.filter(k=>selected.has(k)).length;if(nh>1)throw Error('two per staple');hit+=nh}
 if(hit!==selected.size)throw Error('staple uniqueness');
}
console.log('PASS beta2.5 scalar covariance, .81 shell PSD bound, .532 triple, 120 actual selection geometries');