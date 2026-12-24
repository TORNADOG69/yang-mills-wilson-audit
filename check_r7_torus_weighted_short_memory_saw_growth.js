// Exact finite-window self-avoiding walk growth upper on side-4 torus.
// State = length-W directed word normalized by first encountered axis and sign.
// Retain no repeated vertices within entire window; appending rejects new endpoint
// equal to any window vertex. A true simple path satisfies this necessary restriction.
const W=Number(process.argv[2]||8); if(W<1||W>11)throw Error('window');
const step=(v,d)=>{let a=d>>1,shift=2*a,b=(v>>shift)&3;return(v&~(3<<shift))|(((b+(d&1?-1:1)+4)&3)<<shift)};
const norm=w=>{let map=[-1,-1,-1],flip=[0,0,0],next=0,code=0;for(let d of w){let a=d>>1,b=d&1;if(map[a]<0){map[a]=next++;flip[a]=b}code=6*code+2*map[a]+(b^flip[a])}return code};
const decode=code=>{let w=Array(W);for(let i=W-1;i>=0;i--){w[i]=code%6;code=Math.floor(code/6)}return w}
let codes=[],mid=new Map,word=[];
function gen(v,mask,used){if(word.length===W){let n=norm(word);if(mid.has(n))throw Error('duplicate');mid.set(n,codes.length);codes.push(n);return;}
 for(let d=0;d<6;d++){let a=d>>1,b=d&1;if(a>used||a===used&&b)continue;let x=step(v,d),bit=1n<<BigInt(x);if(mask&bit)continue;word.push(d);gen(x,mask|bit,used+(a===used?1:0));word.pop()}}
gen(0,1n,0);const N=codes.length;let off=new Uint32Array(N+1),next=new Uint32Array(6*N),nn=0;
for(let i=0;i<N;i++){off[i]=nn;let w=decode(codes[i]),v=0,mask=1n;for(let d of w){v=step(v,d);mask|=1n<<BigInt(v)}
 for(let d=0;d<6;d++){let x=step(v,d);if(mask&(1n<<BigInt(x)))continue;let j=mid.get(norm(w.slice(1).concat(d)));if(j===undefined)throw Error('state');next[nn++]=j}}
off[N]=nn; console.log('states',W,N,'edges',nn);
let v=new Float64Array(N).fill(1),u=new Float64Array(N);
for(let k=0;k<80;k++){let max=0;for(let i=0;i<N;i++){let a=0;for(let j=off[i];j<off[i+1];j++)a+=v[next[j]];u[i]=a;if(a>max)max=a}for(let i=0;i<N;i++)u[i]=Math.max(1e-14,u[i]/max);[v,u]=[u,v]}
let q=Array.from(v,x=>BigInt(Math.max(1,Math.ceil(x*1e12))));let M=0n,den=1000000000n;
for(let i=0;i<N;i++){let a=0n;for(let j=off[i];j<off[i+1];j++)a+=q[next[j]];let cap=(den*a+q[i]-1n)/q[i];if(cap>M)M=cap}
let qmin=q.reduce((a,b)=>a<b?a:b);console.log('exact outward Collatz bound',String(M),Number(M)/Number(den),'qmin',String(qmin));

// Weighted loop B relative to a fixed simple reference support A: each vertex incident to at most two A edges.
const sp=778n,sd=1000n,ws=Number(sd)/Number(sp),wp=Number(sp)/Number(sd);
// Two incoming states: shared (0) permits <=1 shared successor, private (1) <=2.
let vv=new Float64Array(2*N).fill(1),uu=new Float64Array(2*N);
function prop(i){let base=0,d1=0,d2=0;for(let j=off[i];j<off[i+1];j++){let x=next[j],p=wp*vv[2*x+1],d=ws*vv[2*x]-p;base+=p;if(d>d1){d2=d1;d1=d}else if(d>d2)d2=d;}return [base+d1,base+d1+d2]}
for(let k=0;k<120;k++){let ma=0;for(let i=0;i<N;i++){let [a,b]=prop(i);uu[2*i]=a;uu[2*i+1]=b;ma=Math.max(ma,a,b)}for(let i=0;i<2*N;i++)uu[i]=Math.max(1e-16,uu[i]/ma);[vv,uu]=[uu,vv]}
let qq=Array.from(vv,x=>BigInt(Math.max(1,Math.ceil(x*1e12))));let MW=0n;
// common denominator sp*sd, shared contribution sd², private sp².
for(let i=0;i<N;i++){let base=0n,d1=0n,d2=0n;for(let j=off[i];j<off[i+1];j++){let x=next[j],p=sp*sp*qq[2*x+1],d=sd*sd*qq[2*x]-p;base+=p;if(d>d1){d2=d1;d1=d}else if(d>d2)d2=d}
for(let k=0;k<2;k++){let top=base+d1+(k?d2:0n),z=sp*sd*qq[2*i+k],v=(den*top+z-1n)/z;if(v>MW)MW=v}}
console.log('weighted exact outward bound',String(MW),Number(MW)/Number(den),'qmin',String(qq.reduce((a,b)=>a<b?a:b)));

let counts=0n, weightedQ=0n;
for(let i=0;i<N;i++){let used=new Set(decode(codes[i]).map(d=>d>>1)).size,mult=[1n,6n,24n,48n][used];counts+=mult;weightedQ+=mult*q[i];}
console.log('initial exact embeddings',String(counts), 'weightedQ',String(weightedQ),'qmin',String(qmin));
