// node check_r7_k6_exception_dual_certificates.js ORBIT.csv FIRST1.csv FIRST2.csv FIRST3.csv DUAL.json
const fs=require('node:fs'),csv=fs.readFileSync(process.argv[2],'utf8'),first=process.argv.slice(3,6).map(p=>fs.readFileSync(p,'utf8')),cert=JSON.parse(fs.readFileSync(process.argv[6],'utf8'));
const E=[];for(let i=0;i<8;i++)for(let j=i+1;j<8;j++)if((i>>1)!=(j>>1))E.push([i,j]);
const orbit=new Map(csv.trim().split('\n').slice(1).map(x=>x.split(",").map(Number)).map(a=>[a[0],a]));
const data=new Map();for(const f of first)for(let row of f.trim().split('\n').slice(1)){const [mask,e,Z,K]=row.split(",").map(Number);data.set(mask*24+e,[Z,K])}
const gcd=(a,b)=>{if(a<0n)a=-a;while(b){let r=a%b;a=b;b=r}return a||1n};const F=(a,b=1)=>{a=BigInt(a);b=BigInt(b);let d=gcd(a,b);return [a/d,b/d]},add=(a,b)=>F(a[0]*b[1]+b[0]*a[1],a[1]*b[1]),sub=(a,b)=>F(a[0]*b[1]-b[0]*a[1],a[1]*b[1]),mul=(a,b)=>F(a[0]*b[0],a[1]*b[1]),div=(a,b)=>F(a[0]*b[1],a[1]*b[0]),gt=(a,b)=>a[0]*b[1]>b[0]*a[1];
const P=new Map([["2,4,4","276480","221184"],["2,4,6","4147200","3317760"],["2,6,6","43545600","31104000"],["4,2,2","17280","17280"],["4,2,4","207360","138240"],["4,2,6","3110400","2073600"],["6,4,4","29859840","13271040"],["6,4,6","348364800","149299200"],["6,6,6","4199040000","1586304000"],["4,6,8","5225472000","2488320000"],["6,6,8","56136499200","20901888000"],["2,2,4","27648","27648"],["4,4,8","497664000","265420800"],["6,2,4","2488320","1658880"],["2,6,8","696729600","497664000"],["4,4,4","2580480","1474560"],["4,4,6","31104000","16588800"],["4,6,6","385689600","186624000"]].map(([k,n,d])=>[k,F(n,d)]));const Tr=new Map([["[[4,4,4,4],[[0,1],[1,2],[2,3]]]","65","28"],["[[4,4,4,6],[[0,1],[1,2],[2,3]]]","65","28"],["[[6,4,4,6],[[0,1],[1,2],[2,3]]]","5203","2000"],["[[4,4,4],[[0,1],[0,2],[1,2]]]","29","10"],["[[4,2,4,4],[[0,1],[1,2],[2,3]]]","3","2"],["[[4,4,2,6],[[0,1],[1,2],[2,3]]]","3","2"],["[[4,4,2],[[0,1],[0,2],[1,2]]]","9","4"],["[[2,4,4,4],[[0,1],[0,2],[0,3]]]","65","48"],["[[2,4,6,6],[[0,1],[0,2],[0,3]]]","74","45"],["[[2,4,4,6],[[0,1],[0,2],[0,3]]]","25","16"],["[[2,6,6,6],[[0,1],[0,2],[0,3]]]","772","425"],["[[4,4,4,4],[[0,1],[0,2],[0,3]]]","127","56"],["[[4,6,4,6],[[0,1],[1,2],[2,3]]]","571","200"],["[[6,4,4],[[0,1],[0,2],[1,2]]]","27","8"],["[[4,4,6,6],[[0,1],[0,2],[0,3]]]","1073","400"],["[[4,4,4,6],[[0,1],[0,2],[0,3]]]","199","80"],["[[6,4,6,6],[[0,1],[1,2],[2,3]]]","923","290"],["[[4,6,6,6],[[0,1],[0,2],[0,3]]]","2128","725"]].map(([k,n,d])=>[k,F(n,d)]));const L=(m,n)=>F(3*Math.min(m,n),2+Math.min(m,n));
function tripleLambda(e,d,da){let dg=Array(8).fill(0);e.flat().forEach(v=>dg[v]++);let vs=Array.from({length:8},(_,v)=>v).filter(v=>dg[v]),order,deg=v=>d[v]+2*(da[v]-dg[v]);if(vs.length===3&&vs.every(v=>dg[v]===2)){order=vs.sort((a,b)=>deg(b)-deg(a));}else if(vs.length===4&&vs.some(v=>dg[v]===3)){let u=vs.find(v=>dg[v]===3);order=[u,...vs.filter(v=>v!==u).sort((a,b)=>deg(a)-deg(b))]}else if(vs.length===4&&vs.filter(v=>dg[v]===1).length===2&&vs.filter(v=>dg[v]===2).length===2){let start=vs.find(v=>dg[v]===1);order=[start];while(order.length<4){let nxt=e.find(x=>x.includes(order.at(-1))&&x.some(v=>!order.includes(v)))?.find(v=>!order.includes(v));if(nxt===undefined)return;order.push(nxt)}let de=order.map(deg);if(de[0]>de[3]||de[0]===de[3]&&de[1]>de[2])order.reverse()}else return;
let ds=order.map(deg),I=e.map(([u,v])=>[order.indexOf(u),order.indexOf(v)].sort()).sort((a,b)=>a[0]-b[0]||a[1]-b[1]);return Tr.get(JSON.stringify([ds,I]))}
function lambda(T,I,S,d){if(I===0||(I&T)!==I)throw Error('constraint subset');let da=Array(8).fill(0),ids=Array.from({length:6},(_,i)=>i).filter(i=>I>>i&1);
 for(let i=0;i<6;i++)if(T>>i&1)S[i].forEach(v=>da[v]++);
 if(ids.length===1){let [u,v]=S[ids[0]];return L(d[u]/2+da[u]-1,d[v]/2+da[v]-1)}
 if(ids.length===2){let e=S[ids[0]],f=S[ids[1]],u=e.find(v=>f.includes(v));if(u===undefined){let D=[...e,...f].map(v=>d[v]+2*(da[v]-1));if(!D.every(n=>[2,4,6].includes(n)))return;return mul(L(D[0]/2,D[1]/2),L(D[2]/2,D[3]/2))}let v=e.find(x=>x!==u),w=f.find(x=>x!==u),D=[d[u]+2*(da[u]-2),d[v]+2*(da[v]-1),d[w]+2*(da[w]-1)];return P.get([D[0],Math.min(D[1],D[2]),Math.max(D[1],D[2])].join(","))}
 if(ids.length===3)return tripleLambda(ids.map(i=>S[i]),d,da);
}
function prep(mask,ids){let [m,c,Z,n4,n6]=orbit.get(mask),d=Array(8).fill(0);E.forEach(([u,v],i)=>{if(mask>>i&1){d[u]++;d[v]++}});if(ids.length!==6||new Set(ids).size!==6||ids.some(i=>mask>>i&1))throw Error('bad assignment');
 const sing=ids.map(i=>{let [u,v]=E[i];if(!d[u]||!d[v])return F(0);let [z,K]=data.get(mask*24+i);if(z!==Z)throw Error('singleton Z');return F(9*K,z*(d[u]/2+2)*(d[v]/2+2))});
 return {c,Z,n4,n6,d,S:ids.map(i=>E[i]),sing};
}
function verifyBound(mask,ids,M){let {c,Z,n4,n6}=prep(mask,ids),N=BigInt(Z)*2n**BigInt(n4),D=3n**BigInt(n4+n6);
 let lhs=254n**BigInt(c)*567n**6n*N*N*M[0]*M[0],rhs=999n**BigInt(c+6)*D*D*M[1]*M[1];
 if(lhs>=rhs)throw Error('bound fail '+mask+' '+ids);return (Number(lhs)/Number(rhs))**(1/(c+6))*.999}
let ok=[],max=0;
for(const [mask,ids,weights] of cert){const {d,S,sing}=prep(mask,ids),coeff=Array.from({length:64},()=>F(0));let rhs=F(0);
 for(const [T,I,wn,wd] of weights){let l=lambda(T,I,S,d),w=F(wn,wd);if(l===undefined||w[0]<0n||w[1]<=0n)throw Error('invalid dual');let constant=l;
 for(let B=T;B;B=(B-1)&T){let cf=(B&I)===I?F(1):(B&I)===0?F(-l[0],l[1]):F(0);if(B&(B-1))coeff[B]=add(coeff[B],mul(w,cf));else constant=sub(constant,mul(cf,sing[Math.log2(B)]))}
 rhs=add(rhs,mul(w,constant));}
 for(let B=1;B<64;B++)if(B&(B-1))if(gt(F(B===63?1:0),coeff[B]))throw Error('dual coefficient fail '+mask+' '+B);
 max=Math.max(max,verifyBound(mask,ids,rhs));ok.push([mask,ids]);
}
const extra=[[3537781,[1,3,7,17,19,23]],[3537781,[1,3,17,19,22,23]],[1243007,[7,11,16,19,21,23]],[390655,[9,11,17,19,21,23]],[390655,[9,11,17,19,22,23]],[1243007,[7,11,16,18,19,21]]];
for(const [mask,ids] of extra){let {d,S,sing}=prep(mask,ids),U=Array(64).fill(null);U[0]=F(1);
 for(let T=1;T<64;T++){let ids=Array.from({length:6},(_,i)=>i).filter(i=>T>>i&1),a=Array(8).fill(0);ids.forEach(i=>S[i].forEach(v=>a[v]++));if(a.some((x,i)=>x===1&&!d[i])){U[T]=F(0);continue}
  if(ids.length===1){U[T]=sing[ids[0]];continue}
  let single=ids.map(i=>[1<<i,lambda(T,1<<i,S,d)]),adj=[],dis=[];
  for(let i of ids)for(let j of ids.filter(j=>j>i)){let I=(1<<i)|(1<<j),l=lambda(T,I,S,d);if(l!==undefined)(S[i].some(v=>S[j].includes(v))?adj:dis).push([I,l])}
  let best=null;for(const con of [single,adj,dis,adj.concat(dis)]){if(!con.length)continue;let z=F(0);for(let B=(T-1)&T;;B=(B-1)&T){let cf=F(0);for(const [I,l] of con){if((B&I)===0)cf=add(cf,l);else if((B&I)===I)cf=sub(cf,F(1))}if(cf[0]>0n)z=add(z,mul(cf,U[B]));if(!B)break}let v=div(z,F(con.length));if(best===null||gt(best,v))best=v}U[T]=best;
 }max=Math.max(max,verifyBound(mask,ids,U[63]));ok.push([mask,ids]);
}
if(cert.length!==66||extra.length!==6||new Set(ok.map(([m,s])=>m+':'+s.join(","))).size!==72)throw Error('exception count');
console.log(JSON.stringify({ok,max}));
