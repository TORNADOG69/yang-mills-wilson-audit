// node check_r7_direct_adjoint_two_corner.js ORBIT.csv
const fs=require('node:fs');
const csv=fs.readFileSync(process.argv[2],'utf8');
const E=[];for(let i=0;i<8;i++)for(let j=i+1;j<8;j++)if((i>>1)!=(j>>1))E.push([i,j]);
const counts={one:0,dis:0,adj:0,adj0:0};
const bounds={one:[382,1000],dis:[14,10],adj:[24,10],adj0:[3,100]};
const max={one:0,dis:0,adj:0,adj0:0};
const L=(m,n)=>[3*Math.min(m,n),2+Math.min(m,n)];
const minrat=(a,b)=>a[0]*b[1]<b[0]*a[1]?a:b;
const after=(a,b)=>[(a[0]+a[1])*b[0],a[1]*b[1]];
let records=0;
for(const row of csv.trim().split('\n').slice(1)){
 const [mask,c,Z,n4,n6]=row.trim().split(',').map(Number);records++;
 const deg=Array(8).fill(0);E.forEach(([u,v],i)=>{if(mask>>i&1){deg[u]++;deg[v]++}});
 const N=BigInt(Z)*2n**BigInt(n4),D=3n**BigInt(n4+n6);
 const miss=E.filter((_,i)=>!(mask>>i&1));
 function record(key,[jnum,jden]){
  counts[key]++;
  const [U,V]=bounds[key];
  const lhs=N*N*BigInt(jnum)**2n*25n**BigInt(c)*BigInt(V);
  const rhs=D*D*BigInt(jden)**2n*98n**BigInt(c)*BigInt(U);
  if(lhs>=rhs)throw Error(JSON.stringify({key,mask,c,jnum,jden}));
  max[key]=Math.max(max[key],(Number(N)/Number(D))**2*(jnum/jden)**2/(3.92**c)); // diagnostic only
 }
 for(let i=0;i<miss.length;i++){
  const [u,v]=miss[i],m=deg[u]/2,n=deg[v]/2;
  if(m&&n)record("one",L(m,n));
  for(let k=i+1;k<miss.length;k++){
   const [x,y]=miss[k],a=deg[x]/2,b=deg[y]/2,ov=miss[i].filter(z=>miss[k].includes(z));
   if(!ov.length){
    if(m&&n&&a&&b)record("dis",minrat(after(L(m,n),L(a,b)),after(L(a,b),L(m,n))));
   }else{
    const t=ov[0],l=miss[i].find(z=>z!==t),r=miss[k].find(z=>z!==t),d=deg[t]/2,e=deg[l]/2,f=deg[r]/2;
    if(!e||!f)continue;
    if(!d){const [x,y]=L(e,f);record("adj0",[x,3*y]);}
    else record("adj",minrat(after(L(d,e),L(d+1,f)),after(L(d,f),L(d+1,e))));
   }
  }
 }
}
if(records!==560||counts.one!==5668||counts.dis!==16233||counts.adj!==12326||counts.adj0!==2194)throw Error(JSON.stringify({records,counts}));
if(567n*567n*24n>=879n*879n*10n)throw Error('global factor');
if(567n*382n>=217n*1000n)throw Error('isolated factor');
console.log('PASS',records,counts,max);
