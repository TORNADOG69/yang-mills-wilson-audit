
const Q=10n**30n,ce=(a,b)=>(a+b-1n)/b,P=x=>{let[a,b=""]=String(x).split(".");return BigInt(a||"0")*Q+BigInt((b+"0".repeat(30)).slice(0,30))},mp=(a,b)=>ce(a*b,Q),ml=(a,b)=>a*b/Q,pw=(a,n,mul)=>{let b=Q;while(n--)b=mul(b,a);return b},A=(b,m)=>{if(!b)throw Error(m)},num=x=>Number(x)/Number(Q),N=17;
let rh=["1",".24019373",".03922511",".00484310",".00048034",".000039792",".000002830"].map(P),rl=["1",".24019372",".03922510",".00484309",".00048033",".000039791",".000002829"].map(P);for(let n=7;n<N;n++){rh[n]=pw(P(".25"),n,mp);rl[n]=0n}
let T=[rl.map(x=>pw(x,4,ml)),rh.map(x=>pw(x,4,mp))],I=Array.from({length:N},(_,i)=>Array.from({length:N},(_,j)=>i===j?1n:0n)),H=[I];for(let m=1;m<=6;m++){H[m]=Array.from({length:N},(_,i)=>Array.from({length:N},(_,j)=>(j?H[m-1][i][j-1]:0n)+(j<N-1?H[m-1][i][j+1]:0n)))}
let cache=new Map;
function moment(m){let key=m.join(",");if(cache.has(key))return cache.get(key);let out=[];for(let side=0;side<2;side++){let mul=side?mp:ml,A=I.map(row=>row.map(x=>x*Q));for(let j=0;j<4;j++){let B=Array.from({length:N},()=>Array(N).fill(0n));for(let i=0;i<N;i++)for(let k=0;k<N;k++)if(A[i][k])for(let l=0;l<N;l++)if(H[m[j]][k][l])B[i][l]+=mul(A[i][k]*H[m[j]][k][l],T[side][l]);A=B}let tr=A.reduce((s,row,i)=>s+row[i],0n);if(side)tr+=P(".0000000000000000001");out.push(tr)}
// denominator Tr T^4 between1 and1+2e-10
out[0]=out[0]*Q/P("1.0000000002");cache.set(key,out);return out}

let sum=0n,fac=n=>{let x=1n;for(let i=2n;i<=BigInt(n);i++)x*=i;return x};for(let a=0;a<=6;a++)for(let b=0;b<=6-a;b++)for(let c=0;c<=6-a-b;c++){let d=6-a-b-c,z=moment([a,b,c,d])[1],m=fac(6)/(fac(a)*fac(b)*fac(c)*fac(d));sum+=m*mp(z,z)}
A(sum<P("1200"),"reference sixth");return num(sum);

