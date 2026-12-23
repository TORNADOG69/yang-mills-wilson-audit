const gcd=(a,b)=>{if(a<0n)a=-a;while(b){let r=a%b;a=b;b=r}return a||1n};const F=(a,b=1)=>{a=BigInt(a);b=BigInt(b);let d=gcd(a,b);return [a/d,b/d]},plus=(a,b)=>F(a[0]*b[1]+b[0]*a[1],a[1]*b[1]),sub=(a,b)=>F(a[0]*b[1]-b[0]*a[1],a[1]*b[1]),mul=(a,b)=>F(a[0]*b[0],a[1]*b[1]),div=(a,b)=>F(a[0]*b[1],a[1]*b[0]),pow=(a,n)=>F(a[0]**BigInt(n),a[1]**BigInt(n)),gt=(a,b)=>a[0]*b[1]>b[0]*a[1];const beta=F(28,25),x=mul(F(4),beta),x2=div(pow(x,2),F(4));const fac=n=>{let t=1n;for(let k=1;k<=n;k++)t*=BigInt(k);return t};
function I(n){let q=div(pow(div(x,F(2)),n),F(fac(n))),sum=q;for(let k=1;k<=16;k++){q=div(mul(q,x2),F(k*(n+k)));sum=plus(sum,q)}q=div(mul(q,x2),F(17*(n+17)));return {lo:sum,hi:plus(sum,div(q,sub(F(1),div(x2,F(18*(n+18))))))}}
if(!gt(F(7,10),div(I(2).hi,I(1).lo))||!gt(F(1),div(x,F(6))))throw Error('Bessel');
function expUpper(x){let q=F(1),sum=q;for(let k=1;k<=40;k++){q=div(mul(q,x),F(k));sum=plus(sum,q)}q=div(mul(q,x),F(41));return plus(sum,div(q,sub(F(1),div(x,F(42)))))}
if(!gt(F(8000),expUpper(mul(F(8),beta))))throw Error('HS');
if(!gt(F(1,100000),mul(F(8000),pow(F(7,10),62))))throw Error('cycle');
console.log('PASS uniform wrapping chain norm and trace correction');