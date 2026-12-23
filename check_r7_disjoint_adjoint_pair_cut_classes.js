// Exact disjoint two-adjoint selected-pair cut bound, 205 class checks.
const match=xs=>{if(!xs.length)return [[]];return xs.slice(1).flatMap(b=>match(xs.filter(x=>x!==xs[0]&&x!==b)).map(t=>[[xs[0],b],...t]))};
function enumerate(d){const E=[];for(let i=0;i<4;i++)for(let j=i+1;j<4;j++)E.push([i,j]);let out=[];function rec(k,r,a){if(k===E.length){if(r.every(x=>x%2===0))out.push(a.slice());return}let [u,v]=E[k];for(let n=0;n<=Math.min(r[u],r[v]);n++){let s=r.slice();s[u]-=n;s[v]-=n;rec(k+1,s,[...a,n])}}rec(0,d,[]);return {E,out}}
function countLoops(R,P){let n=R.length*2,p=Array.from({length:n},(_,i)=>i);const f=x=>{while(p[x]!==x)x=p[x];return x};let l=n;for(const [a,b] of R.concat(P)){let u=f(a),v=f(b);if(u!==v){p[u]=v;l--}}return l}
for(const [d0,d1,expected] of [[2,2,17],[2,4,23],[2,6,24],[4,4,38],[4,6,44],[6,6,59]]){
 let d=[d0,d1,2,2],{E,out}=enumerate(d),groups=[],t=0;for(let a of d)groups.push(Array.from({length:a},()=>t++));
 const P0=match(groups[0]),P1=match(groups[1]),M0=groups[2],M1=groups[3];let attain=0;
 for(const a of out){let st=[0,0,0,0],R=[];for(let k=0;k<E.length;k++){let [u,v]=E[k];for(let j=0;j<a[k];j++)R.push([groups[u][st[u]++],groups[v][st[v]++]])}
  for(let i=0;i<4;i++)while(st[i]<d[i])R.push([groups[i][st[i]++],groups[i][st[i]++]]);
  let num=0,den=0;for(const A of P0)for(const B of P1){let old=A.concat(B,[M0,M1]),L=countLoops(R,old),w=4**L;den+=w*(d0/2)*(d1/2);
   for(let i=0;i<A.length;i++)for(let j=0;j<B.length;j++){let [u,v]=A[i],[x,y]=B[j], [p,q]=M0,[r,s]=M1,base=A.filter((_,k)=>k!==i).concat(B.filter((_,k)=>k!==j));
    let X=[[[u,v],[p,q]],[[u,p],[v,q]],[[u,q],[v,p]]],Y=[[[x,y],[r,s]],[[x,r],[y,s]],[[x,s],[y,r]]];
    for(let a=0;a<3;a++)for(let b=0;b<3;b++)num+=(a===0?-1:2)*(b===0?-1:2)*4**countLoops(R,base.concat(X[a],Y[b]));}}
  if(!Number.isSafeInteger(num)||!Number.isSafeInteger(den))throw Error('unsafe');
  const lhs=BigInt(num)*BigInt(d0/2)*BigInt(d1/2),rhs=9n*BigInt(d0/2+2)*BigInt(d1/2+2)*BigInt(den);
  if(lhs>rhs)throw Error('bound');if(lhs===rhs)attain++;
 }
 if(out.length!==expected||!attain)throw Error('class/max');console.log('PASS',d0,d1,out.length,attain);
}
