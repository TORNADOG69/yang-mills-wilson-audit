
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
const allEdges=[],edge=(i,k,d=1)=>3*(d===1?i:step(i,k,-1))+k;
for(let i=0;i<27;i++)for(let k=0;k<3;k++)allEdges.push([i,step(i,k,1)]);
const conf=Array.from({length:81},()=>new Set());for(let i=0;i<27;i++)for(let k=0;k<3;k++)for(let l=k+1;l<3;l++){let P=[edge(i,k),edge(step(i,k,1),l),edge(step(i,l,1),k),edge(i,l)];for(let a of P)for(let b of P)if(a!==b)conf[a].add(b);}
let hist=new Map(),counts={},cnt=0;function maxMask(es){let z=0;for(let m=1;m<1<<es.length;m++){let n=m.toString(2).split("1").length-1;if(n<=z)continue;let ok=true;for(let i=0;i<es.length;i++)if(m>>i&1)for(let j=0;j<i;j++)if((m>>j&1)&&conf[es[i]].has(es[j]))ok=false;if(ok)z=n;}return z;}
for(let start=0;start<27;start++){
 function dfs(i,seen,n,wx,wy,wz,nx,pr,es){
 if(n===9){if(i!==start||wx!==3||nx!==5||wy%6!==0||wz%6!==0)return;
 let bad=pr.findIndex(a=>a.length===3);if(bad<0||pr.filter(a=>a.length===1).length!==2)throw Error("cuts");let key=pr.map(a=>a.length===3?-1:a[0]).join(',');
 hist.set(key,(hist.get(key)||0)+1);let m=maxMask(es);counts[m]=(counts[m]||0)+1;cnt++;return;}
 if(n&&i===start)return;
 if(nx>5||wx+(9-n)<3||wx-(9-n)>3)return;
 for(let k=0;k<3;k++)for(let sign of [1,-1]){
 let j=step(i,k,sign);if(j<start||j===start&&n!==8||j!==start&&(seen>>j)&1)continue;let np=pr;
 if(k===0){np=pr.map(a=>a.slice());np[(sign===1?i:j)%3].push((i/3)|0)}
 dfs(j,seen|1<<j,n+1,wx+(k===0?sign:0),wy+(k===1?sign:0),wz+(k===2?sign:0),nx+(k===0),np,[...es,edge(i,k,sign)])
 }
 }
 dfs(start,1<<start,0,0,0,0,0,[[],[],[]],[]);
}
if(cnt!==1620)throw Error('nonmonotone count '+cnt);console.log(JSON.stringify({cnt,counts,prof:hist.size}));let N=[...hist].map(([k,m])=>[k.split(',').map(Number),m]);
function profile(d,triple=false){let m=new Map();for(let y=0;y<3;y++)for(let z=0;z<3;z++){let start=v(0,y,z);let second=step(start,0,1);function dfs(i,seen,n,prof,wy,wz){
 if(n===d){if(i!==start||prof.length!==3)return;let py=((wy/3)%2+2)%2,pz=((wz/3)%2+2)%2;if(py!==pz)throw Error('odd parity');if(!!py!==triple)return;let key=prof.join(',');m.set(key,(m.get(key)||0)+1);return}
 if(i===start)return;
 for(let k=0;k<3;k++)for(let sign of (k===0?[1]:[1,-1])){if(k===0&&prof.length===3)continue;let j=step(i,k,sign);if(j===start&&n!==d-1)continue;if(j!==start&&(seen>>j)&1)continue;dfs(j,seen|1<<j,n+1,k===0?[...prof,(i/3)|0]:prof,wy+(k===1?sign:0),wz+(k===2?sign:0))}
 }
 dfs(second,(1<<start)|(1<<second),1,[(start/3)|0],0,0);
}return [...m].map(([s,k])=>[s.split(',').map(Number),k])}

const pp=s=>BigInt(s)*10n**48n,p12=a=>String(ce(a*10n**12n,Q)),gs=[pp(1016547002891),pp(300378360200),pp(114794280310)],P=[3,5,7,9].map(d=>profile(d)),d=[3,5,7,9];
let rlo=I(1,2)[0]*Q/I(1,1)[1],rl6=Q;for(let j=0;j<6;j++)rl6=rl6*rlo/Q;let L2=Q+36n*rl6,L3=Q;for(let j=0;j<3;j++)L3=L3*L2/Q;
let Zup=pp(1049250899382),mono2=pp(1001191174551),non2=Q+3n*pow(rr(4,2),4),chi4=2n*Q+3n*(mono2-Q)+5n*pow(rr(4,4),3),g4=rootCe(mul(Zup,chi4)*Q**2n,3),g6=rootCe(4n*mul(Zup,chi4)*Q**2n,3);
let monoNonCap=rootCe(mul(mono2,non2)*Q,2),dist=(a,b)=>+(a%3!==b%3)+ +((a/3|0)!==(b/3|0)),res={};
for(let j=0;j<P.length;j++){let s=0n,H={};for(let [a,m] of N)for(let [b,n] of P[j]){let q=a.findIndex(i=>i<0),u=a.map((i,k)=>k===q?-1:dist(i,b[k])).filter(x=>x>=0).sort(),key=u.join(',');H[key]=(H[key]||0)+m*n;let cv=min(monoNonCap,ce(2n*mul(g4,mul(gs[u[0]],gs[u[1]]))*Q,L3));s+=BigInt(m*n)*pow(cv,2)}res[j]=p12(3n*mul(pow(rr1[1],9+d[j]),s));console.log(JSON.stringify({j,H}));}
let s=0n,H={};for(let [a,m] of N)for(let [b,n] of N){let qa=a.findIndex(i=>i<0),qb=b.findIndex(i=>i<0),u=a.map((i,k)=>k===qa||k===qb?-1:dist(i,b[k])).filter(x=>x>=0).sort(),key=(qa===qb?'S':'D')+u.join(',');H[key]=(H[key]||0)+m*n;let f=qa===qb?mul(g6,mul(gs[u[0]],gs[u[1]])):mul(pow(g4,2),gs[u[0]]),cv=min(non2,ce(4n*f*Q,L3));s+=BigInt(m*n)*pow(cv,2)}
res.self=p12(3n*mul(pow(rr1[1],18),s));
console.log(JSON.stringify({g4:p12(g4),g6:p12(g6),chi4:p12(chi4),non2:p12(non2),monoNonCap:p12(monoNonCap),H,res}));
