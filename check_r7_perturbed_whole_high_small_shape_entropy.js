const gcd=(a,b)=>{if(a<0n)a=-a;while(b){let r=a%b;a=b;b=r}return a||1n};const F=(a,b=1)=>{a=BigInt(a);b=BigInt(b);let d=gcd(a,b);return [a/d,b/d]},plus=(a,b)=>F(a[0]*b[1]+b[0]*a[1],a[1]*b[1]),sub=(a,b)=>F(a[0]*b[1]-b[0]*a[1],a[1]*b[1]),mul=(a,b)=>F(a[0]*b[0],a[1]*b[1]),div=(a,b)=>F(a[0]*b[1],a[1]*b[0]),pow=(a,n)=>F(a[0]**BigInt(n),a[1]**BigInt(n)),gt=(a,b)=>a[0]*b[1]>b[0]*a[1];
const fac=n=>{let z=1n;for(let i=2;i<=n;i++)z*=BigInt(i);return z};
function I(n){let t=F(14n**BigInt(n),25n**BigInt(n)*fac(n)),S=t;for(let k=1;k<=6;k++){t=mul(t,F(196,625*k*(n+k)));S=plus(S,t)}t=mul(t,F(196,625*7*(n+7)));return {lo:S,hi:plus(S,div(t,sub(F(1),F(196,625*8*(n+8)))))}} 

const t=F(9063,10000),zl=F(11652,10000),eta=F(8,1000),f4=F(1530,1000),f3=F(1135,1000),f2=F(1058,1000);
if(!gt(mul(F(25,14),I(1).lo),zl)||!gt(t,mul(F(1000,999),mul(div(I(2).hi,I(1).lo),pow(mul(F(25,14),I(1).hi),8)))))throw Error('Bessel envelope');
if(!gt(mul(F(8,5),sub(F(1),div(pow(t,4),pow(zl,4)))),F(1)))throw Error('sea factor');
function expLo(x){let term=F(1),sum=term;for(let k=1;k<=8;k++){term=div(mul(term,x),F(k));sum=plus(sum,term)}return sum}
function shape(m,w,h){let M=(x,y)=>x<0||y<0||x>=w||y>=h?0:((m>>(x*h+y))&1);if(!Array.from({length:h},(_,y)=>M(0,y)).some(Boolean)||!Array.from({length:h},(_,y)=>M(w-1,y)).some(Boolean)||!Array.from({length:w},(_,x)=>M(x,0)).some(Boolean)||!Array.from({length:w},(_,x)=>M(x,h-1)).some(Boolean))return null;
let k0=0;while(!(m>>k0&1))k0++;let seen=new Set([k0]),stack=[k0];while(stack.length){let k=stack.pop(),x=k/h|0,y=k%h;for(let [u,v] of [[x-1,y],[x+1,y],[x,y-1],[x,y+1]])if(M(u,v)){let q=u*h+v;if(!seen.has(q)){seen.add(q);stack.push(q)}}}let n=0;for(let k=0;k<w*h;k++)n+=m>>k&1;if(n!==seen.size)return null;
let p=0,B=0,Q=0,T=0,Ic=0,O=0,n4=0,n3=0,n2=0;const bd=(x,y)=>new Set([M(x-1,y-1),M(x-1,y),M(x,y-1),M(x,y)]).size>1;
for(let x=-1;x<=w;x++)for(let y=-1;y<=h;y++){let a=M(x-1,y-1),b=M(x-1,y),c=M(x,y-1),d=M(x,y);if(a===d&&b===c&&a!==b)return null;let cnt=a+b+c+d;if(cnt===1||cnt===3)T++;let q=d,ds=[M(x-1,y),M(x,y+1),M(x+1,y),M(x,y-1)].map(v=>v!==q),k=ds.filter(Boolean).length,adj=ds.some((v,i)=>v&&ds[(i+1)%4]);if(k)B++;if(k===4)Q++;if(k===2&&!adj)O++;if(q){if(k===4)n4++;if(k===3)n3++;if(k===2&&adj)n2++}p+=Number(M(x+1,y)!==q)+Number(M(x,y+1)!==q);if(M(x,y-1)===q&&bd(x,y)&&bd(x+1,y))Ic++;if(M(x-1,y)===q&&bd(x,y)&&bd(x,y+1))Ic++;}
if(B-Q!==2*p-T-O)throw Error('identity');return {p,T,Ic,O,n4,n3,n2}}
let counts={},fail=[];for(let w=1;w<=6;w++)for(let h=1;h<=7-w;h++)for(let m=1;m<(1<<(w*h));m++){let s=shape(m,w,h);if(!s||s.p>14)continue;let {p,T,Ic,O,n4,n3,n2}=s;counts[p]=(counts[p]||0)+1;let w0=div(pow(t,p),pow(zl,T+Ic+O)),ub=mul(expLo(mul(eta,F(p))),mul(pow(f4,n4),mul(pow(f3,n3),pow(f2,n2))));if(!gt(mul(ub,sub(F(1),w0)),F(1)))fail.push({w,h,m,s});}
if(fail.length)throw Error(JSON.stringify(fail.slice(0,10)));if(!gt(mul(expLo(mul(eta,F(16))),sub(F(1),div(pow(t,16),pow(zl,4)))),F(1)))throw Error('large contractible');
if(!gt(mul(expLo(mul(eta,F(32))),sub(F(1),pow(t,32))),F(1)))throw Error('winding');
console.log(JSON.stringify(counts)+' PASS all small shape plateau factors and large contour thresholds');