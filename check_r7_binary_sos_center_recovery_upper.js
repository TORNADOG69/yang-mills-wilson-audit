// Exact rational matching-recovered cavity transfer upper, width3 two zero separators
const gcd=(a,b)=>{if(a<0n)a=-a;while(b){let r=a%b;a=b;b=r}return a||1n};const F=(a,b=1)=>{a=BigInt(a);b=BigInt(b);let d=gcd(a,b);return [a/d,b/d]},plus=(a,b)=>F(a[0]*b[1]+b[0]*a[1],a[1]*b[1]),sub=(a,b)=>F(a[0]*b[1]-b[0]*a[1],a[1]*b[1]),mul=(a,b)=>F(a[0]*b[0],a[1]*b[1]),div=(a,b)=>F(a[0]*b[1],a[1]*b[0]),pow=(a,n)=>F(a[0]**BigInt(n),a[1]**BigInt(n)),gt=(a,b)=>a[0]*b[1]>b[0]*a[1];
const fac=n=>{let z=1n;for(let i=2;i<=n;i++)z*=BigInt(i);return z};
function I(n){let t=F(14n**BigInt(n),25n**BigInt(n)*fac(n)),S=t;for(let k=1;k<=6;k++){t=mul(t,F(196,625*k*(n+k)));S=plus(S,t)}t=mul(t,F(196,625*7*(n+7)));return {lo:S,hi:plus(S,div(t,sub(F(1),F(196,625*8*(n+8)))))}} 
const r=div(I(2).hi,I(1).lo),zExact=mul(F(25,14),I(1).hi),z=F(11653,10000),a=F(4912,10000),t=F(9054,10000),lam=F(158,100),eta=F(981,1000);
if(!gt(z,zExact)||!gt(a,mul(r,pow(zExact,4)))||!gt(t,mul(r,pow(zExact,8))))throw Error('rational envelope');
const beta=F(28,25),c=sub(div(pow(beta,2),F(8)),div(pow(beta,4),F(96)));if(!gt(eta,div(F(1),plus(F(1),div(c,F(7))))))throw Error('eta exp bound');
const width=3,n=8,pop=x=>{let k=0;for(;x;x>>=1)k+=x&1;return k},ok=(u,v)=>{for(let j=0;j<2;j++){let a=(u>>j)&3,b=(v>>j)&3;if((a===1&&b===2)||(a===2&&b===1))return false}return true};
const states=[];for(let u=0;u<n;u++)for(let v=0;v<n;v++)if(ok(u,v))states.push([u,v]);const ix=new Map(states.map(([u,v],i)=>[u*n+v,i]));
const bit=(x,j)=>j<0||j>=width?0:(x>>j)&1,bd=(u,v,j)=>{let a=[bit(u,j-1),bit(v,j-1),bit(u,j),bit(v,j)];return a.some(y=>y!==a[0])};
const x=[740353,165516,167885,178269,165516,34851,178269,182718,793437,180027,178190,184315,37893,182793,792643,180738,178602,178602,167175,890255,176243,176111,170986,174239,160121,793437,184315,180027,37893,178190,182793,883583,200451,200451,41262,182877,890255,176111,174239,176243,170986,160121,1000000,197970,171628,166847,197970,40291,166847,159424];
if(states.length!==50||x.length!==50||x.some(v=>v<=0))throw Error('states');
for(let i=0;i<states.length;i++){let [u,v]=states[i],sum=F(0);for(let w=0;w<n;w++)if(ok(v,w)){
 let P=bit(v,0)+bit(v,width-1)+pop((v^(v>>1))&((1<<(width-1))-1))+pop(v^w),B=0,Q=0,N=0;
 for(let j=-1;j<=width;j++){let q=bit(v,j),diff=[bit(u,j),bit(v,j+1),bit(w,j),bit(v,j-1)].map(y=>y!==q);if(diff.some(Boolean))B++;if(diff.every(Boolean))Q++;if(diff.filter(Boolean).length===2&&diff.some((x,k)=>x&&diff[(k+1)%4]))N++}
 for(let j=0;j<=width;j++)if(bit(v,j-1)===bit(v,j)&&bd(u,v,j)!==bd(v,w,j))N++;
 for(let j=-1;j<=width;j++)if(bit(u,j)===bit(v,j)&&bd(u,v,j)!==bd(u,v,j+1))N++;
 sum=plus(sum,mul(F(x[ix.get(v*n+w)]),mul(mul(pow(a,P),pow(z,B-Q)),pow(eta,N))));
 }if(gt(sum,mul(lam,F(x[i]))))throw Error('Collatz upper row '+i)}
if(!gt(pow(F(9985,10000),640),mul(mul(pow(t,640),pow(lam,128)),F(50))))throw Error('finite trace pressure');
if(!gt(sub(F(1),pow(F(14,75),36)),pow(F(9985,9990),36)))throw Error('all label tail');
console.log('PASS recovered width3 binary SOS, rho<1.58, Lx>=128 all labels<.999^baseArea');