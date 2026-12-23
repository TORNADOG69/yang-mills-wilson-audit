// Exact Haar coupled polynomial and local perturbation arithmetic.
const gcd=(a,b)=>{if(a<0n)a=-a;while(b){let r=a%b;a=b;b=r}return a||1n};const F=(a,b=1)=>{a=BigInt(a);b=BigInt(b);let d=gcd(a,b);return [a/d,b/d]},plus=(a,b)=>F(a[0]*b[1]+b[0]*a[1],a[1]*b[1]),sub=(a,b)=>F(a[0]*b[1]-b[0]*a[1],a[1]*b[1]),mul=(a,b)=>F(a[0]*b[0],a[1]*b[1]),div=(a,b)=>F(a[0]*b[1],a[1]*b[0]),pow=(a,n)=>F(a[0]**BigInt(n),a[1]**BigInt(n)),gt=(a,b)=>a[0]*b[1]>b[0]*a[1];
function K(s){return plus(mul(F(4),s),mul(F(12),plus(sub(mul(F(3,2),pow(s,2)),s),F(1,4))))}
if(K(F(9))[0]!==1389n||K(F(100))[0]!==179203n)throw Error('Haar variance coefficient');
let x=F(262,1000),term=F(1),ex=F(1);for(let j=1;j<=15;j++){term=div(mul(term,x),F(j));ex=plus(ex,term)}term=div(mul(term,x),F(16));ex=plus(ex,div(term,sub(F(1),div(x,F(17)))));if(!gt(F(100,76),ex)||!gt(mul(F(37,1000),F(76,100)),F(28,1000)))throw Error('perturbation');
const E=(j,s=1)=>Array.from({length:4},(_,i)=>i===j?s:0),add=(a,b)=>a.map((x,i)=>x+b[i]),neg=a=>a.map(x=>-x),key=a=>a.join(','),link=(a,b)=>[key(a),key(b)].sort().join('|'),p=(x,i,j)=>{let y=add(x,E(i)),z=add(x,E(j)),w=add(y,E(j));return [link(x,y),link(y,w),link(z,w),link(x,z)]},dirs=[];for(let j=1;j<4;j++)for(let s of [-1,1])dirs.push(E(j,s));let hist={};
for(let omit=0;omit<6;omit++)for(let de=1;de<4;de++)for(let ro=1;ro<4;ro++)if(de!==ro){let chosen=new Set;for(let a=0;a<6;a++){let v=dirs[a];chosen.add(link(v,add(v,E(0))));if(a===omit)continue;for(let [j,lay] of [[de,0],[ro,1]])for(let s of [-1,1]){let d=E(j,s);if(key(d)===key(v)||key(d)===key(neg(v)))continue;let x=add(v,E(0,lay));chosen.add(link(x,add(x,d)))}let w=add(v,v);chosen.add(link(w,add(w,E(0))))}let n=0;for(let x0=-1;x0<=1;x0++)for(let x1=-3;x1<=3;x1++)for(let x2=-3;x2<=3;x2++)for(let x3=-3;x3<=3;x3++)for(let i=0;i<4;i++)for(let j=i+1;j<4;j++)if(p([x0,x1,x2,x3],i,j).some(k=>chosen.has(k)))n++;hist[chosen.size+','+n]=(hist[chosen.size+','+n]||0)+1}
if(hist['25,131']!==24||hist['23,121']!==12||Object.keys(hist).length!==2)throw Error('local incidence');
console.log('PASS Haar K(9)=1389,K(100)=179203; perturbation .972; 23/25 links and 121/131 plaquettes all 36 cases');
// Cap-based uniform vMF degree-two polynomial norm lower.
let exp9=F(1),q9=F(1);for(let j=1;j<=25;j++){q9=div(mul(q9,F(9)),F(j));exp9=plus(exp9,q9)}
if(!gt(exp9,mul(F(18,100),F(43751))))throw Error('exp9');
if(!gt(mul(F(7,11),F(31,100)),F(19,100))||!gt(F(39,400),pow(F(31,100),2)))throw Error('Haar density');
let K2=plus(plus(F(1),mul(F(3),pow(F(11),2))),mul(F(5),pow(div(sub(mul(F(3),pow(F(11),2)),F(1)),F(2)),2)));
if(K2[0]!==164169n||K2[1]!==1n)throw Error('K2');
let base=mul(mul(F(7,20),F(19,100)),F(18,100)),kappa=F(7,100000000);
for(let [K,w] of [[K2,F(1)],[F(364),F(39,400)],[F(1),pow(F(39,400),2)]])if(!gt(div(mul(base,w),K),kappa))throw Error('cap norm');
console.log('PASS vMF degree-two cap norm >7e-8 Haar and 14-dimensional upper');