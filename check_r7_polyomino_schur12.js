// Exact translation-canonical polyomino count and containment row bound.
const row=(1n<<16n)-1n,col=Array.from({length:16},(_,i)=>1n<<BigInt(16*i)).reduce((a,b)=>a|b,0n);
const pc=x=>{let n=0;while(x){x&=x-1n;n++}return n},pw=(x,n)=>x**BigInt(n);
const tab=[null],wanted=[0,1,2,6,19,63,216,760,2725,9910,36446,135268,505861];
let S=new Set([1n]);for(let n=1;n<=12;n++){
 if(S.size!==wanted[n])throw Error('fixed count '+n+':'+S.size);
 const bins=new Map();let next=new Set();
 for(const x of S){
  let p=4*n-2*(pc(x&(x<<1n))+pc(x&(x<<16n)));bins.set(p,(bins.get(p)||0)+n);
  if(n<12){let a=x<<17n,b=((a<<1n)|(a>>1n)|(a<<16n)|(a>>16n))&~a;while(b){let z=b&-b,y=a|z;b-=z;if(!(y&row))y>>=16n;if(!(y&col))y>>=1n;next.add(y)}}}
 tab[n]=bins;console.log(n,S.size,JSON.stringify([...bins.entries()].sort((a,b)=>a[0]-b[0])));S=next;
}
const N=[null],minP=[null];let sum=0n;for(let n=1;n<=12;n++){N[n]=0n;minP[n]=Math.min(...tab[n].keys());for(let [p,count] of tab[n])N[n]+=BigInt(count)*pw(127n,p)*pw(250n,26-p);sum+=N[n];}
const choose=(n,k)=>{let v=1n;for(let j=1;j<=k;j++)v=v*BigInt(n-j+1)/BigInt(j);return v};
const C=(s,n)=>{if(n<s)return choose(s-1,n-1);let v=1n;for(let j=s;j<n;j++)v*=BigInt(2*j+2);return v};
const den=pw(250n,40);if(sum>=4n*pw(250n,26))throw Error('total h²');
let zMax=0n;for(let s=1;s<=12;s++){let z=0n;for(let n=1;n<=12;n++){let p=minP[n],c=C(s,n)*pw(127n,p)*pw(250n,26-p);if(c>N[n])c=N[n];let d=Math.abs(s-n);z+=(127n**2n*N[n]+(250n**2n-127n**2n)*c)*pw(127n,d)*pw(250n,12-d);}if(5n*z>=2n*den)throw Error('row '+s);if(z>zMax)zMax=z;}
console.log('PASS all 12 exact Schur rows <2/5; total squared h norm<4; max diagnostic',Number(zMax)/Number(den));

