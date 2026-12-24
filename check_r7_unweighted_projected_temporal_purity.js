// Exact rational unweighted temporal K_G^2 trace upper, SU2 beta=1, 4^3.
function gcd(a,b){while(b){[a,b]=[b,a%b]}return a<0n?-a:a}
class Q{
constructor(n,d=1){n=BigInt(n);d=BigInt(d);let c=gcd(n,d);this.n=n/c;this.d=d/c}
add(b){return new Q(this.n*b.d+b.n*this.d,this.d*b.d)}
sub(b){return this.add(new Q(-b.n,b.d))}
mul(b){return new Q(this.n*b.n,this.d*b.d)}
div(b){return new Q(this.n*b.d,this.d*b.n)}
gt(b){return this.n*b.d>b.n*this.d}
}
const one=new Q(1);
function IBounds(n){let t=one;for(let i=1;i<=n;i++)t=t.div(new Q(2*i));let s=t;let K=12;for(let k=1;k<=K;k++){t=t.div(new Q(4*k*(k+n)));s=s.add(t)}let q=new Q(1,4*(K+1)*(K+n+1));return [s,s.add(t.mul(q).div(one.sub(q)))]}
let [l1,u1]=IBounds(1),[l2,u2]=IBounds(2);let rlo=l2.div(u1),rhi=u2.div(l1);
let w=new Q(29,500);if(!rlo.mul(rlo).gt(new Q(1,18))||!w.gt(rhi.mul(rhi)))throw Error("Bessel bounds fail");
const n=4,S=6*n**3, dirs=[[1,0,0],[-1,0,0],[0,1,0],[0,-1,0],[0,0,1],[0,0,-1]];
const shift=(x,d)=>{let p=[x%n,Math.floor(x/n)%n,Math.floor(x/n/n)];p=p.map((v,i)=>(v+dirs[d][i]+n)%n);return p[0]+n*p[1]+n*n*p[2]};
let v=Array(S).fill(0n);v[0]=1n;let sum=new Q(0),p=one,traces=[];
for(let l=1;l<=20;l++){let u=Array(S).fill(0n);for(let s=0;s<S;s++){let x=Math.floor(s/6),d=s%6;if(!v[s])continue;let y=shift(x,d);for(let e=0;e<6;e++)if(e!=(d^1))u[y*6+e]+=v[s]}v=u;
let tr=v[0]*BigInt(S);traces.push(tr.toString());p=p.mul(w);sum=sum.add(p.mul(new Q(tr,2*l)));}
let r=w.mul(new Q(5)),rp=one;for(let i=0;i<21;i++)rp=rp.mul(r);
let tail=rp.mul(new Q(S,42)).div(one.sub(r));
let ex=sum.add(tail);if(!new Q(282,100000).gt(ex))throw Error("loop exponent bound fail");
// e^x−1≤x/(1−x), enough to upper .00283
let traceEx=ex.div(one.sub(ex));if(!new Q(283,100000).gt(traceEx))throw Error("trace upper fail");
console.log(JSON.stringify({traces,certifiedExponentLessThan:.00282,certifiedTraceExcessLessThan:.00283}));
