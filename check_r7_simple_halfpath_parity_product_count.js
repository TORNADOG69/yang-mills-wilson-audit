console.log(JSON.stringify((function(K){
const L=2*K,co=v=>[v&3,(v>>2)&3,(v>>4)&3],id=c=>c[0]+4*c[1]+16*c[2],adj=Array.from({length:64},(_,v)=>Array.from({length:6},(_,d)=>{let c=co(v);c[d>>1]=(c[d>>1]+(d&1?-1:1)+4)%4;return id(c)}));
const parity=v=>co(v).reduce((s,x)=>s+x,0)&1,types=new Map;for(let v=1;v<64;v++)if(parity(v)===(K&1)){let key=co(v).map(x=>Math.min(x,4-x)).sort().join(",");let a=types.get(key);if(!a)types.set(key,[v,1]);else a[1]++}let reps=new Map([...types.values()]);
let idx=new Uint8Array(64),n0=0,n1=0;for(let v=0;v<64;v++)idx[v]=parity(v)?n1++:n0++;if(n0!==32||n1!==32)throw Error("parity count");
let P=new Uint16Array(1024),sz=33;for(let a=0;a<32;a++)for(let b=a+1;b<32;b++){P[a*32+b]=P[b*32+a]=sz++}if(sz!==529)throw Error("pair size");const Q=529,QS=Q*Q,degree=Uint8Array.from({length:Q},(_,i)=>i===0?0:i<33?1:2),basisDegree=new Uint8Array(QS);for(let e=0;e<Q;e++)for(let o=0;o<Q;o++)basisDegree[e*Q+o]=3*degree[e]+degree[o];
let groups=new Map(),vis=new Uint8Array(64),path=new Uint8Array(K+1),ds=[0,0,0],npaths=0,nkept=0;vis[0]=1;
let ee=new Uint8Array(K),oo=new Uint8Array(K),el=new Uint16Array(100),ol=new Uint16Array(100);
function rec(v,t){if(t===K){npaths++;if(!reps.has(v))return;nkept++;let par=0;for(let j=0;j<3;j++)if(ds[j]&4)par|=1<<j;let key=v*8+par,g=groups.get(key);if(!g)groups.set(key,g={N:0,H:new Uint32Array(QS)});g.N++;
 let ne=0,no=0;for(let j=1;j<K;j++){let x=path[j];if(parity(x))oo[no++]=idx[x];else ee[ne++]=idx[x]}
 let a=1,b=1;el[0]=ol[0]=0;for(let i=0;i<ne;i++){el[a++]=1+ee[i];for(let j=i+1;j<ne;j++)el[a++]=P[ee[i]*32+ee[j]]}for(let i=0;i<no;i++){ol[b++]=1+oo[i];for(let j=i+1;j<no;j++)ol[b++]=P[oo[i]*32+oo[j]]}
 for(let i=0;i<a;i++){let z=el[i]*Q;for(let j=0;j<b;j++)g.H[z+ol[j]]++}return}
 for(let d=0;d<6;d++){let u=adj[v][d];if(vis[u])continue;let a=d>>1,b=d&1;vis[u]=1;path[t+1]=u;ds[a]+=b?-1:1;rec(u,t+1);ds[a]-=b?-1:1;vis[u]=0}}
rec(0,0);let ne=Math.floor((K-1)/2),no=(K-1)-ne,C2=x=>x*(x-1)/2;for(let g of groups.values()){let s=Array(9).fill(0);for(let i=0;i<QS;i++)s[basisDegree[i]]+=g.H[i];let e=[1,ne,C2(ne)],o=[1,no,C2(no)];for(let i=0;i<3;i++)for(let j=0;j<3;j++)if(s[3*i+j]!==g.N*e[i]*o[j])throw Error("factorial invariant")}
function gcd(a,b){return b?gcd(b,a%b):a}let den=1n;for(let a=1;a<=Math.max(K-1,ne,no);a++){let z=BigInt(a*(a+1));den=den/gcd(den,z)*z}let DEN=den*den;function poly(a){if(a===0)return[den,0n,0n];let z=den/BigInt(a*(a+1));return[den,-2n*BigInt(a)*z,2n*z]}
let pe=Array.from({length:ne+1},(_,a)=>poly(a)),po=Array.from({length:no+1},(_,a)=>poly(a)),sum=Array(4).fill(0n),old=Array(4).fill(0n),detail=[];
for(let [v,mult]of reps){let aSum=Array(4).fill(0n),oldSum=Array(4).fill(0n),ng=0;for(let p=0;p<8;p++){let A=groups.get(v*8+p);if(!A)continue;ng++;for(let r=p;r<8;r++){let B=groups.get(v*8+r);if(!B)continue;let m=Array(9).fill(0);for(let i=0;i<QS;i++)m[basisDegree[i]]+=A.H[i]*B.H[i];if(m.some(x=>!Number.isSafeInteger(x)))throw Error("unsafe moment");let M=m.map(BigInt),best=M[0]*DEN,bestOld=best,M1=M[3]+M[1],M2=M[6]+M[4]+M[2];for(let a=1;a<=K-1;a++){let z=DEN/BigInt(a*(a+1)),x=M[0]*DEN-2n*BigInt(a)*z*M1+2n*z*M2;if(x<0n)throw Error("negative quadratic");if(x<bestOld)bestOld=x}best=bestOld;
for(let e of pe)for(let o of po){let x=0n;for(let i=0;i<3;i++)for(let j=0;j<3;j++)x+=e[i]*o[j]*M[3*i+j];if(x<0n)throw Error("negative product");if(x<best)best=x}
let w=(p^r).toString(2).replace(/0/g,"").length,scale=p===r?1n:2n;aSum[w]+=scale*best;oldSum[w]+=scale*bestOld}}
for(let j=0;j<4;j++){sum[j]+=BigInt(mult)*aSum[j];old[j]+=BigInt(mult)*oldSum[j]}detail.push({v,mult,ng,sum:aSum.map(String),old:oldSum.map(String)});console.log(["endpoint",v,ng,aSum.map(String)])}
let report=sum.map((x,k)=>{let d=DEN*BigInt(2*L)*BigInt([1,3,3,1][k]);return {weight:k,perCharge:String((64n*x+d-1n)/d),oldPerCharge:String((64n*old[k]+d-1n)/d)}});return {K,L,npaths,nkept,groups:groups.size,den:String(DEN),detail,report}
})(11)));