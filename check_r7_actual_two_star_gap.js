function g(a,b){while(b){[a,b]=[b,a%b]}return a<0n?-a:a}
class Q{
 constructor(n,d=1n){n=BigInt(n);d=BigInt(d);let c=g(n,d);this.n=n/c;this.d=d/c}
 add(b){return new Q(this.n*b.d+b.n*this.d,this.d*b.d)}
 sub(b){return this.add(new Q(-b.n,b.d))}
 mul(b){return new Q(this.n*b.n,this.d*b.d)}
 div(b){return new Q(this.n*b.d,this.d*b.n)}
 gt(b){return this.n*b.d>b.n*this.d}
}
const one=new Q(1), two=new Q(2);
function upper(x,star){let s=one,t=one;const K=48;
 for(let k=1;k<=K;k++){t=t.mul(x).div(new Q(star?k*(k+1):k));s=s.add(t)}
 let r=x.div(new Q(star?(K+1)*(K+2):K+1));
 return s.add(t.mul(r).div(one.sub(r)));
}
let result=[];
for(let [b2,na,da,nd,dd] of [[3,869,100000,9485,100000],[4,661,1000000,3597,100000],[5,457,10000000,1338,100000]]){
 const U=upper(new Q(9*b2*b2,4),true), V=upper(new Q(b2),false);
 const a=two.div(one.add(U)),d=two.div(one.add(V));
 if(!a.gt(new Q(na,da))||!d.gt(new Q(nd,dd)))throw Error("bound failed");
 result.push({beta:b2/2,adjacent:na/da,diagonal:nd/dd});
}
console.log(JSON.stringify(result)); console.log('PASS');