// Exact numerical ingredients for nearest-group restoration at beta=28/25
const gcd=(a,b)=>{if(a<0n)a=-a;while(b){let r=a%b;a=b;b=r}return a||1n};const F=(a,b=1)=>{a=BigInt(a);b=BigInt(b);let d=gcd(a,b);return [a/d,b/d]},plus=(a,b)=>F(a[0]*b[1]+b[0]*a[1],a[1]*b[1]),sub=(a,b)=>F(a[0]*b[1]-b[0]*a[1],a[1]*b[1]),mul=(a,b)=>F(a[0]*b[0],a[1]*b[1]),div=(a,b)=>F(a[0]*b[1],a[1]*b[0]),pow=(a,n)=>F(a[0]**BigInt(n),a[1]**BigInt(n)),gt=(a,b)=>a[0]*b[1]>b[0]*a[1];
function I(n,x){let x2=div(pow(x,2),F(4)),q=div(pow(div(x,F(2)),n),F(fac(n))),sum=q;for(let k=1;k<=50;k++){q=div(mul(q,x2),F(k*(n+k)));sum=plus(sum,q)}q=div(mul(q,x2),F(51*(n+51)));return {lo:sum,hi:plus(sum,div(q,sub(F(1),div(x2,F(52*(n+52))))))}}
function fac(n){let t=1n;for(let k=1;k<=n;k++)t*=BigInt(k);return t}
// Exact uniform scalar covariance: t in [0,15].
// second moment E X²= λ+(1−4λ)c², Var X= λ+(r'−λ)c².
const lam0=F(1,4),v0=F(6,100),slope=F(7,100);
for(let j=0;j<150;j++){
 let a=F(j,10),b=F(j+1,10);
 let ru=div(I(2,b).hi,I(1,b).lo),rl=div(I(2,b).lo,I(1,b).hi);
 let lamLo=div(rl,b),lamHi=j===0?lam0:div(div(I(2,a).hi,I(1,a).lo),a);
 let rpLo=sub(sub(F(1),mul(F(3),div(ru,b))),pow(ru,2));
 if(!gt(lamLo,v0)||!gt(plus(rpLo,mul(slope,sub(F(1),mul(F(3),lamHi)))),v0))throw Error('covariance '+j);
}
function R2upper(x){return div(mul(x,pow(plus(F(6),div(x,F(8))),2)),pow(plus(F(24),mul(F(3,2),x)),2))}
for(let j=180;j<1235;j++){
 let d0=F(j,1000),d1=F(j+1,1000),x=mul(F(25,4),sub(mul(F(132,25),d1),F(18,25)));
 if(!gt(mul(F(81,100),d0),R2upper(x)))throw Error('matrix ratio '+j);
}
if(!gt(mul(F(81,100),F(1235,1000)),F(1)))throw Error('tail');
if(!gt(F(532,1000),pow(F(81,100),3)))throw Error('cube');
// Six-staple scalar bound with k chosen raw connectors.
for(let [k,c] of [[2,F(104,100)],[3,F(90,100)],[4,F(80,100)]]){
 let start=60*k;
 for(let j=start;!gt(mul(c,F(j,1000)),F(1));j++){
  let d0=F(j,1000),d1=F(j+1,1000),x=mul(F(25,4),sub(mul(F(127,20),d1),F(3*k,10)));
  if(!gt(mul(c,d0),R2upper(x)))throw Error('six staple '+k+' '+j)
 }
}
const dirs=[];for(let j=0;j<3;j++)for(let s of [-1,1])dirs.push(Array.from({length:3},(_,i)=>i===j?s:0));let key=x=>x.join(','),add=(a,b)=>a.map((x,i)=>x+b[i]);let hist={},collision=0;
function solve(ws,ds){let best=Infinity,bestvec;for(let d=0;d<3;d++)for(let r=0;r<3;r++)if(d!==r){let es=[];let forbidden=new Set;for(let j=0;j<3;j++){for(let [ax,l] of [[d,0],[r,1]])if(ds[j][ax])forbidden.add(j*4+2*l+(ds[j][ax]<0?1:0));for(let k=j+1;k<3;k++){let df=ws[j].map((a,i)=>a-ws[k][i]);if(df.filter(a=>Math.abs(a)===1).length!==2||df.some(a=>Math.abs(a)>1))continue;for(let [ax,l] of [[d,0],[r,1]])if(df[ax])es.push([j*4+2*l+(df[ax]<0?1:0),k*4+2*l+(df[ax]>0?1:0)]);}}
for(let a=-1;a<4;a++)for(let b=-1;b<4;b++)for(let c=-1;c<4;c++){let omit=new Set([...forbidden,a,b>=0?4+b:-1,c>=0?8+c:-1]);if(!es.every(e=>e.some(j=>omit.has(j))))continue;let ks=[0,1,2].map(j=>4-[...omit].filter(x=>x>=4*j&&x<4*j+4).length);let q=ks.reduce((p,k)=>p*([10000,10000,104,90,80][k]),1);if(q<best){best=q;bestvec=ks.sort()}}}return [best,bestvec]}
for(let a=0;a<6;a++)for(let b=a+1;b<6;b++)for(let c=b+1;c<6;c++){let vs=[dirs[a],dirs[b],dirs[c]],D=vs.map(v=>dirs.filter(d=>key(d)!==key(v.map(x=>-x))));for(let da of D[0])for(let db of D[1])for(let dc of D[2]){let ds=[da,db,dc],ws=vs.map((v,i)=>add(v,ds[i]));if(new Set(ws.map(key)).size<3){collision++;continue}let [q,vec]=solve(ws,ds);if(q>=1000000)throw Error('six-staple shell');hist[vec.join(',')]=(hist[vec.join(',')]||0)+1;}}
const expected={'3,4,4':588,'3,3,4':1188,'3,3,3':384,'2,3,3':64,'4,4,4':36};
for(let k of Object.keys(expected))if(hist[k]!==expected[k])throw Error('geometry '+k);
if(collision!==240)throw Error('collision');
console.log('PASS six-staple 1.04/.90/.80 matrix constants, 2260 noncollision shell grammars with max .8424, 240 collision terms');