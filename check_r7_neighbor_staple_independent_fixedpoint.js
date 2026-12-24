// Independent fixed-point audit of Wilson radial neighbor self-consistency.
// All outward decisions are integer, with positive-series tails.
const S=10n**80n,F=[1n];for(let i=1;i<=130;i++)F.push(F[i-1]*BigInt(i));
const C=(n,k)=>F[n]/F[k]/F[n-k],ce=(a,b)=>(a+b-1n)/b,mul=(a,b)=>ce(a*b,S),pw=(a,n)=>{let r=S;while(n--)r=mul(a,r);return r};
let R=Array(121).fill(1n);for(let d=2;d<=4;d++)R=R.map((_,j)=>R.slice(0,j+1).reduce((s,r,k)=>s+r*C(j+1,k)*C(j+1,k+1)/BigInt(j+1),0n));
function expLo(a,b){let r=S,z=S;for(let j=1n;j<=55n;j++){r=r*a/(b*j);z+=r}return z}
function I(n,k,g){let lo=0n,hi=0n;for(let j=0;j<=21;j++){let m=BigInt(2*j+n),a=S*k**m,b=(2n*g)**m*F[j]*F[j+n];if(j<21){lo+=a/b;hi+=ce(a,b)}else hi+=2n*ce(a,b)}return[lo,hi]}
function rUp(n,k,g){return ce(I(n+1,k,g)[1]*S,I(1,k,g)[0])}
function makeM(a,b,g){let K=60,G=4n*g*g,den=F[K]*F[K+1]*F[K]*b**60n*G**60n,ms=Array.from({length:61},(_,m)=>a**BigInt(m)*b**BigInt(K-m)*(F[K]/F[m])),coe=[];
for(let l=0;l<=K;l++){let z=0n;for(let m=0;m<=K;m++)z+=ms[m]*R[l+m];coe[l]=z*(F[K]/F[l])*(F[K+1]/F[l+1]);}
let tail=3n**16n*(ce(2n*S*64n**61n,F[61]*F[62])+ce(2n*S*(16n*a)**61n,b**61n*F[61]));
return h=>{let num=0n;for(let l=0;l<=K;l++)num+=coe[l]*h**BigInt(2*l)*G**BigInt(K-l);let zlo=S;for(let l=1;l<=20;l++)zlo+=S*h**BigInt(2*l)/(G**BigInt(l)*F[l]*F[l+1]);return ce((ce(num*S,den)+tail)*S**4n,zlo**4n);}
}
for(let [n,a,b,A,B,target,ratioCap] of [[1,500n,1000n,112n,17n,588n,912n],[2,975n,1000n,42500n,11n,282n,881n]]){
 let G=100n,M=makeM(a,b,G),max=0;
 for(let i=0n;i<400n;i++){let h=i+1n,mh=M(h),up=A*S+B*expLo(a*i*i,b*G*G)/100n;if(mh>up)throw Error("affine");
 let mg=ce(A*S*100n,100n-B),rr=pw(rUp(n,h,G),22),moment=ce(mul(mg,rr)*S,expLo(a*i*i,b*G*G));
 if(moment*1000n**23n>=ratioCap*target**22n*S)throw Error("moment");max=Math.max(max,Number(moment)/Number(S));}
 if(!(ratioCap*target**22n<1000n*(n===1?586n:281n)**22n))throw Error("constant");
 console.log({affine:n,max,effective:max**(1/22)});
}
for(let [n,terms,tar] of [[1,[[37n,100n,353n,1000000000n]],576n],[2,[[5n,100n,11036n,10n**16n],[1n,1n,999n,10n**20n]],275n]]){
 let G=6400n,fs=terms.map(([t,b,c,d])=>[makeM(t,b,G),t,b,c,d]),T=S*tar**22n/1000n**22n,ct=0,depth=0,max=0;
 function rec(l,h,d){ct++;let v=pw(rUp(n,h,G),22);for(let [M,a,b,c,e] of fs){let delta=M(h)-expLo(a*l*l,b*G*G);v+=delta>=0n?ce(c*delta,e):(c*delta/e)}if(v<=T){max=Math.max(max,Number(v)/Number(T));depth=Math.max(depth,d);return;}if(h-l<=1n)throw Error("dual interval");let m=(l+h)/2n;rec(l,m,d+1);rec(m,h,d+1)}
 for(let i=0n;i<25600n;i+=64n)rec(i,i+64n,0);
 console.log({dual:n,ct,depth,max});
}
console.log("PASS");