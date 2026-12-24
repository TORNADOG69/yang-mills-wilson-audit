const fs=require('fs');
let A=[1000n,216n,228n,239n,246n,252n,257n,262n,266n,269n,272n,274n];
const Q=(a,b=1n)=>[BigInt(a),BigInt(b)],P=(n,m=n)=>Q(A[Math.ceil(m/2)]**BigInt(n),1000n**BigInt(n)),mul=(x,y)=>Q(x[0]*y[0],x[1]*y[1]),add=(x,y)=>Q(x[0]*y[1]+x[1]*y[0],x[1]*y[1]),scale=(x,a,b=1)=>mul(x,Q(a,b)),ceil=x=>Number((1000n*x[0]+x[1]-1n)/x[1]);
let B=[];
for(let t=0;t<2;t++)for(let e=0;e<2;e++)for(let p=0;p<=10;p++)for(let q=0;q<=10;q++){
 let n=p+q,a=P(p),b=P(q),c=P(n);
 let z;
 if(!e)z=add(Q(1),add(scale(add(a,b),t?2:1,t?1:3),scale(c,t?7:11,t?1:3)));
 else {
 let t4=scale(P(n,n+1),372,10000);
 if(t)z=add(Q(1),add(scale(add(P(p+1),P(q+1)),2),add(scale(c,1,3),scale(t4,20,3))));
 else z=add(Q(1),add(scale(add(a,b),1,3),add(scale(c,1,9),scale(t4,32,9))));
 }
 B.push(ceil(z));
}
fs.writeFileSync('/tmp/r7_row10_connector_variance_B.txt',B.join(' ')+'\n');
