// Exact integer counting, no library dependencies. All integers < 2^53.
const result=[];
for(let n=1;n<=10;n++){
 const w=(a,b,c,d)=>Math.max(0,n-Math.max(Math.abs(a),Math.abs(b),Math.abs(c),Math.abs(d)));
 let W=0,N=0,C1=0,C2=0;
 for(let a=1-n;a<n;a++)for(let b=1-n;b<n;b++)for(let c=1-n;c<n;c++)for(let d=1-n;d<n;d++){
 const k=w(a,b,c,d);W+=k;N+=k*k;C1+=k*w(a+1,b,c,d);C2+=k*w(a+1,b-1,c,d);
 }
 const P=12*(N-C1)+3*(N-C2);
 if(!(P>W))throw Error("Missing strict obstruction n="+n);
 result.push([n,W,N,C1,C2,P]);
}
console.log(JSON.stringify(result)); console.log('PASS');