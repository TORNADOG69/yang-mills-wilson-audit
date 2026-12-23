// Exact actual doubled cube Haar contraction in unit fundamental matrices.
// Run with Node.js. No external imports. Integers only through local tensors; final contraction BigInt.
// Gauge group SU2, epsilon_{01}=+1. Haar m=0,2,4 integrals denominator6.
// U^dagger_{ij}=(-1)^{i+j} U_{1-j,1-i}.
const eps=(a,b)=>a===b?0:(a===0?1:-1);
const pairings=[[[0,1],[2,3]],[[0,2],[1,3]],[[0,3],[1,2]]];
function h6(row,col){let n=row.length;if(n===0)return 6;if(n&1)return 0;if(n===2)return 3*eps(row[0],row[1])*eps(col[0],col[1]);if(n!==4)throw Error("bad Haar rank");let out=0;for(let pairs of pairings){let val=1;for(let [a,b] of pairs)val*=eps(row[a],row[b])*eps(col[a],col[b]);out+=val;}return out;}
const ev=[0,3,5,6],od=[1,2,4,7],pop=n=>n.toString(2).replace(/0/g,"").length;
function active(v,w,pattern){return pattern==="triangle"?v<3&&w<3:pattern==="square"?((v+w===1)||(v+w===5)||(v+w===3)):false;}
function local(v,pattern){
 let neigh=ev.map((_,i)=>i).filter(i=>i!==v),spokes=od.filter(o=>pop(o^ev[v])===1),occ=[],inc=spokes.map(()=>[]);
 for(let f=0;f<3;f++){let w=neigh[f],common=spokes.filter(o=>pop(o^ev[w])===1).sort((a,b)=>a-b);let oriented=v<w?common:[...common].reverse();for(let r=0;r<2;r++){let a=spokes.indexOf(oriented[0]),b=spokes.indexOf(oriented[1]),idx=2*f+r,odd=active(v,w,pattern)&&r===0;occ.push({a,b,odd,f,r,rev:v>w});inc[a].push({idx,dag:true});inc[b].push({idx,dag:false})}}
 let st=inc.map(ls=>{let tab=new Int16Array(16*16*16);for(let e=0;e<16;e++)for(let k=0;k<16;k++)for(let c=0;c<16;c++){let rs=[[],[]],cs=[[],[]],sg=1;for(let t=0;t<4;t++){let i=(e>>t)&1,j=(k>>t)&1,z=(c>>t)&1;if(ls[t].dag){rs[z].push(1-j);cs[z].push(1-i);if(i^j)sg=-sg;}else{rs[z].push(j);cs[z].push(i)}}tab[(e<<8)|(k<<4)|c]=sg*h6(rs[0],cs[0])*h6(rs[1],cs[1]);}return tab});
 let allowed=[];for(let c=0;c<64;c++){let csp=inc.map(ls=>ls.reduce((a,L,t)=>a|(((c>>L.idx)&1)<<t),0));if(csp.some(x=>pop(x)&1))continue;let sg=1;for(let i=0;i<6;i++)if(occ[i].odd&&(c>>i&1))sg=-sg;allowed.push({csp,sg})}
 let ksp=Array.from({length:64},(_,k)=>inc.map(ls=>ls.reduce((a,L,t)=>a|(((k>>L.idx)&1)<<t),0)));
 let out=new Float64Array(4096);
 for(let x=0;x<4096;x++){
   let eidx=occ.map((o,i)=>{let g=(x>>(4*o.f+2*o.r))&3;let a=g&1,b=(g>>1)&1;return o.rev?[b,a]:[a,b]});
   let esp=inc.map(ls=>ls.reduce((a,L,t)=>a|(eidx[L.idx][L.dag?0:1]<<t),0));let z=0;
   for(let {csp,sg} of allowed){for(let k=0;k<64;k++){let ks=ksp[k];let a=st[0][(esp[0]<<8)|(ks[0]<<4)|csp[0]];if(!a)continue;let b=st[1][(esp[1]<<8)|(ks[1]<<4)|csp[1]];if(!b)continue;let d=st[2][(esp[2]<<8)|(ks[2]<<4)|csp[2]];if(d)z+=sg*a*b*d;}}
   if(!Number.isSafeInteger(z))throw Error("unsafe local");out[x]=z;
 }
 let gcd=(a,b)=>b?gcd(b,a%b):Math.abs(a),g=0;for(let x of out)g=gcd(g,x);for(let i=0;i<out.length;i++){out[i]/=g;if(!Number.isSafeInteger(out[i]))throw Error("unsafe reduce");}return {out,g,allowed:allowed.length,max:Math.max(...out),min:Math.min(...out)};
}
function contract(pattern){let t=ev.map((_,v)=>local(v,pattern));let [A,B,C,D]=t.map(t=>t.out);let sum=0n;
 // A indices 01,02,03; B 01,12,13; C 02,12,23; D 03,13,23
 // contract AB over01, CD over23. 4 open bond indices 02,03,12,13 each dimension16.
 for(let i=0;i<16;i++)for(let j=0;j<16;j++)for(let k=0;k<16;k++)for(let l=0;l<16;l++){let x=0,y=0;for(let m=0;m<16;m++){x+=A[m+16*i+256*j]*B[m+16*k+256*l];y+=C[i+16*k+256*m]*D[j+16*l+256*m];}if(!Number.isSafeInteger(x)||!Number.isSafeInteger(y))throw Error("unsafe contraction");sum+=BigInt(x)*BigInt(y);}
 let num=sum*t.reduce((p,o)=>p*BigInt(o.g),1n),den=46656n**4n;let gg=(a,b)=>b?gg(b,a%b):a;let g=gg(num,den);return {pattern,local:t.map(({g,allowed,max,min})=>({g,allowed,max,min})),num:(num/g).toString(),den:(den/g).toString()};
}

// Open half cube: stars 0 and 1, contract their common face 01.
function half(pattern){let A=local(0,pattern),B=local(1,pattern),out=new Float64Array(65536);for(let i=0;i<16;i++)for(let j=0;j<16;j++)for(let k=0;k<16;k++)for(let l=0;l<16;l++){let z=0;for(let m=0;m<16;m++)z+=A.out[m+16*i+256*j]*B.out[m+16*k+256*l];if(!Number.isSafeInteger(z))throw Error("half overflow");out[i+16*j+256*k+4096*l]=z;}return {out,g:A.g*B.g};}
const C=half("empty"),X=half("square"),Y=half("triangle");
if(C.g!==419904||X.g!==C.g||Y.g!==C.g)throw Error("common scale");
const ix=(i,j,k,l)=>i+16*j+256*k+4096*l,sw=j=>(j>>2)+4*(j&3);
for(let i=0;i<16;i++)for(let j=0;j<16;j++)for(let k=0;k<16;k++)for(let l=0;l<16;l++)if(C.out[ix(i,j,k,l)]!==C.out[ix(i,sw(j),k,l)]||C.out[ix(i,j,k,l)]!==C.out[ix(i,j,k,sw(l))])throw Error("allC not symmetric");
if(X.out[ix(0,11,7,3)]!==388||X.out[ix(0,14,7,3)]!==-260)throw Error("nullspace witness");
const orb=Array.from({length:16},(_,i)=>i).filter(i=>i<=sw(i)).map(i=>i===sw(i)?[i]:[i,sw(i)]),pairs=[];
for(let a of orb)for(let b of orb)pairs.push([a,b]);
function mat(T){return Array.from({length:256},(_,a)=>{let i=a%16,k=a>>4;return pairs.map(([j,l])=>{let s=0;for(let b of j)for(let d of l)s+=T.out[ix(i,b,k,d)];return s})})}
const MC=mat(C),MX=mat(X),MY=mat(Y);const N=100;
function gram(T){let G=[];for(let j=0;j<N;j++){let row=[];for(let k=0;k<N;k++){let s=0n;for(let i=0;i<T.length;i++)s+=BigInt(T[i][j])*BigInt(T[i][k]);row.push(s)}G.push(row)}return G}
const A=gram(MC),B=gram(MX),D=gram(MY);
for(let [name,num,G,pivot,attain] of [["square",256n,B,35912501231616n,196608n],["triangle",2443n,D,342567962449920n,1876224n]]){
 let R=A.map((row,i)=>row.map((v,j)=>num*v-28561n*G[i][j]));if(R[33][33]!==pivot||pivot<=0n)throw Error("rank1 pivot");
 for(let i=0;i<N;i++)for(let j=0;j<N;j++)if(R[i][j]*pivot!==R[i][33]*R[33][j])throw Error("not rank1");
 if(A[4][4]!==21934848n||G[4][4]!==attain||R[4][4]!==0n)throw Error("sharp witness");
}
console.log("PASS open cube: nullspace full, symmetric Gram square 256/28561, triangle 2443/28561, both sharp.");

// Check actual closed network and physical antisymmetric contributions across 2+2 star split.
function right(pattern){let A=local(2,pattern),B=local(3,pattern),out=new Float64Array(65536);for(let i=0;i<16;i++)for(let j=0;j<16;j++)for(let k=0;k<16;k++)for(let l=0;l<16;l++){let z=0;for(let m=0;m<16;m++)z+=A.out[i+16*k+256*m]*B.out[j+16*l+256*m];if(!Number.isSafeInteger(z))throw Error("right half overflow");out[ix(i,j,k,l)]=z;}return {out,g:A.g*B.g};}
const den=46656n**4n;
for(let [pat,L,rawNum,allNum] of [["empty",C,3396881n,3396881n],["triangle",Y,4061n,416n],["square",X,857n,128n]]){
 let R=right(pat),total=0n,projJ=0n,projAll=0n;
 for(let i=0;i<16;i++)for(let j=0;j<16;j++)for(let k=0;k<16;k++)for(let l=0;l<16;l++){
  let a=BigInt(L.out[ix(i,j,k,l)]);
  total+=a*BigInt(R.out[ix(i,j,k,l)]);
  projJ+=a*(BigInt(R.out[ix(i,j,k,l)])+BigInt(R.out[ix(i,sw(j),k,l)]));
  let b=0n;for(let a1 of [i,sw(i)])for(let a2 of [j,sw(j)])for(let a3 of [k,sw(k)])for(let a4 of [l,sw(l)])b+=BigInt(R.out[ix(a1,a2,a3,a4)]);
  projAll+=a*b;
 }
 let f=BigInt(L.g)*BigInt(R.g);
 if(total*f*648n!==rawNum*den)throw Error("closed original mismatch");
 if(projAll*f*648n!==allNum*16n*den)throw Error("all symmetric projected mismatch");
 if(pat==="square"&&projJ*f*81n!==16n*2n*den)throw Error("square single projector mismatch");
}
console.log("PASS actual closed slot contraction: mixed physical antisymmetric contributions retained.");

// Full boundary parity Walsh projection: bit order i,j,k,l =02,03,12,13; bit1 antisymmetric.
for(let [pat,L,antiMask,antiNumerator] of [["triangle",Y,5,3645n],["square",X,6,729n]]){
 let R=right(pat),corr=Array(16).fill(0n);
 for(let a=0;a<65536;a++){let v=[a&15,(a>>4)&15,(a>>8)&15,(a>>12)&15],x=BigInt(L.out[a]);for(let mask=0;mask<16;mask++){let w=v.map((z,b)=>mask>>b&1?sw(z):z);corr[mask]+=x*BigInt(R.out[ix(...w)]);}}
 let f=BigInt(L.g)*BigInt(R.g);
 for(let p=0;p<16;p++){let z=0n;for(let mask=0;mask<16;mask++)z+=(pop(mask&p)&1?-1n:1n)*corr[mask];let want=p===0?(pat==="triangle"?416n:128n):p===antiMask?antiNumerator:0n;if(z*f*648n!==want*16n*den)throw Error("boundary parity sector mismatch");}
}
console.log("PASS all 16 slot-parity sectors: only all-symmetric and two mixed-face antisymmetric sectors nonzero.");

