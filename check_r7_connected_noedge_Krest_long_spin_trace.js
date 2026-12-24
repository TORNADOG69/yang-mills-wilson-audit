// Exact high-spin simple support L>=10 trace cap. Side4 3D bipartite torus.
const Q=10n**120n,ce=(a,b)=>(a+b-1n)/b,cp=s=>{let[a,b=""]=s.split(".");return BigInt(a||0)*Q+BigInt(b.padEnd(120,"0"))},cm=(a,b)=>ce(a*b,Q),pw=(a,n)=>{let z=Q;for(let i=0;i<n;i++)z=cm(z,a);return z};let cc=Array(65).fill(0n);for(let[l,mu]of [[6,1],[4,6],[2,15],[0,20],[-2,15],[-4,6],[-6,1]]){let a=2n,b=BigInt(l);cc[1]+=BigInt(mu)*b;for(let n=2;n<=64;n++){let k=BigInt(l)*b-5n*a;cc[n]+=BigInt(mu)*k;a=b;b=k}}for(let n=1;n<=64;n++)if(n%2===0)cc[n]+=256n;
let s=0n;for(let L=10;L<=64;L+=2){let w=ce(9n*pw(cp(".039226"),L)*Q,Q-2n*pw(cp(".125"),L));s+=ce(cc[L]*w,BigInt(2*L))}
if(!(s<cp(".000000077873")))throw Error("long higher-spin simple trace");
for(let [eta,cap]of[[".033",".00000000257"],[".016",".000000001246"],[".0045",".000000000351"],[".00063",".00000000005"]])if(!(cm(s,cp(eta))<cp(cap)))throw Error("long cross cap");
console.log("long higher-spin simple trace and cross caps PASS");
