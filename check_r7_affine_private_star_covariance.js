// Exact numerical ingredients for nearest-group restoration at beta=28/25
const gcd=(a,b)=>{if(a<0n)a=-a;while(b){let r=a%b;a=b;b=r}return a||1n};const F=(a,b=1)=>{a=BigInt(a);b=BigInt(b);let d=gcd(a,b);return [a/d,b/d]},plus=(a,b)=>F(a[0]*b[1]+b[0]*a[1],a[1]*b[1]),sub=(a,b)=>F(a[0]*b[1]-b[0]*a[1],a[1]*b[1]),mul=(a,b)=>F(a[0]*b[0],a[1]*b[1]),div=(a,b)=>F(a[0]*b[1],a[1]*b[0]),pow=(a,n)=>F(a[0]**BigInt(n),a[1]**BigInt(n)),gt=(a,b)=>a[0]*b[1]>b[0]*a[1];
function I(n,x){let x2=div(pow(x,2),F(4)),q=div(pow(div(x,F(2)),n),F(fac(n))),sum=q;for(let k=1;k<=50;k++){q=div(mul(q,x2),F(k*(n+k)));sum=plus(sum,q)}q=div(mul(q,x2),F(51*(n+51)));return {lo:sum,hi:plus(sum,div(q,sub(F(1),div(x2,F(52*(n+52))))))}}
function fac(n){let t=1n;for(let k=1;k<=n;k++)t*=BigInt(k);return t}
for(let j=0;j<150;j++){let x=F(j,10),y=F(j+1,10),ru=div(I(2,y).hi,I(1,y).lo),rp=sub(sub(F(1),div(mul(F(3),ru),y)),pow(ru,2)),lu=j===0?F(1,4):div(div(I(2,x).hi,I(1,x).lo),x);if(!gt(rp,mul(F(28,100),mul(F(25,4),pow(lu,2)))))throw Error('scaled covariance '+j)}
if(!gt(F(987,1000),div(F(1),plus(F(1),F(14,1000)))))throw Error('affine norm');
if(!gt(F(1),mul(F(125),pow(F(28,100),6)))||!gt(F(1),mul(F(125),pow(F(375,1000),6)))||!gt(mul(F(125),pow(F(625,1000),6)),F(1)))throw Error('branch thresholds');
console.log('PASS affine scaled covariance >.28, relative ratio <.987, ℓ² threshold examples');