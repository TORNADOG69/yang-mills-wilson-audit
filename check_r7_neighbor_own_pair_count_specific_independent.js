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
function sqrtUp(x){if(x<=0n)return 0n;let z=BigInt(Math.ceil(Math.sqrt(Number(x))));while(z*z<x)z++;while((z-1n)*(z-1n)>=x)z--;return z}
function expLo(a,b){let r=S,z=S;for(let j=1n;j<=55n;j++){r=r*a/(b*j);z+=r}return z}
let q=164n,c=129n,a=660n,d=1000n,Rm=659n,count=0,B=[];
for(let H0=0n;H0<3000n;H0+=10n){let H1=H0+10n,best=0n;
 for(let M0=0n;M0<Rm;M0+=10n){let M1=M0+10n;if(M1>Rm)M1=Rm;
 for(let x0=-M1;x0<M1;x0+=10n){let x1=x0+10n;if(x1>M1)x1=M1;let hxmax=(x1>=0n?H1:H0)*x1,hxmin=(x0>=0n?H0:H1)*x0;let denom=4n*d**3n+c*(H0*H0+d*d+2n*hxmin),inner=H1*H1*d*d+2n*a*hxmax*d+a*a*M1*M1;if(inner<0n)inner=0n;
 let extra=4n*q*q*d**4n+4n*q*hxmax*d**3n+4n*q*a*M1*M1*d**2n;if(extra<0n)extra=0n;let v=M1*M1*inner+extra,base=(d-2n*q)*d*d-a*M0*M0,b=ce((base+sqrtUp(v))*S,denom);if(b>best)best=b;count++}}
 B.push([H0,best]);}if(count!==1326600)throw Error("count "+count);
 let tasks=[[1,55,1423416,1308615,482],[2,105,3428607,1679077,483],[3,150,6070148,2115430,484],[4,195,9828598,2681610,485],[5,235,14456932,3327553,486],[6,275,20728010,4148014,487],[7,315,29200443,5193709,488],[8,350,39002127,6345059,488],[9,385,51716664,7776249,489],[10,415,65572028,9279967,490],[11,450,86141778,11437111,490]];
 for(let [p,t,c,A,tar] of tasks){let G=6400n,M=M3(BigInt(t),1000n,G),C=BigInt(c),target=S*BigInt(A)/1000000n,ct=0,depth=0,ratio=0;
 function rec(l,h,d){ct++;let K1=4n*S+12n*pw(rUp(1,h,G),2),v=M(h)+ce(C*K1,100000000n)-C*S*l*l/(100000000n*G*G);if(v<=target){depth=Math.max(depth,d);return;}if(h-l<=1n)throw Error("dual");let z=(l+h)/2n;rec(l,z,d+1);rec(z,h,d+1)}
 for(let l=0n;l<4n*G;l+=64n)rec(l,l+64n,0);
 for(let [H,b] of B){let z=ce(mul(pw(b,2*p),target)*S,expLo(BigInt(t)*H*H,1000n*1000000n)),cap=S*BigInt(tar)**BigInt(2*p)/1000n**BigInt(2*p);if(z>=cap)throw Error("moment");ratio=Math.max(ratio,Number(z)/Number(cap))}
 console.log({p,ct,depth,ratio});
 }console.log("PASS");