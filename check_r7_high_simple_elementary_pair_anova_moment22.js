console.log(JSON.stringify((function(){
const H={"8":{"0:3":8448,"0:4":4800},"10":{"0:4":78336,"0:5":66816,"0:6":8832},"12":{"0:6":935360,"0:7":229632,"0:8":9216,"0:5":813312,"0:4":6720},"14":{"0:7":13159680,"0:8":4555008,"0:9":321024,"0:6":9123072,"0:5":181248,"0:10":2304},"16":{"0:8":185811840,"0:9":79524096,"0:10":8200704,"0:7":110466048,"0:11":127488,"0:6":3782016},"18":{"0:9":2627483904,"0:10":1310906112,"0:8":1406238720,"0:11":179966976,"0:12":5477376,"0:7":69631488,"0:13":13824,"0:6":58880}};
const U=10n**24n,B=1000000n,RHO=658048n,RR=2402n,RD=10000n;
const ceil=(n,d)=>(n+d-1n)/d;const rt=x=>{if(x<0n)throw Error("negative");if(x<2n)return x;let a=1n<<BigInt(Math.ceil(x.toString(2).length/2));for(;;){let b=(a+x/a)>>1n;if(b>=a)return a*a===x?a:a+1n;a=b}}
const pw=(a,n)=>a**BigInt(n);const mul=(a,b)=>ceil(a*b,U),sqrt=x=>rt(x*U);
const rat=(n,d)=>ceil(U*BigInt(n),BigInt(d));const kinetic=L=>ceil(U*pw(RR,L),pw(RD,L));
const etaQ=rat(258,100000),etaG=rat(1522,1000),Vsame=rat(4621,1000),eta1=mul(8n*etaG+6n*Vsame,kinetic(8)),eta2=16n*kinetic(8);
const etaP=mul(etaG,kinetic(4));const oneP=etaP; // dominates any singleton projection op by contraction
const rho2=RHO*RHO, den=B*B;
function h(k,j,newMoment=false){
let mm=k-j;if(newMoment&&mm<=11&&(j===0||(j===1&&k>=4)||(j===2&&k>=6))){let p=597000n**2n,bin=j===0?1n:j===1?BigInt(k):BigInt(k*(k-1)/2);return ceil(4n*U*bin*pw(p,k-j)*pw(den-p,j),pw(den,k))}
let best=0n;for(let z=0;z<=j;z++){if(z>k)continue;let jj=j-z,kk=k-z,bin=jj===0?1n:jj===1?BigInt(kk):BigInt(kk*(kk-1)/2),v=ceil(4n*U*bin*pw(rho2,k-j)*pw(den-rho2,jj),pw(den,kk));if(v>best)best=v}
return best}
let out={};
for(let [L,hist]of Object.entries(H)){let nq=0n,np=0n,hs=[0n,0n,0n],N=0;for(let [key,n]of Object.entries(hist)){let k=+key.split(":")[1];let vv=[h(k,0,true),h(k,1,true),h(k,2,true)];let a=sqrt(mul(etaQ,vv[0]))+sqrt(mul(eta1,vv[1]))+sqrt(mul(eta2,vv[2]));nq+=BigInt(n)*mul(mul(a,a),kinetic(+L));let b=mul(etaP,vv[0]+vv[1]);np+=BigInt(n)*mul(b,kinetic(+L));for(let j=0;j<3;j++)hs[j]+=BigInt(n)*mul(vv[j],kinetic(+L));N+=n}
out[L]={N,Q44:Number(nq)/Number(U),P4:Number(np)/Number(U),weightedH:hs.map(x=>Number(x)/Number(U)),Q44ceil12:String(ceil(nq,U/(10n**12n))),P4ceil12:String(ceil(np,U/(10n**12n)))}
}return {eta1:Number(eta1)/Number(U),eta2:Number(eta2)/Number(U),out}})()))