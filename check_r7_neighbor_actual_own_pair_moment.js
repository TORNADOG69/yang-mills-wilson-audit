const S=10n**100n,F=[1n];for(let i=1;i<=160;i++)F.push(F[i-1]*BigInt(i));const C=(n,k)=>F[n]/F[k]/F[n-k],ce=(a,b)=>(a+b-1n)/b,mul=(a,b)=>ce(a*b,S),pw=(a,n)=>{let r=S;while(n--)r=mul(a,r);return r};
let R=Array(121).fill(1n);for(let d=2;d<=4;d++)R=R.map((_,j)=>R.slice(0,j+1).reduce((s,r,k)=>s+r*C(j+1,k)*C(j+1,k+1)/BigInt(j+1),0n));
function I(n,k,g){let lo=0n,hi=0n;for(let j=0;j<=21;j++){let m=BigInt(2*j+n),a=S*k**m,b=(2n*g)**m*F[j]*F[j+n];if(j<21){lo+=a/b;hi+=ce(a,b)}else hi+=2n*ce(a,b)}return[lo,hi]}
function rUp(n,k,g){return ce(I(n+1,k,g)[1]*S,I(1,k,g)[0])}
function makeK(m,g){let L=60,G=4n*g*g,den=F[L]*F[L+1]*G**60n,coe=Array.from({length:61},(_,l)=>R[l+m]*(F[L]/F[l])*(F[L+1]/F[l+1]));let tail=ce(2n*S*16n**BigInt(m)*64n**61n,F[61]*F[62]);return h=>{let num=0n;for(let l=0;l<=L;l++)num+=coe[l]*h**BigInt(2*l)*G**BigInt(L-l);let zlo=S;for(let l=1;l<=20;l++)zlo+=S*h**BigInt(2*l)/(G**BigInt(l)*F[l]*F[l+1]);return ce((ce(num*S,den)+tail)*S**4n,zlo**4n)}}

let R3=Array(121).fill(1n);for(let d=2;d<=3;d++)R3=R3.map((_,j)=>R3.slice(0,j+1).reduce((s,r,k)=>s+r*C(j+1,k)*C(j+1,k+1)/BigInt(j+1),0n));
function M3(a,b,g){let K=60,G=4n*g*g, den=F[K]*F[K+1]*F[K]*b**60n*G**60n,ms=Array.from({length:61},(_,m)=>a**BigInt(m)*b**BigInt(K-m)*(F[K]/F[m])),coe=[];
for(let l=0;l<=K;l++){let z=0n;for(let m=0;m<=K;m++)z+=ms[m]*R3[l+m];coe[l]=z*(F[K]/F[l])*(F[K+1]/F[l+1]);}
let tail=3n**12n*(ce(2n*S*36n**61n,F[61]*F[62])+ce(2n*S*(9n*a)**61n,b**61n*F[61]));
return h=>{let num=0n;for(let l=0;l<=K;l++)num+=coe[l]*h**BigInt(2*l)*G**BigInt(K-l);let zlo=S;for(let l=1;l<=20;l++)zlo+=S*h**BigInt(2*l)/(G**BigInt(l)*F[l]*F[l+1]);return ce((ce(num*S,den)+tail)*S**3n,zlo**3n);}
}
let G=51200n,M3h=M3(2n,5n,G),ct=0,depth=0,max=0,target=S*8461n/1000n;
function rec(l,h,d){ct++;let K1=4n*S+12n*pw(rUp(1,h,G),2),v=M3h(h)+ce(58343n*K1,100000n)-58343n*S*l*l/(100000n*G*G);if(v<=target){max=Math.max(max,Number(v)/Number(target));depth=Math.max(depth,d);return;}if(h-l<=1n)throw Error("dual");let mid=(l+h)/2n;rec(l,mid,d+1);rec(mid,h,d+1)}
for(let l=0n;l<4n*G;l+=512n)rec(l,l+512n,0);
console.log({ct,depth,max,m3bound:8.461});
function sqrtUp(x){if(x<=0n)return 0n;let z=BigInt(Math.ceil(Math.sqrt(Number(x))));while(z*z<x)z++;while((z-1n)*(z-1n)>=x)z--;return z}
function expLo(a,b){let r=S,z=S;for(let j=1n;j<=55n;j++){r=r*a/(b*j);z+=r}return z}
let q=164n,c=129n,a=660n,d=1000n,Rm=659n,count=0,ratio=0;
for(let H0=0n;H0<3000n;H0+=20n){let H1=H0+20n,best=0n;
 for(let M0=0n;M0<Rm;M0+=20n){let M1=M0+20n;if(M1>Rm)M1=Rm;
 for(let x0=-M1;x0<M1;x0+=20n){let x1=x0+20n;if(x1>M1)x1=M1;
 let hxmax=(x1>=0n?H1:H0)*x1,hxmin=(x0>=0n?H0:H1)*x0;
 let denom=4n*d**3n+c*(H0*H0+d*d+2n*hxmin),inner=H1*H1*d*d+2n*a*hxmax*d+a*a*M1*M1;
 if(inner<0n)inner=0n;
 let extra=4n*q*q*d**4n+4n*q*hxmax*d**3n+4n*q*a*M1*M1*d**2n;if(extra<0n)extra=0n;
 let v=M1*M1*inner+extra,base=(d-2n*q)*d*d-a*M0*M0,b=ce((base+sqrtUp(v))*S,denom);if(b>best)best=b;count++;
 }
 }
 let z=ce(mul(pw(best,22),target)*S,expLo(2n*H0*H0,5n*d*d)),cap=S*493n**22n/1000n**22n;if(z>=cap)throw Error("pair moment");ratio=Math.max(ratio,Number(z)/Number(cap))
}
if(count!==168300)throw Error("mask count");console.log({count,ratio,effective:0.493});