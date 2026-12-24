
const Q=10n**30n,ce=(a,b)=>(a+b-1n)/b,P=x=>{let[a,b=""]=String(x).split(".");return BigInt(a||"0")*Q+BigInt((b+"0".repeat(30)).slice(0,30))},mp=(a,b)=>ce(a*b,Q),ml=(a,b)=>a*b/Q,pw=(a,n,mul)=>{let b=Q;while(n--)b=mul(b,a);return b},A=(b,m)=>{if(!b)throw Error(m)},num=x=>Number(x)/Number(Q),N=13;
let rh=["1",".24019373",".03922511",".00484310",".00048034",".000039792",".000002830"].map(P),rl=["1",".24019372",".03922510",".00484309",".00048033",".000039791",".000002829"].map(P);for(let n=7;n<N;n++){rh[n]=pw(P(".25"),n,mp);rl[n]=0n}
let T=[rl.map(x=>pw(x,4,ml)),rh.map(x=>pw(x,4,mp))],I=Array.from({length:N},(_,i)=>Array.from({length:N},(_,j)=>i===j?1n:0n)),H=[I];for(let m=1;m<=4;m++){H[m]=Array.from({length:N},(_,i)=>Array.from({length:N},(_,j)=>(j?H[m-1][i][j-1]:0n)+(j<N-1?H[m-1][i][j+1]:0n)))}
let cache=new Map;
function moment(m){let key=m.join(",");if(cache.has(key))return cache.get(key);let out=[];for(let side=0;side<2;side++){let mul=side?mp:ml,A=I.map(row=>row.map(x=>x*Q));for(let j=0;j<4;j++){let B=Array.from({length:N},()=>Array(N).fill(0n));for(let i=0;i<N;i++)for(let k=0;k<N;k++)if(A[i][k])for(let l=0;l<N;l++)if(H[m[j]][k][l])B[i][l]+=mul(A[i][k]*H[m[j]][k][l],T[side][l]);A=B}let tr=A.reduce((s,row,i)=>s+row[i],0n);if(side)tr+=P(".00000000000000000002");out.push(tr)}
// denominator Tr T^4 between1 and1+2e-10
out[0]=out[0]*Q/P("1.0000000002");cache.set(key,out);return out}
let rows=[];for(let i=0;i<4;i++)for(let j=0;j<4;j++)rows.push([i,j]);let means=rows.map(([i,j])=>{let m=[0,0,0,0];m[i]++;m[j]++;return moment(m)}),raw=0n,center=0n;for(let a=0;a<16;a++){let s=0n,t=0n;for(let b=0;b<16;b++){let m=[0,0,0,0];for(let i of rows[a].concat(rows[b]))m[i]++;let z=moment(m),prod=[ml(means[a][0],means[b][0]),mp(means[a][1],means[b][1])],lo=z[0]-prod[1],hi=z[1]-prod[0],ab=(lo<0n?-lo:lo)> (hi<0n?-hi:hi)?(lo<0n?-lo:lo):(hi<0n?-hi:hi);s+=z[1];t+=ab}if(s>raw)raw=s;if(t>center)center=t}
let mean2=means.reduce((s,x)=>s+mp(x[1],x[1]),0n);A(raw<P("5.05"),"raw reference op");A(center<P("2.05"),"centered reference op");A(mean2<P("4.001"),"mean tensor norm square");
return {raw:num(raw),center:num(center),mean2:num(mean2)};

