// Exact rational Bessel interval checker for actual canceled-staple
// two-link conditional heatbath gap 1-I2(beta)/I1(beta).
// This is a finite conditional exterior certificate only, not uniform
// over all exterior configurations or any large weighted cluster.
function gcd(a,b){while(b){let r=a%b;a=b;b=r}return a<0n?-a:a}
function q(a,b=1n){let d=gcd(a,b);return [a/d,b/d]}
const add=(a,b)=>q(a[0]*b[1]+b[0]*a[1],a[1]*b[1]);
const mul=(a,b)=>q(a[0]*b[0],a[1]*b[1]);
const div=(a,b)=>q(a[0]*b[1],a[1]*b[0]);
const sub=(a,b)=>add(a,[-b[0],b[1]]);
const lt=(a,b)=>a[0]*b[1]<b[0]*a[1];
function bes(n,b,N){
  let x=q(BigInt(b),2n),t=q(1n);
  for(let i=1;i<=n;i++)t=mul(t,div(x,q(BigInt(i))));
  let sum=t;
  for(let k=1;k<=N;k++){
    t=mul(t,div(mul(x,x),q(BigInt(k*(k+n)))));
    sum=add(sum,t);
  }
  let next=mul(t,div(mul(x,x),q(BigInt((N+1)*(N+1+n)))));
  let rat=div(mul(x,x),q(BigInt((N+2)*(N+2+n))));
  if(!lt(rat,q(1n)))throw Error("tail ratio not below one");
  return [sum,add(sum,div(next,sub(q(1n),rat)))];
}
function outward12(a,upper){
  let m=10n**12n,z=a[0]*m/a[1];
  if(upper && z*a[1]<a[0]*m)z++;
  let s=z.toString().padStart(13,"0");
  return s.slice(0,-12)+"."+s.slice(-12);
}
const targets=[[2,566872573277n],[4,341952732640n],[10,145814691676n],[20,74012251417n],[50,29846918424n],[100,14962119991n]];
for(const [beta,target] of targets){
  const N=beta+100, a=bes(1,beta,N),b=bes(2,beta,N);
  const lo=sub(q(1n),div(b[1],a[0]));
  const hi=sub(q(1n),div(b[0],a[1]));
  const floor=q(target,10n**12n),ceil=q(target+1n,10n**12n);
  if(lt(lo,floor)||lt(ceil,hi))throw Error("interval certificate failed beta="+beta);
  console.log("beta="+beta+" gap in ["+outward12(lo,false)+", "+outward12(hi,true)+"] PASS");
}
