console.log(JSON.stringify((function(){
const U=10n**15n,D=1000n,N=2000;const ceil=(n,d)=>(n+d-1n)/d;const mullo=(a,b)=>a*b/U, mulhi=(a,b)=>ceil(a*b,U);
const fact=[1n];for(let i=1;i<60;i++)fact.push(fact[i-1]*BigInt(i));const pw=(x,n)=>x**BigInt(n);
function F(x,n){let lo=0n,hi=0n;for(let m=0;m<=20;m++){let num=U*pw(x,2*m),den=pw(D,2*m)*fact[m]*fact[m+n+1];lo+=num/den;hi+=ceil(num,den)}let m=21,num=U*pw(x,2*m),den=pw(D,2*m)*fact[m]*fact[m+n+1]; // tail ratio <=4/(22*23)<1/100
hi+=ceil(100n*num,99n*den);return [lo,hi]}
function ratioL(a,b,n,Fa,Fb){return U*pw(a,n)*Fa[0]/(pw(D,n)*Fb[1])}
function ratioH(a,b,n,Fa,Fb){return ceil(U*pw(b,n)*Fa[1],pw(D,n)*Fb[0])}
function interval(x,y){let A=[],B=[];for(let n=0;n<=4;n++){A.push(F(x,n));B.push(F(y,n))}return [1,2,3,4].map(n=>[ratioL(x,y,n,A[n],B[0]),ratioH(x,y,n,B[n],A[0])])}
const cap=305n*U/100n;let minDet=[null,null],maxDiag=[0n,0n,0n,0n,0n],fail=[];
const abs=x=>x<0n?-x:x, max=(a,b)=>a>b?a:b;
for(let i=0;i<N;i++){
let R=interval(BigInt(i),BigInt(i+1)),[r1,r2,r3,r4]=R;
let m1=r1,m2=[(U+3n*r2[0])/4n,ceil(U+3n*r2[1],4n)],m3=[(r3[0]+r1[0])/2n,ceil(r3[1]+r1[1],2n)],m4=[(5n*r4[0]+12n*m2[0]-U)/16n,ceil(5n*r4[1]+12n*m2[1]-U,16n)];
let A=ceil(64n*(m4[1]-mullo(m2[0],m2[0])),3n), B=8n*(m2[1]-mullo(m1[0],m1[0])),C=max(abs(m3[0]-mulhi(m1[1],m2[1])),abs(m3[1]-mullo(m1[0],m2[0])));let det=3n*(cap-A)*(cap-B)-512n*C*C;
let a=ceil(32n*(m2[1]-m4[0]),3n), b=ceil(8n*(U-m2[0]),3n),c=max(abs(m1[0]-m3[1]),abs(m1[1]-m3[0]));let det2=9n*(cap-a)*(cap-b)-256n*c*c;
let d=ceil(32n*(U-2n*m2[0]+m4[1]),15n);
if(A>cap||B>cap||det<0n||a>cap||b>cap||det2<0n||d>cap)fail.push(i);
for(let j=0;j<5;j++)maxDiag[j]=max(maxDiag[j],[A,B,a,b,d][j]);minDet[0]=minDet[0]===null?det:det<minDet[0]?det:minDet[0];minDet[1]=minDet[1]===null?det2:det2<minDet[1]?det2:minDet[1]
}return {fail:fail.length,sample:fail.slice(0,10),maxDiag:maxDiag.map(x=>String(x)),minDet:minDet.map(x=>String(x)),variance:Number(cap)/Number(U)*(1+.4804**2)**2}})()))