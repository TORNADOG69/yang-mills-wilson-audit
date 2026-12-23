// Exact stripe SOS incidence and beta=1.12 rational shape sum.
const L=[8,6,8,6],mod=(n,i)=>(n%L[i]+L[i])%L[i],add=(x,j,s=1)=>x.map((a,i)=>i===j?mod(a+s,i):a),pk=(x,i,j)=>[...x,i,j].join(","),lk=(x,i)=>[...x,i].join(","),pp=s=>s.split(",").map(Number);
const links=s=>{let a=pp(s),x=a.slice(0,4),i=a[4],j=a[5];return [lk(x,i),lk(add(x,j),i),lk(x,j),lk(add(x,i),j)]};
const inc=s=>{let a=pp(s),x=a.slice(0,4),i=a[4],p=[];for(let j=0;j<4;j++)if(j!==i)p.push(pk(x,Math.min(i,j),Math.max(i,j)),pk(add(x,j,-1),Math.min(i,j),Math.max(i,j)));return p};
for(const h of [[0,0,0,0,0,0,0,0],[0,1,2,1,0,3,2,0],[0,6,0,6,0,6,0,6],[0,1,1,2,2,2,1,0]]){
 let curve=new Set(),C=new Set(),T=0,TV=0;
 for(let x=0;x<L[0];x++){let a=h[x],b=h[(x+1)%L[0]],xx=(x+1)%L[0];curve.add(lk([x,0,a,0],0));for(let y=0;y<L[1];y++)C.add(pk([x,y,a,0],0,1));if(a!==b){T+=2;TV+=Math.abs(a-b);for(let z=Math.min(a,b);z<Math.max(a,b);z++){curve.add(lk([xx,0,z,0],2));for(let y=0;y<L[1];y++)C.add(pk([xx,y,z,0],1,2))}}}
 let F=C.size,K=new Set([...C].flatMap(links)),D=new Set([...K].flatMap(inc));for(let p of C)D.delete(p);
 if(F!==L[1]*(L[0]+TV)||K.size!==2*F)throw Error('surface area');
 let squareCount=new Map(),verts=new Set();for(const e of curve){let a=pp(e),x=a.slice(0,4),i=a[4];verts.add(x.join(","));verts.add(add(x,i).join(","));for(const p of inc(e).filter(p=>{let a=pp(p).slice(4);return a.includes(0)&&a.includes(2)}))squareCount.set(p,(squareCount.get(p)||0)+1)}
 let external=new Set();for(const v of verts){let x=pp(v);for(let i of [0,2])for(let e of [lk(x,i),lk(add(x,i,-1),i)])if(!curve.has(e))external.add(e)}
 let Ssq=2*curve.size-squareCount.size,Scontact=2*curve.size-external.size;
 if(Ssq<T||Scontact<0||D.size!==L[1]*(8*curve.size-Ssq-Scontact))throw Error('stripe incidence');
 console.log('PASS height',h.join(','),F,D.size,T,Ssq,Scontact);
}
const gcd=(a,b)=>{if(a<0n)a=-a;while(b){let r=a%b;a=b;b=r}return a||1n};const F=(a,b=1)=>{a=BigInt(a);b=BigInt(b);let d=gcd(a,b);return [a/d,b/d]},plus=(a,b)=>F(a[0]*b[1]+b[0]*a[1],a[1]*b[1]),sub=(a,b)=>F(a[0]*b[1]-b[0]*a[1],a[1]*b[1]),mul=(a,b)=>F(a[0]*b[0],a[1]*b[1]),div=(a,b)=>F(a[0]*b[1],a[1]*b[0]),pow=(a,n)=>F(a[0]**BigInt(n),a[1]**BigInt(n)),gt=(a,b)=>a[0]*b[1]>b[0]*a[1];
const fac=n=>{let z=1n;for(let i=2;i<=n;i++)z*=BigInt(i);return z};
function I(n){let t=F(14n**BigInt(n),25n**BigInt(n)*fac(n)),S=t;for(let k=1;k<=6;k++){t=mul(t,F(196,625*k*(n+k)));S=plus(S,t)}t=mul(t,F(196,625*7*(n+7)));return {lo:S,hi:plus(S,div(t,sub(F(1),F(196,625*8*(n+8)))))}} 
const rhi=div(I(2).hi,I(1).lo),zhi=mul(F(25,14),I(1).hi),zlo=mul(F(25,14),I(1).lo),thi=mul(rhi,pow(zhi,8)),t6=pow(thi,6);
const series=plus(F(1),div(mul(F(2),t6),mul(pow(zlo,12),sub(F(1),t6))));
if(!gt(pow(F(957,1000),6),mul(t6,series)))throw Error('stripe pressure');
if(!gt(sub(F(1),pow(F(14,75),36)),pow(F(957,958),36)))throw Error('higher label tail');
console.log('PASS beta1.12 stripe SOS fundamental<.957^baseArea, all labels<.958');