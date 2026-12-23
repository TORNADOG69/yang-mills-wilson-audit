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
const q1=ratioBound(F(28,100),F(125)),meanMax=F(4706,1000),T2=mul(F(5),pow(meanMax,2)),q2=ratioBound(F(1905,100000),T2);
if(!gt(F(965,1000),q1)||!gt(F(998,1000),q2)||!gt(F(962,1000),mul(q1,q2)))throw Error('nested ratio');
console.log('PASS affine full ANOVA Gaussian lower moment constants q1<.965, q2<.998, product<.962');