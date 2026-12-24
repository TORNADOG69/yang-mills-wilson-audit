const fs=require('fs');
let A=[1000n,216n,228n,239n,246n,252n,257n,262n,266n,269n,272n,274n];
let B=[], bs=[new Set(),new Set()];
let P=n=>[A[Math.ceil(n/2)]**BigInt(n),1000n**BigInt(n)];
for(let t=0;t<2;t++)for(let p=0;p<=10;p++)for(let q=0;q<=10;q++){
 let [a,b]=P(p),[c,d]=P(q),[e,f]=P(p+q);
 let den=3n*b*d*f;
 let num=den+(t?6n:1n)*(a*d+b*c)*f+(t?21n:11n)*e*b*d;
 let val=Number((1000n*num+den-1n)/den);B.push(val);if(p+q<=10)bs[t].add(val);
}
fs.writeFileSync('/tmp/r7_row10_variance_B.txt',B.join(' ')+'\n');
console.log(bs.map(s=>[...s].sort((a,b)=>a-b)));
