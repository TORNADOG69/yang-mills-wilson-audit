// Exact feasible countermodel to cyclic-subset LP sufficiency at five corners.
// Not actual SU(2) mixed moments. No external input.
const cases=[{"mask":1769471,"single":[[271512576,325656576],[271512576,325656576],[285189120,325656576],[285189120,325656576],[316422144,325656576]],"vars":[3,5,6,7,9,10,11,12,13,14,15,17,18,19,20,21,22,23,24,25,26,27,28,29,30,31],"X":[18977,18561,18561,22285,18561,18561,22285,19185,21662,21662,0,17612,17612,23235,18235,21662,22611,0,18235,22611,21662,0,22611,0,0,223582],"fail":0,"t":22.3582,"g":1.014716097679762,"S":[16,18,21,22,23],"data":[1769471,19,20353536,5,3]},{"mask":3668863,"single":[[283944960,321933312],[277106688,321933312],[277106688,321933312],[301483008,321933312],[301483008,321933312]],"vars":[3,5,6,7,9,10,11,12,13,14,15,17,18,19,20,21,22,23,24,25,26,27,28,29,30,31],"X":[18900,18900,19111,22212,18677,18361,22772,18361,22299,23087,0,18677,18361,22299,18361,22772,23087,0,19486,22436,21963,0,21963,0,0,227052],"fail":0,"t":22.7052,"g":1.0150460921214668,"S":[7,10,19,22,23],"data":[3668863,19,20120832,5,3]}];
const E=[];for(let i=0;i<8;i++)for(let j=i+1;j<8;j++)if((i>>1)!=(j>>1))E.push([i,j]);
const add=(a,b)=>[a[0]*b[1]+b[0]*a[1],a[1]*b[1]],F=a=>[BigInt(a),1n];
for(const z of cases){
 const {mask,single,vars,X,S,data}=z;const k=5,full=31;
 const d=Array(8).fill(0);E.forEach(([u,v],i)=>{if(mask>>i&1){d[u]++;d[v]++}});
 const R=Array(full+1).fill(null);R[0]=F(1);single.forEach(([a,b],i)=>R[1<<i]=[BigInt(a),BigInt(b)]);X.forEach((x,i)=>R[vars[i]]=[BigInt(x),10000n]);
 if(R.some(r=>!r||r[0]<0n||r[1]<=0n))throw Error('positivity');
 let count=0;
 for(let T=1;T<=full;T++){
  let da=Array(8).fill(0);for(let j=0;j<k;j++)if(T>>j&1)E[S[j]].forEach(v=>da[v]++);
  if(da.some((x,v)=>x===1&&!d[v])&&R[T][0]!==0n)throw Error('singlet zero');
  for(let i=0;i<k;i++)if(T>>i&1){
   let [u,v]=E[S[i]],m=Math.min(d[u]/2+da[u]-1,d[v]/2+da[v]-1),plus=R[0],minus=F(0);
   for(let B=T;B;B=(B-1)&T){if(B>>i&1)minus=add(minus,R[B]);else plus=add(plus,R[B])}
   if(BigInt(m+2)*minus[0]*plus[1]>BigInt(3*m)*plus[0]*minus[1])throw Error('subset inequality');
   count++;
  }
 }
 // Rigorous envelope > 1 even using smaller (lower, actual beta=2.5) r2=.507, r3=.188.
 const [,c,Z,n4,n6]=data,N=BigInt(Z)*2n**BigInt(n4),D=3n**BigInt(n4+n6);
 const [a,b]=R[full];
 const lhs=507n**BigInt(c)*564n**5n*N*N*a*a;
 const rhs=2000n**BigInt(c)*1000n**5n*D*D*b*b;
 if(lhs<=rhs)throw Error('not obstruction');
 console.log('PASS',mask,count,'R5=',String(a)+'/'+String(b));
}

