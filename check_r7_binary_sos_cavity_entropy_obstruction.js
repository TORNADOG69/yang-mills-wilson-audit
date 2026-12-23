// Rational Collatz lower bound for cavity majorant on smooth width3 binary bands.
const gcd=(a,b)=>{if(a<0n)a=-a;while(b){let r=a%b;a=b;b=r}return a||1n};const F=(a,b=1)=>{a=BigInt(a);b=BigInt(b);let d=gcd(a,b);return [a/d,b/d]},plus=(a,b)=>F(a[0]*b[1]+b[0]*a[1],a[1]*b[1]),sub=(a,b)=>F(a[0]*b[1]-b[0]*a[1],a[1]*b[1]),mul=(a,b)=>F(a[0]*b[0],a[1]*b[1]),div=(a,b)=>F(a[0]*b[1],a[1]*b[0]),pow=(a,n)=>F(a[0]**BigInt(n),a[1]**BigInt(n)),gt=(a,b)=>a[0]*b[1]>b[0]*a[1];
const fac=n=>{let z=1n;for(let i=2;i<=n;i++)z*=BigInt(i);return z};
function I(n){let t=F(14n**BigInt(n),25n**BigInt(n)*fac(n)),S=t;for(let k=1;k<=6;k++){t=mul(t,F(196,625*k*(n+k)));S=plus(S,t)}t=mul(t,F(196,625*7*(n+7)));return {lo:S,hi:plus(S,div(t,sub(F(1),F(196,625*8*(n+8)))))}} 
const r=div(I(2).lo,I(1).hi),z=mul(F(25,14),I(1).lo),a=mul(r,pow(z,4)),t=mul(r,pow(z,8)),lam=F(168,100);
const pop=x=>{let k=0;for(;x;x>>=1)k+=x&1;return k},ok=(u,v)=>{for(let j=0;j<2;j++){let x=(u>>j)&3,y=(v>>j)&3;if((x===1&&y===2)||(x===2&&y===1))return false}return true};
const states=[];for(let u=0;u<8;u++)for(let v=0;v<8;v++)if(ok(u,v))states.push([u,v]);const ix=new Map(states.map(([u,v],i)=>[u*8+v,i]));
const x=[686420,177167,176206,184660,177167,40462,184660,195200,779144,177167,184660,201419,40462,195200,774584,176206,184660,184660,177753,880023,177167,176206,184660,184660,177753,779144,201419,177167,40462,184660,195200,884574,201419,201419,40462,195200,880023,176206,184660,177167,184660,177753,1000000,201419,176206,184660,201419,40462,184660,177753];
if(states.length!==50||x.length!==50||x.some(v=>v<=0))throw Error('states');
for(let i=0;i<states.length;i++){let [u,v]=states[i],sum=F(0);for(let w=0;w<8;w++)if(ok(v,w)){let P=(v&1)+((v>>2)&1)+pop((v^(v>>1))&3)+pop(v^w),B=0;for(let j=0;j<3;j++){let q=(v>>j)&1;if(q!==((u>>j)&1)||q!==((w>>j)&1)||q!==(j?((v>>(j-1))&1):0)||q!==(j<2?((v>>(j+1))&1):0))B++}B+=(v&1)+((v>>2)&1);sum=plus(sum,mul(F(x[ix.get(v*8+w)]),mul(pow(a,P),pow(z,B))))}if(gt(mul(lam,F(x[i])),sum))throw Error('Collatz row '+i)}
if(!gt(mul(pow(t,5),lam),F(1)))throw Error('pressure not obstruction');
console.log('PASS width3 + two zero rows, rho>=1.68, t^5 rho>1 (cavity majorant only)');