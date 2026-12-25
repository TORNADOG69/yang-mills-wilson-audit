
const Q=10n**60n,ce=(a,b)=>(a+b-1n)/b,mul=(a,b)=>ce(a*b,Q),min=(a,b)=>a<b?a:b,max=(a,b)=>a>b?a:b;
function pow(a,n){let z=Q;for(let i=0;i<n;i++)z=mul(z,a);return z}
const fact=[1n];for(let i=1;i<=160;i++)fact.push(fact[i-1]*BigInt(i));
function I(beta,n){let lo=0n,hi=0n;for(let k=0;k<=40;k++){let p=2*k+n,d=2n**BigInt(p)*fact[k]*fact[k+n],a=Q*BigInt(beta)**BigInt(p);lo+=a/d;hi+=ce(a,d)}let k=41,p=2*k+n,d=2n**BigInt(p)*fact[k]*fact[k+n],a=Q*BigInt(beta)**BigInt(p);hi+=ce(2n*a,d);return [lo,hi]}
function rr(beta,n){if(n===0)return Q;let [l,h]=I(beta,n+1),[a,b]=I(beta,1);return ce(h*Q,a)}
function rootCe(x,k){if(x<2n)return x;let h=1n;while(h**BigInt(k)<x)h*=2n;let l=h/2n;while(h-l>1n){let m=(h+l)/2n;if(m**BigInt(k)>=x)h=m;else l=m;}return h}
const rr1=Array.from({length:13},(_,n)=>rr(1,n)),r24=rr(4,2),r22=rr(2,2),r1hi=rr1[1];
function tailWeight(l){let n=13,r=ce(Q,2n**BigInt(n)*fact[n+1]);return 2n*BigInt((n+1)**2)*pow(r,2*l)}
let W=new Map();function w(l,t,p,cyc,k,skip1=false){let key=[l,t,p,cyc?1:0,k??0,skip1?1:0].join(",");if(W.has(key))return W.get(key);let a=tailWeight(l);for(let n=p?(skip1?3:1):2;n<=12;n+=2){let d=BigInt(n+1),f;if(cyc&&n===1)f=Q+3n*pow(r24,k);else if(t===2)f=d*d*Q;else {let er=t===3?6:4;f=d*rootCe(d*Q**BigInt(er),er)}a+=mul(f,pow(rr1[n],2*l))}W.set(key,a);return a}


let v=(x,y,z)=>((x+3)%3)+3*((y+3)%3)+9*((z+3)%3),coords=i=>[i%3,((i/3)|0)%3,(i/9)|0];
function step(i,k,d){let p=coords(i);p[k]+=d;return v(...p)}
function profile(d,triple=false){let m=new Map();for(let y=0;y<3;y++)for(let z=0;z<3;z++){let start=v(0,y,z);let second=step(start,0,1);function dfs(i,seen,n,prof,wy,wz){
 if(n===d){if(i!==start||prof.length!==3)return;let py=((wy/3)%2+2)%2,pz=((wz/3)%2+2)%2;if(py!==pz)throw Error('odd parity');if(!!py!==triple)return;let key=prof.join(',');m.set(key,(m.get(key)||0)+1);return}
 if(i===start)return;
 for(let k=0;k<3;k++)for(let sign of (k===0?[1]:[1,-1])){if(k===0&&prof.length===3)continue;let j=step(i,k,sign);if(j===start&&n!==d-1)continue;if(j!==start&&(seen>>j)&1)continue;dfs(j,seen|1<<j,n+1,k===0?[...prof,(i/3)|0]:prof,wy+(k===1?sign:0),wz+(k===2?sign:0))}
 }
 dfs(second,(1<<start)|(1<<second),1,[(start/3)|0],0,0);
}return [...m].map(([s,k])=>[s.split(',').map(Number),k])}
function hist(A,B){let H={};for(let [a,ma] of A)for(let [b,mb] of B){let d=[0,0,0];for(let i=0;i<3;i++){let r=a[i],s=b[i];let k=+(r%3!==s%3)+ +((r/3|0)!==(s/3|0));d[k]++}let k=d.join(',');H[k]=(H[k]||0)+ma*mb;}return H}

const P=[3,5,7,9].map(d=>profile(d)),T=profile(9,true),cnt=a=>a.reduce((s,x)=>s+x[1],0);
console.log(P.map(a=>({count:cnt(a),profile:a.length})));console.log({triple:cnt(T),profile:T.length});
let D={};for(let i=0;i<4;i++)D[[i,3]]=hist(P[i],P[3]);D["T,T"]=hist(T,T);console.log(D);

const pp=s=>BigInt(s)*10n**48n,p12=a=>String(ce(a*10n**12n,Q)),gs=[pp(1016547002891),pp(300378360200),pp(114794280310)];
let rlo=I(1,2)[0]*Q/I(1,1)[1],rl6=Q;for(let j=0;j<6;j++)rl6=rl6*rlo/Q;let L2=Q+36n*rl6,L3=Q;for(let j=0;j<3;j++)L3=L3*L2/Q;
let d=[3,5,7,9],res={};for(let [ij,h] of Object.entries(D)){let [i,j]=ij.split(',').map(Number),isT=ij==="T,T";let sum=0n;for(let [k,num] of Object.entries(h)){let z=k.split(',').map(Number),cv=Q;for(let a=0;a<3;a++)cv=mul(cv,pow(gs[a],z[a]));cv=ce(cv*Q,L3);let diag=(ij==="3,3"||isT)&&k==="3,0,0"?BigInt(isT?cnt(T):cnt(P[3])):0n;if(diag>BigInt(num))throw Error('diag');sum+=(BigInt(num)-diag)*pow(cv,2)+diag*pow(pp(1001191174551),2)}res[ij]=p12(BigInt(isT?1:3)*mul(pow(rr1[1],isT?18:d[i]+d[j]),sum));}
console.log(JSON.stringify(res));
