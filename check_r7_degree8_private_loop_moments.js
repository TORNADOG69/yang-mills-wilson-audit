// Exact outward scaled BigInt arithmetic, standalone Node.js. No external dependencies.
console.log(JSON.stringify((function(){
const S=10n**36n;
const floor=(a,b)=>{if(b<=0n)throw "b";return a>=0n?a/b:-((-a+b-1n)/b)};
const ceil=(a,b)=>-floor(-a,b);
const rat=(a,b=1n)=>[floor(BigInt(a)*S,BigInt(b)),ceil(BigInt(a)*S,BigInt(b))];
const dec=t=>{let [a,b=""]=String(t).split(".");let n=BigInt((a||"0")+b);return rat(n,10n**BigInt(b.length))};
const plus=(a,b)=>[a[0]+b[0],a[1]+b[1]], neg=a=>[-a[1],-a[0]], sub=(a,b)=>plus(a,neg(b));
const mul=(a,b)=>{let xs=[a[0]*b[0],a[0]*b[1],a[1]*b[0],a[1]*b[1]];return [floor(xs.reduce((x,y)=>x<y?x:y),S),ceil(xs.reduce((x,y)=>x>y?x:y),S)]};
const div=(a,b)=>{if(b[0]<=0n)throw "division";let xs=[floor(a[0]*S,b[0]),floor(a[0]*S,b[1]),floor(a[1]*S,b[0]),floor(a[1]*S,b[1])], ys=[ceil(a[0]*S,b[0]),ceil(a[0]*S,b[1]),ceil(a[1]*S,b[0]),ceil(a[1]*S,b[1])];return [xs.reduce((x,y)=>x<y?x:y),ys.reduce((x,y)=>x>y?x:y)]};
const abs=a=>[a[0]>=0n?a[0]:a[1]<=0n?-a[1]:0n,(-a[0]>a[1]?-a[0]:a[1])];
const pow=(a,n)=>{let r=rat(1);while(n--)r=mul(r,a);return r};
const sum=xs=>xs.reduce(plus,rat(0)), fact=n=>{let r=1n;for(let i=1;i<=n;i++)r*=BigInt(i);return r};
const term=(m,x,k)=>rat(BigInt(x)**BigInt(m+2*k),2n**BigInt(m+2*k)*fact(k)*fact(m+k));
const bes=(m,x)=>{let v=sum(Array.from({length:21},(_,k)=>term(m,x,k)));return [v[0],v[1]+2n*term(m,x,21)[1]]};
const r=(n,x)=>div(bes(n+1,x),bes(1,x)), q=n=>mul(rat(n+1),r(n,1)), c=q(1);
const mult1=n=>[n+1,n-1].filter(x=>x>=0), mult2=n=>n===0?[2]:n===1?[3,1]:[n+2,n,n-2];
const q1=q(1),q2=q(2),v0=sum([rat(1),q2,neg(mul(mul(rat(2),c),q1)),pow(c,2)]), chi2=plus(rat(1),q2);
const Z1=mul(rat(2),bes(1,1)),Z2=bes(1,2);
const Cauchy2=mul(div(Z2,pow(Z1,2)),div(r(1,2),rat(2))); // norm squared of K a_i, K a_i^2 no larger
const CAP=dec(".52");if(Cauchy2[1]>pow(CAP,2)[0])throw "Cauchy cap";
let out=[];
const show=a=>[Number(a[0])/Number(S),Number(a[1])/Number(S)];
for(let power of [3,4]){
 let arr=Array.from({length:8},(_,i)=>{let n=i+1,R=pow(r(n,3),power),d=rat(n+1),weight=mul(d,R),density=mul(d,weight);
 let fmean=sub(sum(mult1(n).map(q)),mul(c,q(n)));
 let fv=sum([sum(mult2(n).map(q)),neg(mul(mul(rat(2),c),sum(mult1(n).map(q)))),mul(sub(plus(rat(1),pow(c,2)),v0),q(n))]);
 let f2=sub(sum(mult2(n).map(q)),mul(q2,q(n)));
 return {R,weight,density,den:mul(density,r(n,1)),mean:mul(weight,abs(fmean)),var:mul(weight,abs(fv)),chi2:mul(weight,abs(f2))};
 });
 // n>=9 factorial upper, ratios <= (11/10)^2 (1.5/11)^power < .01 for p>=3
 const tail=mul(rat(100,99),mul(rat(100),pow(rat(3n**9n,2n**9n*fact(10)),power)));
 const ts=key=>sum(arr.map(a=>a[key]));
 const denom=sub(rat(1),plus(ts("den"),tail));
 const density=plus(rat(1),plus(ts("density"),tail));
 const mean=div(sum([abs(sub(q1,c)),ts("mean"),mul(dec("2.48"),tail)]),denom);
 const vmax=plus(v0,div(plus(ts("var"),mul(dec("7.04"),tail)),denom));
 const minchi2=sub(chi2,div(plus(ts("chi2"),mul(dec("5.12"),tail)),denom));
 const tailHigher=plus(sum(arr.slice(1).map(a=>a.weight)),div(tail,rat(10)));
 const vector=div(plus(mul(mul(rat(4),arr[0].R),r(1,1)),mul(CAP,tailHigher)),denom);
 const dirSecond=div(sum([r(1,1),mul(mul(rat(4),arr[0].R),r(2,1)),mul(CAP,tailHigher)]),denom);
 const meanRaw=plus(c,mean), chi2Upper=plus(chi2,div(plus(ts("chi2"),mul(dec("5.12"),tail)),denom));
 const Rw1=pow(r(1,4),power),Rw2=pow(r(2,4),power);
 const cp=power===3?[".421","1.107",".244",".358",".785"]:[".211","1",".118",".292",".750"];const cw=power===3?[".570","1.120",".285",".280",".760"]:[".376","1.042",".188",".261",".754"];const chk=(a,b,n)=>{if(a[1]>dec(b)[0])throw "cap "+n+" "+show(a)+" > "+b};chk(mean,cp[0],"Pmean");chk(vmax,cp[1],"Pvar");chk(vector,cp[2],"Pvec");chk(dirSecond,cp[3],"Pdir");chk(sub(rat(1),div(minchi2,rat(4))),cp[4],"Pimag");chk(mul(rat(2),Rw1),cw[0],"Wmean");chk(plus(rat(1),mul(rat(3),Rw2)),cw[1],"Wvar");chk(Rw1,cw[2],"Wvec");chk(plus(rat(1,4),mul(rat(3,4),Rw2)),cw[3],"Wdir");chk(plus(rat(3,4),mul(rat(1,4),Rw2)),cw[4],"Wimag");
 out.push({power,denom:show(denom),density:show(density),mean:show(mean),vmax:show(vmax),minchi2:show(minchi2),vector:show(vector),dirSecond:show(dirSecond),meanRaw:show(meanRaw),chi2Upper:show(chi2Upper),wMean:show(mul(rat(2),Rw1)),wVector:show(Rw1),wV:show(plus(rat(1),mul(rat(3),Rw2))),wDir:show(plus(rat(1,4),mul(rat(3,4),Rw2))),wImag:show(plus(rat(3,4),mul(rat(1,4),Rw2)))})
}
return out;
})(),null,2));
console.log("PASS full cycle and private arm moment caps");

