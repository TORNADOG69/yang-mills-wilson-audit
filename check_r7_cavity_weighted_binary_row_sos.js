// Exact binary SOS perimeter incidence and alternating-row transfer bound
const L=[8,6,6,6],mod=(a,i)=>(a%L[i]+L[i])%L[i],add=(x,j,s=1)=>x.map((a,i)=>i===j?mod(a+s,i):a),pk=(x,i,j)=>[...x,i,j].join(","),lk=(x,i)=>[...x,i].join(","),pp=s=>s.split(",").map(Number);
const links=s=>{let a=pp(s),x=a.slice(0,4),i=a[4],j=a[5];return [lk(x,i),lk(add(x,j),i),lk(x,j),lk(add(x,i),j)]};
const inc=s=>{let a=pp(s),x=a.slice(0,4),i=a[4],p=[];for(let j=0;j<4;j++)if(j!==i)p.push(pk(x,Math.min(i,j),Math.max(i,j)),pk(add(x,j,-1),Math.min(i,j),Math.max(i,j)));return p};
for(let caseid=0;caseid<8;caseid++){const h=(i,j)=>{i=mod(i,0);j=mod(j,1);return j%2?0:caseid===0?0:caseid===1?1:caseid===2?i%2:Number(((i*17+j*13+caseid*19+i*j*7)%11)<5)};
let C=new Set(),P=0,B=0;
for(let i=0;i<L[0];i++)for(let j=0;j<L[1];j++){let v=h(i,j);C.add(pk([i,j,v,0],0,1));let a=h(i+1,j),b=h(i,j+1);if(a!==v){P++;C.add(pk([mod(i+1,0),j,0,0],1,2))}if(b!==v){P++;C.add(pk([i,mod(j+1,1),0,0],0,2))}if([h(i-1,j),h(i+1,j),h(i,j-1),h(i,j+1)].some(w=>w!==v))B++;}
let F0=L[0]*L[1],K=new Set([...C].flatMap(links)),D=new Set([...K].flatMap(inc));for(let p of C)D.delete(p);
if(C.size!==F0+P||K.size!==2*C.size||D.size!==8*F0+4*P+B)throw Error('incidence');console.log('PASS',caseid,P,B,D.size)}
const gcd=(a,b)=>{if(a<0n)a=-a;while(b){let r=a%b;a=b;b=r}return a||1n};const F=(a,b=1)=>{a=BigInt(a);b=BigInt(b);let d=gcd(a,b);return [a/d,b/d]},plus=(a,b)=>F(a[0]*b[1]+b[0]*a[1],a[1]*b[1]),sub=(a,b)=>F(a[0]*b[1]-b[0]*a[1],a[1]*b[1]),mul=(a,b)=>F(a[0]*b[0],a[1]*b[1]),div=(a,b)=>F(a[0]*b[1],a[1]*b[0]),pow=(a,n)=>F(a[0]**BigInt(n),a[1]**BigInt(n)),gt=(a,b)=>a[0]*b[1]>b[0]*a[1];
const fac=n=>{let z=1n;for(let i=2;i<=n;i++)z*=BigInt(i);return z};
function I(n){let t=F(14n**BigInt(n),25n**BigInt(n)*fac(n)),S=t;for(let k=1;k<=6;k++){t=mul(t,F(196,625*k*(n+k)));S=plus(S,t)}t=mul(t,F(196,625*7*(n+7)));return {lo:S,hi:plus(S,div(t,sub(F(1),F(196,625*8*(n+8)))))}} 
const rhi=div(I(2).hi,I(1).lo),zhi=mul(F(25,14),I(1).hi),thi=mul(rhi,pow(zhi,8)),u=mul(pow(rhi,2),pow(zhi,11)),v=mul(pow(rhi,2),pow(zhi,10)),lam=F(1161,1000),uB=F(382,1000);
// p(λ) increasing for λ>=1, λ1>=1, and p(λ) decreases with u,v at λ>1.
if(!gt(plus(sub(pow(lam,2),mul(plus(F(1),u),lam)),mul(u,sub(F(1),v))),F(0))||!gt(uB,u)||!gt(F(1),v))throw Error('eigenvalue bounds');
if(!gt(pow(F(976,1000),12),mul(pow(thi,12),plus(pow(lam,6),pow(uB,6)))))throw Error('row pressure');
if(!gt(sub(F(1),pow(F(14,75),36)),pow(F(976,977),36)))throw Error('higher labels');
console.log('PASS alternating-row binary SOS<.976^baseArea, all labels<.977');