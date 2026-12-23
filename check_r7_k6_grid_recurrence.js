// node check_r7_k6_grid_recurrence.js ORBIT.csv FIRST1.csv FIRST2.csv FIRST3.csv
const fs=require('node:fs'),csv=fs.readFileSync(process.argv[2],'utf8'),first=process.argv.slice(3).map(p=>fs.readFileSync(p,'utf8'));
const E=[];for(let i=0;i<8;i++)for(let j=i+1;j<8;j++)if((i>>1)!=(j>>1))E.push([i,j]);
const data=new Map();for(const f of first)for(const row of f.trim().split('\n').slice(1)){const [mask,e,Z,K]=row.trim().split(',').map(Number);data.set(mask*24+e,[Z,K])}
const D=840,G=1000000,ceil=(a,b)=>{if(!Number.isSafeInteger(a)||!Number.isSafeInteger(b)||a<0||b<=0)throw Error('unsafe grid arithmetic');let q=Math.floor(a/b);while(q*b>a)q--;while(q*b<a)q++;return q};
const L=(m,n)=>{const a=Math.min(m,n);let q=3*a*D/(a+2);if(!Number.isInteger(q))throw Error('L denominator');return q};
let counts=Array(7).fill(0),nrec=0,bad=[],max=Array(7).fill(0);
const pop=new Uint8Array(64);for(let i=1;i<64;i++)pop[i]=pop[i>>1]+(i&1);
for(const row of csv.trim().split('\n').slice(1)){const [mask,c,Z,n4,n6]=row.trim().split(',').map(Number);nrec++;
 const d=Array(8).fill(0);E.forEach(([u,v],i)=>{if(mask>>i&1){d[u]++;d[v]++}});
 const N=BigInt(Z)*2n**BigInt(n4),B=3n**BigInt(n4+n6),baseN=254n**BigInt(c)*N*N,baseD=B*B*BigInt(G)**2n;
 const leftPow=Array.from({length:7},(_,k)=>baseN*567n**BigInt(k)),rightPow=Array.from({length:7},(_,k)=>baseD*999n**BigInt(c+k));
 if(leftPow[0]*BigInt(G)**2n>rightPow[0])throw Error('pure support');
 const miss=E.map((e,i)=>({e,i})).filter(({i})=>!(mask>>i&1)),U=new Map([[0,G]]);
 function calc(S,sm){
  const k=S.length,a=Array(8).fill(0);S.flatMap(s=>s.e).forEach(v=>a[v]++);
  if(a.some((v,i)=>v===1&&!d[i])){U.set(sm,0);return}
  counts[k]++;let M;
  if(k===1){
    let {e:[u,v],i}=S[0],x=data.get(mask*24+i);
    if(!x||x[0]!==Z)throw Error('missing singleton input');
    let n=9n*BigInt(x[1])*BigInt(G),q=BigInt(Z)*BigInt((d[u]/2+2)*(d[v]/2+2));M=Number((n+q-1n)/q);
  }else{
    let lam=S.map(({e:[u,v]})=>L(d[u]/2+a[u]-1,d[v]/2+a[v]-1)),sum=lam.reduce((x,y)=>x+y,0),full=(1<<k)-1;
    let keys=Array(full).fill(0),ls=Array(full).fill(0),vals=Array(full).fill(G);let z=0;
    for(let B=0;B<full;B++){if(B){const b=B&-B,j=31-Math.clz32(b);keys[B]=keys[B^b]|(1<<S[j].i);ls[B]=ls[B^b]+lam[j];vals[B]=U.get(keys[B]);if(vals[B]===undefined)throw Error('missing lower subset')}let coef=sum-ls[B]-D*pop[B];if(coef>0)z+=coef*vals[B]}
    M=ceil(z,k*D);
    let pairs=[];for(let i=0;i<k;i++)for(let j=i+1;j<k;j++){let u=S[i].e.find(v=>S[j].e.includes(v));if(u===undefined)continue;let v=S[i].e.find(x=>x!==u),w=S[j].e.find(x=>x!==u),dd=d[u]+2*(a[u]-2),l=d[v]+2*(a[v]-1),r=d[w]+2*(a[w]-1);if(dd!==4||![4,6].includes(l)||![4,6].includes(r))continue;
      pairs.push([(1<<i)|(1<<j),l===4&&r===4?7*D/4:l===6&&r===6?31*D/15:15*D/8]);}
    if(pairs.length){let z=0;for(let B=0;B<full;B++){let coef=0;for(const [I,l] of pairs){if((B&I)===0)coef+=l;else if((B&I)===I)coef-=D}if(coef>0)z+=coef*vals[B]}M=Math.min(M,ceil(z,pairs.length*D))}
  }
  U.set(sm,M);let lhs=leftPow[k]*BigInt(M)**2n;
  let gg=(Number(lhs)/Number(rightPow[k]))**(1/(c+k))*.999;max[k]=Math.max(max[k],gg);
  if(lhs>=rightPow[k])bad.push({mask,S:S.map(s=>s.i),k,M});
 }
 for(let k=1;k<=6;k++){function rec(S,sm,j){if(S.length===k){calc(S,sm);return}for(let i=j;i<=miss.length-(k-S.length);i++)rec([...S,miss[i]],sm|(1<<miss[i].i),i+1)}rec([],0,0)}
}
if(nrec!==560||counts[1]!==5668||counts[2]!==30753||counts[3]!==111099||counts[4]!==298104||counts[5]!==629030||counts[6]!==1085220)throw Error('count');
console.log(JSON.stringify({nrec,counts,max,bad}));