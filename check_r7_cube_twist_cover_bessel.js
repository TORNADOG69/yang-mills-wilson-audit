// Exact rational upper bounds for full nonbranching cube odd/even parity ratios.
// SU2 normalized Bessel coefficients r_j=I_{2j+1}/I1, beta rational.
// BigInt fixed-point Q=10^30; directed rounding and analytic factorial tails.
const Q=10n**30n;const fac=n=>{let p=1n;for(let i=2;i<=n;i++)p*=BigInt(i);return p},ceil=(a,b)=>(a+b-1n)/b;
function IBounds(n,a,b){let l=0n,u=0n;for(let k=0;k<=18;k++){let x=Q*a**BigInt(n+2*k),y=(2n*b)**BigInt(n+2*k)*fac(k)*fac(n+k);l+=x/y;u+=ceil(x,y)}let x=2n*Q*a**BigInt(n+38),y=(2n*b)**BigInt(n+38)*fac(19)*fac(n+19);u+=ceil(x,y);return[l,u]}
function ratio(a,b){let [I1L,I1U]=IBounds(1,a,b);let Dl=Q,Du=Q,Z2L=Q,Z2U=Q,Z4L=Q,Z4U=Q;for(let n=2;n<=20;n++){let [l,u]=IBounds(n,a,b),rL=l*Q/I1U,rU=ceil(u*Q,I1L);let n2=BigInt(n*n);Dl+=n2*rL**6n/Q**5n;Du+=ceil(n2*rU**6n,Q**5n);Z2L+=n2*rL**12n/Q**11n;Z2U+=ceil(n2*rU**12n,Q**11n);Z4L+=rL**12n/Q**11n;Z4U+=ceil(rU**12n,Q**11n)}
// n>=21: r_n <= 2*(5/4)^(n-1)/n!, then n^2 r_n^6 sum <1e-30; higher powers smaller.
Du+=1n;Z2U+=1n;Z4U+=1n;let Z0L=Dl*Dl/Q,Z0U=ceil(Du*Du,Q);let numU=7n*Z0U-6n*Z2L-Z4L,denL=Z0L+6n*Z2L+Z4L;let ratioU=ceil(numU*Q,denL);return ratioU}
for(let [a,b,bound] of [[1n,1n,1345n],[3n,2n,11645n],[5n,2n,120823n]]){let u=ratio(a,b);if(u>=bound*Q/1000000n)throw Error("ratio bound failed");console.log({beta:Number(a)/Number(b),ratioUpperNumerator:u.toString(),denominator:Q.toString(),assertedUpper:Number(bound)/1000000})}

