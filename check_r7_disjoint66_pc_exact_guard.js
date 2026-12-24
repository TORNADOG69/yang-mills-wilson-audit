const fs=require('fs'),path=require('path'),data=JSON.parse(fs.readFileSync(path.join(__dirname,'d12_disjoint66_pc_moments.json'))),cert=JSON.parse(fs.readFileSync(path.join(__dirname,'d12_disjoint66_pc_certificate.json')));
const U=10n**12n,R=658048n,R2=341953n,DEN=1000000n,ceil=(a,b)=>(a+b-1n)/b;
const V1=k=>U+ceil(3n*U*R2**BigInt(k),DEN**BigInt(k));const V=(k1,k2)=>ceil(V1(k1)*V1(k2),U);
function gg(k1,k2,l1,l2,p,c){let k=k1+k2,l=l1+l2,t=k+l-p,half=Math.ceil(t/2),keep=Math.max(half,t-c,0),v=V(k1,k2),w=V(l1,l2),a=ceil(v*w,U),b=ceil(16n*(v>w?v:w)*R**BigInt(2*half),DEN**BigInt(2*half)),z=ceil(256n*U*R**BigInt(2*keep),DEN**BigInt(2*keep));return [a,b,z].reduce((x,y)=>x<y?x:y)}
let sec={},total=0n;if(Object.keys(data).length!==Object.keys(cert).length)throw Error('keys');for(let [key,m] of Object.entries(data)){let [a,b]=key.split('|'),[ta,q,k1,k2]=a.split(':').map(Number),[tb,qq,l1,l2]=b.split(':').map(Number),k=k1+k2,l=l1+l2,M=m.M.map(BigInt),coef=cert[key].map(BigInt);if(ta!==66||tb!==66||q!==qq||m.den!=='144')throw Error('group');
for(let p=0;p<=k+l;p++)for(let c=0;c<=4*Math.min(k,l);c++){let grid=[1,p,c,p*p,p*c,c*c],h=coef.reduce((s,x,i)=>s+x*BigInt(grid[i]),0n);if(h<gg(k1,k2,l1,l2,p,c))throw Error('bad majorant '+key)}
let raw=coef.reduce((s,x,i)=>s+x*M[i],0n);if(raw<0n)throw Error('negative');let cap=ceil(raw,144n);total+=cap;sec[q]=(sec[q]||0n)+cap}
const weight=x=>ceil(x*120125n**24n,500000n**24n); // .24025 safe (old LP arithmetic used .2402)
const S=10n**40n,c=x=>{let [a,b=""]=String(x).split(".");return BigInt(a)*S+BigInt((b+"0".repeat(40)).slice(0,40))},mul=(a,b)=>ceil(a*b,S),pow=(x,n)=>{let a=S;while(n--)a=mul(a,x);return a};function isqrt(x){if(x===0n)return 0n;let y=1n<<BigInt((x.toString(2).length+1)>>1);for(;;){let z=(y+x/y)>>1n;if(z>=y)return y;y=z}}const rt=x=>{let y=isqrt(x*S);return y*y===x*S?y:y+1n};
const r=c("0.24025"),K0=4n*1408n*c("113.73"),K1=4n*384n*c("7.136"),eta0=mul(pow(r,12),ceil(K0+3n*K1,2n)),eta1=mul(pow(r,12),rt(mul(K0,K1))),eta2=mul(pow(r,12),K1);
if(weight(total)>=710000000n||eta0>=c("0.01246")||eta1>=c("0.00310")||eta2>=c("0.000406"))throw Error('cap');

// Direct cross to leading frames via exact raw variance trace from representation counts.
let tr={};for(let [key,m] of Object.entries(data)){let [a,b]=key.split('|');if(a!==b)continue;let [ty,q,k1,k2]=a.split(':').map(Number),M0=BigInt(m.M[0]),root=isqrt(M0);if(root*root!==M0||root%12n!==0n)throw Error("group count");let count=root/12n;tr[q]=(tr[q]||0n)+count*V(k1,k2)}
const trS=q=>ceil(tr[q]*S,U), crossP=mul(mul(pow(r,16),c("1.517")),trS(0)),cross6n=mul(mul(pow(r,18),c("71.12")),trS(0)),cross6s=mul(mul(pow(r,18),c("7.136")),trS(1));
if(crossP>=c("0.000251")||cross6n>=c("0.000679")||cross6s>=c("0.0000254"))throw Error("cross cap");

const fmt=x=>(x/S).toString()+"."+((x%S).toString().padStart(40,"0").slice(0,20));
console.log(JSON.stringify({total:String(weight(total)),sector:Object.fromEntries(Object.entries(sec).map(([k,v])=>[k,String(weight(v))])),eta:[fmt(eta0),fmt(eta1),fmt(eta2)],tr:Object.fromEntries(Object.entries(tr).map(([k,v])=>[k,fmt(ceil(v*S,U))])),crossP:fmt(crossP),cross6n:fmt(cross6n),cross6s:fmt(cross6s)}));
