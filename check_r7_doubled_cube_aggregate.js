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
 for(let f=0;f<3;f++){let w=neigh[f],common=spokes.filter(o=>pop(o^ev[w])===1).sort((a,b)=>a-b);let oriented=v<w?common:[...common].reverse();for(let r=0;r<2;r++){let a=spokes.indexOf(oriented[0]),b=spokes.indexOf(oriented[1]),idx=2*f+r,odd=(pattern[v][w]===2||(pattern[v][w]===1&&r===0));occ.push({a,b,odd,f,r,rev:v>w});inc[a].push({idx,dag:true});inc[b].push({idx,dag:false})}}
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
const cache=new Map(); function contract(pattern){let t=ev.map((_,v)=>{let key=v+":"+pattern[v].join("");if(!cache.has(key))cache.set(key,local(v,pattern));return cache.get(key)});let [A,B,C,D]=t.map(t=>t.out);let sum=0;
 // A indices 01,02,03; B 01,12,13; C 02,12,23; D 03,13,23
 // contract AB over01, CD over23. 4 open bond indices 02,03,12,13 each dimension16.
 for(let i=0;i<16;i++)for(let j=0;j<16;j++)for(let k=0;k<16;k++)for(let l=0;l<16;l++){let x=0,y=0;for(let m=0;m<16;m++){x+=A[m+16*i+256*j]*B[m+16*k+256*l];y+=C[i+16*k+256*m]*D[j+16*l+256*m];}if(!Number.isSafeInteger(x)||!Number.isSafeInteger(y))throw Error("unsafe contraction");sum+=x*y;if(!Number.isSafeInteger(sum))throw Error("unsafe sum");}
 let num=BigInt(sum)*t.reduce((p,o)=>p*BigInt(o.g),1n),den=46656n**4n;let gg=(a,b)=>b?gg(b,a%b):a;let g=gg(num,den);return {local:t.map(({g,allowed,max,min})=>({g,allowed,max,min})),num:(num/g).toString(),den:(den/g).toString()};
}

const pairs=[];for(let v=0;v<4;v++)for(let w=v+1;w<4;w++)pairs.push([v,w]);
for(let pat of ["empty","triangle","square"]){let inactive=pairs.filter(([v,w])=>!active(v,w,pat));let totN=0n,baseDen=46656n**4n,min=1e30,max=-1e30;
for(let mask=0;mask<(1<<inactive.length);mask++){let p=Array.from({length:4},()=>Array(4).fill(0));for(let [v,w] of pairs)if(active(v,w,pat))p[v][w]=p[w][v]=1;for(let i=0;i<inactive.length;i++)if(mask>>i&1){let [v,w]=inactive[i];p[v][w]=p[w][v]=2;}let r=contract(p);let n=BigInt(r.num),d=BigInt(r.den);totN+=n*(baseDen/d);let val=Number(n)/Number(d);min=Math.min(min,val);max=Math.max(max,val);}
let gg=(a,b)=>b?gg(b,a%b):a;let g=gg(totN,baseDen);let result={pat,sumNum:(totN/g).toString(),sumDen:(baseDen/g).toString(),sum:Number(totN)/Number(baseDen),min,max,terms:1<<inactive.length};console.log(result);let expected={empty:["21261256","81"],triangle:["1343","81"],square:["857","162"]}[pat];if(result.sumNum!==expected[0]||result.sumDen!==expected[1])throw Error("aggregate mismatch");}
if(21261256n+4n*8n*1343n+3n*8n*857n!==333200n*64n)throw Error("analytic character checksum mismatch");


