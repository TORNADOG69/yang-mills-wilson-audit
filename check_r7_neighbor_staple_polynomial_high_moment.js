const S=10n**100n,F=[1n];for(let i=1;i<=160;i++)F.push(F[i-1]*BigInt(i));const C=(n,k)=>F[n]/F[k]/F[n-k],ce=(a,b)=>(a+b-1n)/b,mul=(a,b)=>ce(a*b,S),pw=(a,n)=>{let r=S;while(n--)r=mul(a,r);return r};
let R=Array(121).fill(1n);for(let d=2;d<=4;d++)R=R.map((_,j)=>R.slice(0,j+1).reduce((s,r,k)=>s+r*C(j+1,k)*C(j+1,k+1)/BigInt(j+1),0n));
function I(n,k,g){let lo=0n,hi=0n;for(let j=0;j<=21;j++){let m=BigInt(2*j+n),a=S*k**m,b=(2n*g)**m*F[j]*F[j+n];if(j<21){lo+=a/b;hi+=ce(a,b)}else hi+=2n*ce(a,b)}return[lo,hi]}
function rUp(n,k,g){return ce(I(n+1,k,g)[1]*S,I(1,k,g)[0])}
function makeK(m,g){let L=60,G=4n*g*g,den=F[L]*F[L+1]*G**60n,coe=Array.from({length:61},(_,l)=>R[l+m]*(F[L]/F[l])*(F[L+1]/F[l+1]));let tail=ce(2n*S*16n**BigInt(m)*64n**61n,F[61]*F[62]);return h=>{let num=0n;for(let l=0;l<=L;l++)num+=coe[l]*h**BigInt(2*l)*G**BigInt(L-l);let zlo=S;for(let l=1;l<=20;l++)zlo+=S*h**BigInt(2*l)/(G**BigInt(l)*F[l]*F[l+1]);return ce((ce(num*S,den)+tail)*S**4n,zlo**4n)}}
const tasks=[
[1,24,[[1,283078n,10n**12n],[6,286390n,10n**17n]],577n],
[1,26,[[1,132844n,10n**12n],[7,871377n,10n**19n]],580n],
[2,24,[[1,771347n,10n**20n],[14,104912n,10n**33n]],275n],
[2,26,[[1,721374n,10n**21n],[15,748127n,10n**36n]],277n]
];for(let [n,p,terms,tar] of tasks){let G=51200n,fs=terms.map(([m,c,d])=>[makeK(m,G),m,c,d]),T=S*tar**BigInt(p)/1000n**BigInt(p),ct=0,depth=0,max=0;
 function rec(l,h,d){ct++;let v=pw(rUp(n,h,G),p);for(let [K,m,c,e] of fs){let delta=K(h)-S*l**BigInt(2*m)/G**BigInt(2*m);v+=delta>=0n?ce(c*delta,e):c*delta/e}if(v<=T){max=Math.max(max,Number(v)/Number(T));depth=Math.max(depth,d);return;}if(h-l<=1n)throw Error(`dual fail n${n},p${p},h${h},ratio${Number(v)/Number(T)}`);let mid=(l+h)/2n;rec(l,mid,d+1);rec(mid,h,d+1)}
 for(let i=0n;i<4n*G;i+=512n)rec(i,i+512n,0);
 console.log({n,p,tar:String(tar),ct,depth,max});}
console.log("PASS");