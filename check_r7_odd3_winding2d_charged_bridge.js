
const Q=10n**60n,ce=(a,b)=>(a+b-1n)/b,mul=(a,b)=>ce(a*b,Q),min=(a,b)=>a<b?a:b,max=(a,b)=>a>b?a:b;
function pow(a,n){let z=Q;for(let i=0;i<n;i++)z=mul(z,a);return z}
const fact=[1n];for(let i=1;i<=160;i++)fact.push(fact[i-1]*BigInt(i));
function I(beta,n){let lo=0n,hi=0n;for(let k=0;k<=40;k++){let p=2*k+n,d=2n**BigInt(p)*fact[k]*fact[k+n],a=Q*BigInt(beta)**BigInt(p);lo+=a/d;hi+=ce(a,d)}let k=41,p=2*k+n,d=2n**BigInt(p)*fact[k]*fact[k+n],a=Q*BigInt(beta)**BigInt(p);hi+=ce(2n*a,d);return [lo,hi]}
function rr(beta,n){if(n===0)return Q;let [l,h]=I(beta,n+1),[a,b]=I(beta,1);return ce(h*Q,a)}
function rootCe(x,k){if(x<2n)return x;let h=1n;while(h**BigInt(k)<x)h*=2n;let l=h/2n;while(h-l>1n){let m=(h+l)/2n;if(m**BigInt(k)>=x)h=m;else l=m;}return h}
const rr1=Array.from({length:13},(_,n)=>rr(1,n)),r24=rr(4,2),r22=rr(2,2),r1hi=rr1[1];
function tailWeight(l){let n=13,r=ce(Q,2n**BigInt(n)*fact[n+1]);return 2n*BigInt((n+1)**2)*pow(r,2*l)}
let W=new Map();function w(l,t,p,cyc,k,skip1=false){let key=[l,t,p,cyc?1:0,k??0,skip1?1:0].join(",");if(W.has(key))return W.get(key);let a=tailWeight(l);for(let n=p?(skip1?3:1):2;n<=12;n+=2){let d=BigInt(n+1),f;if(cyc&&n===1)f=Q+3n*pow(r24,k);else if(t===2)f=d*d*Q;else {let er=t===3?6:4;f=d*rootCe(d*Q**BigInt(er),er)}a+=mul(f,pow(rr1[n],2*l))}W.set(key,a);return a}
const E=[],V=9;let v=(x,y)=>(x+3)%3+3*((y+3)%3);for(let y=0;y<3;y++)for(let x=0;x<3;x++){E.push([v(x,y),v(x+1,y),(x===2?1:0)]);E.push([v(x,y),v(x,y+1),(y===2?2:0)])}
const pathsData=new Array(1<<18),par=[];let valid=0;
for(let P=0;P<1<<18;P++){let d=0,ch=0;for(let e=0;e<18;e++)if(P>>e&1){d^=(1<<E[e][0])^(1<<E[e][1]);ch^=E[e][2]}if(d===0)par.push([P,ch])}
function getPathData(S){let ds=new Uint8Array(9),inc=Array.from({length:9},()=>[]);for(let e=0;e<18;e++)if(S>>e&1){let [a,b]=E[e];ds[a]++;ds[b]++;inc[a].push(e);inc[b].push(e)}if(ds.includes(1))return null;
 let seen=0,paths=[];
 for(let a=0;a<9;a++)if(ds[a]>2)for(let e of inc[a])if(!(seen>>e&1)){let m=0,l=0,z=a,w=e;for(;;){seen|=1<<w;m|=1<<w;l++;let [u,t]=E[w];z=u===z?t:u;if(ds[z]!==2)break;w=inc[z][0]===w?inc[z][1]:inc[z][0];}paths.push([m,l,z===a?2:Math.max(ds[a],ds[z])===3?3:4,false])}
 for(let e=0;e<18;e++)if((S>>e&1)&&!(seen>>e&1)){let m=0,l=0,a=E[e][0],z=a,w=e;for(;;){seen|=1<<w;m|=1<<w;l++;let [u,t]=E[w];z=u===z?t:u;if(z===a)break;w=inc[z][0]===w?inc[z][1]:inc[z][0];}
 let k=l===3?3:1;if(l===3){let q=-1;for(let a=0;a<18;a++)if(m>>a&1){if(q<0)q=a%2;else if(q!==a%2)throw Error("triangle not collinear")}}paths.push([m,l,2,true,k])}
 if(seen!==S)throw Error("support coverage");return paths
}
for(let s=0;s<1<<18;s++){let d=getPathData(s);if(d){pathsData[s]=d;valid++}}
let ans=[0n,0n,0n,0n],high=[0n,0n,0n,0n],count=0;
for(let [P,ch] of par){let rest=((1<<18)-1)^P;for(let R=rest;;R=(R-1)&rest){let S=P|R,d=pathsData[S];if(d){let vv=Q;for(let [m,l,t,c,k] of d){if((P&m)!==0&&(P&m)!==m)throw Error("path parity");vv=mul(vv,w(l,t,(P&m)?1:0,c&&d.length===1,k))}ans[ch]+=vv;if(ch===1||ch===2){if(d.length===1&&d[0][3]&&d[0][1]===3&&P===S)high[ch]+=w(3,2,1,true,3,true);else high[ch]+=vv}count++}if(R===0)break}}
if(valid!==30550||par.length!==1024||count!==738645)throw Error("geometry");ans[0]-=Q;
let [a,b]=I(1,1),[c,d]=I(2,1),ratio=ce(d*Q*Q,4n*a*a); // c0(2)/c0(1)^2
let s2=Q;for(let n=1;n<=12;n++)s2+=pow(rr(2,n),9);
// At β=2 r_n≤1/(n+1)! for every n; n≥13 tail bounded by twice first.
s2+=2n*pow(ce(Q,fact[14]),9);let D2=mul(pow(ratio,9),s2); // drop denominator sum r_n(1)^9≥1
let q=ans.map(a=>mul(a,D2)),op=q.map(a=>rootCe(a*Q,2));
let opx=max(op[1],op[2]),qx=max(q[1],q[2]),opd=op[3],qd=q[3],rop=op[0];
let hiE=mul(max(high[1],high[2]),D2),hiOp=rootCe(hiE*Q,2);
let diag=Q,co=0n;for(let n=1;n<=12;n++)diag+=pow(rr1[n],9);
let r13=ce(Q,2n**13n*fact[14]);diag+=2n*pow(r13,9);
for(let n=0;n<12;n++)co+=mul(pow(rr1[n],6),pow(rr1[n+1],3))+mul(pow(rr1[n],3),pow(rr1[n+1],6));
let r12fac=ce(Q,2n**12n*fact[13]);co+=4n*mul(pow(r12fac,3),pow(r13,3));
let leadOp=mul(pow(r1hi,3),diag+2n*co);opx=min(opx,leadOp+hiOp);
let bVac=mul(pow(r1hi,3),pow(diag,2)+2n*pow(co,2))+mul(hiOp,diag);
let t0=pow(rootCe(bVac*Q,2)+2n*mul(rootCe(opx*Q,2),rop),2);
let tx=mul(opx,bVac)+4n*mul(rop,qx);
let adjacent=t0+tx+4n*mul(opd,qx)+4n*mul(opx,qd);
let rl=I(1,2)[0]*Q/I(1,1)[1],rl6=Q;for(let j=0;j<6;j++)rl6=rl6*rl/Q;
let L2=Q+9n*4n*rl6,LL=Q;for(let j=0;j<3;j++)LL=LL*L2/Q;adjacent=ce(adjacent*Q,LL);
let rlo=I(1,2)[0]*Q/I(1,1)[1],zlo=Q;for(let j=0;j<6;j++)zlo=zlo*rlo/Q;let L0=Q+81n*4n*zlo;
let off=3n*72n*mul(pow(r1hi,6),pow(adjacent,2));
let p12=a=>String(ce(a*10n**12n,Q));
console.log(JSON.stringify({valid,par:par.length,count,pin:ans.map(p12),D2:p12(D2),HS2:q.map(p12),op:op.map(p12),hiE:p12(hiE),hiOp:p12(hiOp),diag2D:p12(diag),co2D:p12(co),leadOp:p12(leadOp),chargedOp:p12(opx),bVac:p12(bVac),neutralMixed:p12(t0),chargedMixed:p12(tx),adjacent:p12(adjacent),D3off:p12(off),L0lo:String(L0*10n**12n/Q)}));
