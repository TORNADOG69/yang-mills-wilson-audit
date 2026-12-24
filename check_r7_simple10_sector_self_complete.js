const sector=process.argv[2]||'0', PAR={0:'000',1:'100',2:'110'}[sector],EXPECTED={0:153984,1:361344,2:182784}[sector];if(!PAR)throw Error('sector 0/1/2');
const SCALE=10n**12n, BIG=10n**24n;
const div=(a,b)=>(a+b-1n)/b;
const mul=(a,b,S=SCALE)=>div(a*b,S);
const rt=(n)=>{if(n<=1n)return n;let x=1n<<BigInt(Math.ceil(n.toString(2).length/2));for(;;){let y=(x+n/x)>>1n;if(y>=x)return x*x===n?x:x+1n;x=y}};
const pow=(x,n,S=SCALE)=>{let y=S;while(n--)y=mul(y,x,S);return y};
const fr=x=>BigInt(Math.ceil(x*1e12));
function graph(d){
 let N=4**d, coords=v=>Array.from({length:d},(_,a)=>(v>>(2*a))&3), id=c=>c.reduce((s,a,i)=>s+(a<<(2*i)),0);
 function shift(v,a,s){let c=coords(v);c[a]=(c[a]+s+4)%4;return id(c)}
 let adj=Array.from({length:N},(_,v)=>Array.from({length:2*d},(_,k)=>shift(v,k>>1,k%2? -1:1)));
 const eid=(v,w)=>{let k=adj[v].indexOf(w);return k%2? w*d+(k>>1):v*d+(k>>1)};
 let face=[],conf=Array.from({length:N*d},(_,i)=>1n<<BigInt(i));
 for(let v=0;v<N;v++)for(let a=0;a<d;a++)for(let b=a+1;b<d;b++){
 let u=shift(v,a,1),w=shift(v,b,1),q=shift(u,b,1);let e=[eid(v,u),eid(v,w),eid(u,q),eid(w,q)],m=e.reduce((s,i)=>s|(1n<<BigInt(i)),0n);face.push({e,m});for(let i of e)conf[i]|=m
 }
 function cycle(path){let es=path.map((v,i)=>eid(v,path[(i+1)%path.length])),mask=es.reduce((s,e)=>s|(1n<<BigInt(e)),0n);let par=Array(d).fill(0), bonds=Array.from({length:d},()=>new Set()),nums=Array(d).fill(0);for(let i=0;i<path.length;i++){let v=path[i],w=path[(i+1)%path.length],k=adj[v].indexOf(w),a=k>>1;par[a]+=(k%2?-1:1);bonds[a].add(coords(k%2?w:v)[a]);nums[a]++}return {path,es,mask,par:par.map(x=>x===0?0:1).join(''),width:bonds.map(x=>x.size),bonds,nums};}
 function cycles(L){let out=[];for(let v=0;v<N;v++){let p=[v],seen=new Set(p);function go(w){if(p.length===L){if(adj[w].includes(v)&&p[1]<w)out.push(cycle([...p]));return}for(let z of adj[w])if(z>v&&!seen.has(z)){seen.add(z);p.push(z);go(z);p.pop();seen.delete(z)}}go(v)}return out}
 return {d,N,coords,id,shift,adj,eid,face,conf,cycle,cycles}
}
const G=graph(3), P=graph(2);

const PERM=[[0,1,2],[0,2,1],[1,0,2],[1,2,0],[2,0,1],[2,1,0]];
function orbitList(L){
 let seen=new Set(),templates=[],all=[],count=0;
 for(let v=0;v<64;v++){let p=[v],mark=new Uint8Array(64);mark[v]=1;
 function dfs(w){if(p.length===L){if(!G.adj[w].includes(v)||p[1]>=w)return;count++;let c=G.cycle([...p]),key=c.mask;if(seen.has(key))return;
 let temp={id:templates.length,c,orb:0};templates.push(temp);
 for(let t=0;t<64;t++)for(let perm of PERM)for(let sign=0;sign<8;sign++){
 let z=G.coords(t),path=c.path.map(v=>{let x=G.coords(v);return G.id(perm.map((a,k)=>(z[k]+((sign>>k)&1?-1:1)*x[a]+4)%4))});let d=G.cycle(path);if(seen.has(d.mask))continue;seen.add(d.mask);temp.orb++;all.push({id:temp.id,es:d.es,par:parseInt(d.par,2),width:d.width,nums:d.nums,path:d.path})}
 return}
 for(let x of G.adj[w])if(x>v&&!mark[x]){mark[x]=1;p.push(x);dfs(x);p.pop();mark[x]=0}}
 dfs(v)
 }
 if(count!==all.length)throw Error('DFS/orbit mismatch '+count+' '+all.length);return{templates,all}
}
const F=[658048n,567000n,513000n],DEN=1000000n,PROD=10n**60n,OUT=1000000000n;
let productMap=new Map(),products=[];
function pid(p){let k=p.toString();if(!productMap.has(k)){productMap.set(k,products.length);products.push(p)}return productMap.get(k)}
function templateData(g,t,L){
 let es=t.c.es,bs=[];
 for(let i=0;i<L;i++){bs.push({m:1<<i,conf:g.conf[es[i]],p:F[0],sing:true})}
 for(let i=0;i<L;i++)for(let l=2;l<=3;l++){let sub=Array.from({length:l},(_,k)=>es[(i+k)%L]),m=sub.reduce((s,e)=>s|(1n<<BigInt(e)),0n);
 if(g.face.some(f=>(f.m&m)===m)){bs.push({m:Array.from({length:l},(_,k)=>1<<((i+k)%L)).reduce((s,e)=>s|e,0),conf:sub.reduce((s,e)=>s|g.conf[e],0n),p:F[l-1],sing:false})}}
 let best=new Map(),mx=0;
 function go(i,m,conf,p,n,allSing){if(i===bs.length){let old=best.get(m);if(old===undefined||p<old)best.set(m,p);if(allSing&&n>mx)mx=n;return}
 go(i+1,m,conf,p,n,allSing);let b=bs[i],raw=0n;for(let j=0;j<L;j++)if(b.m>>j&1)raw|=1n<<BigInt(es[j]);if(!(raw&conf))go(i+1,m|b.m,conf|b.conf,p*b.p/DEN,n+1,allSing&&b.sing)}
 go(0,0,0n,PROD,0,true);
 let opts=[...best].map(([m,p])=>({m,p,id:pid(p)})).sort((a,b)=>a.p<b.p?-1:a.p>b.p?1:0);t.opt=opts;t.k=mx;
 let masks=new Uint16Array(1<<L),ids=new Uint16Array(1<<L);for(let blocked=0;blocked<1<<L;blocked++){let b=opts.find(x=>!(x.m&blocked));masks[blocked]=b.m;ids[blocked]=b.id}t.masks=masks;t.ids=ids;
 return t
}
function makeTables(maxK){
 let n=products.length,pp=new Float64Array(n*n),single=Array.from({length:maxK+1},()=>new Float64Array(n)),varcap=Array.from({length:maxK+1},(_,k)=>{let R=341953n;return PROD+3n*(PROD*R**BigInt(k)/DEN**BigInt(k))});
 for(let a=0;a<n;a++)for(let b=0;b<n;b++){let x=products[a]*products[b];pp[a*n+b]=Number(div(16n*x*x*OUT,PROD**4n))}
 for(let k=0;k<=maxK;k++)for(let a=0;a<n;a++)single[k][a]=Number(div(4n*products[a]**2n*varcap[k]*OUT,PROD**3n));
 const vv=varcap.map(a=>varcap.map(b=>Number(div(a*b*OUT,PROD**2n))));
 return {n,pp,single,vv}
}
function quickLocal(A, B, tb, table, eq, cf, L, nbest=1){
 let x=0,y=0;for(let j=0;j<L;j++){let t=eq[B.es[j]];if(t){x|=t;y|=1<<j}}
 let ia=A.ids[x],ib=tb.ids[y],v=Math.min(table.vv[A.k][tb.k],table.single[tb.k][ia],table.single[A.k][ib]);
 // A first: automatically private, then forbid B edges conflicting with selected A
 let am=A.masks[x],bb=y;for(let j=0;j<L;j++)if(cf[B.es[j]]&am)bb|=1<<j;
 v=Math.min(v,table.pp[ia*table.n+tb.ids[bb]]);
 // B first
 let bm=tb.masks[y],aa=x;for(let j=0;j<L;j++)if(bm>>j&1)aa|=cf[B.es[j]];
 v=Math.min(v,table.pp[A.ids[aa]*table.n+ib]);
 return v
}

function orbitListFast(L){
 let transforms=[];for(let t=0;t<64;t++)for(let perm of PERM)for(let sign=0;sign<8;sign++){
 let z=G.coords(t),vm=new Uint8Array(64),em=new Uint8Array(192),axis=new Uint8Array(3);for(let a=0;a<3;a++)axis[perm[a]]=a;
 for(let v=0;v<64;v++){let x=G.coords(v);vm[v]=G.id(perm.map((a,k)=>(z[k]+((sign>>k)&1?-1:1)*x[a]+4)%4))}
 for(let e=0;e<192;e++){let v=(e/3)|0,a=e%3;em[e]=G.eid(vm[v],vm[G.shift(v,a,1)])}transforms.push({vm,em,axis,sign,z})}
 let bit=Array.from({length:192},(_,e)=>1n<<BigInt(e)),seen=new Set(),templates=[],all=[],count=0;
 for(let v=0;v<1;v++){let p=[v],mark=new Uint8Array(64);mark[v]=1;
 function dfs(w){if(p.length===L){if(!G.adj[w].includes(v)||p[1]>=w)return;count++;let mask=0n;for(let i=0;i<L;i++)mask|=bit[G.eid(p[i],p[(i+1)%L])];if(seen.has(mask))return;let c=G.cycle([...p]);if(c.par!==PAR)return;
 let temp={id:templates.length,c,orb:0};templates.push(temp);
 for(let tr of transforms){let es=new Uint8Array(L),mask=0n;for(let j=0;j<L;j++){let e=tr.em[c.es[j]];es[j]=e;mask|=bit[e]}if(seen.has(mask))continue;seen.add(mask);temp.orb++;let par=0;for(let a=0;a<3;a++)if(c.par[a]==='1')par|=1<<(2-tr.axis[a]);all.push({id:temp.id,es,par,tr})}
 return}
 for(let x of G.adj[w])if(x>v&&!mark[x]){mark[x]=1;p.push(x);dfs(x);p.pop();mark[x]=0}}
 dfs(v)
 }
 if(L===10&&all.length!==EXPECTED)throw Error('orbit count '+all.length);if(L===8&&all.length!==39840)throw Error('orbit count8');return {templates,all}
}

function localRows(L){
 let A=orbitListFast(L);console.log(['orbit generation done',A.all.length,A.templates.length]);let ts=A.templates.map(t=>templateData(G,t,L)),tab=makeTables(L),buckets=Array.from({length:8},()=>[]);
 for(let b of A.all)buckets[b.par].push(b);let out={};for(let a of ts){let eq=new Uint16Array(192),cf=new Uint16Array(192);for(let i=0;i<L;i++){eq[a.c.es[i]]=1<<i;let mask=G.conf[a.c.es[i]];for(let j=0;j<192;j++)if(mask&(1n<<BigInt(j)))cf[j]|=1<<i}
 let key=parseInt(a.c.par,2),row=0;for(let b of buckets[key])row+=quickLocal(a,b,ts[b.id],tab,eq,cf,L);
 let k=a.c.par.replace(/0/g,'').length;out[k]=(out[k]||0n)+BigInt(row)*BigInt(a.orb);
 if(a.id%20===0)console.log([a.id,ts.length,String(row),a.orb,k]);
 }return{out,orbits:ts.length,count:A.all.length,products:products.length}
}
const area=new Map();for(let i=0;i<65536;i++){let m=0n,k=0;for(let j=0;j<16;j++)if(i>>j&1){m^=P.face[j].m;k++}if(!area.has(m)||area.get(m)>k)area.set(m,k)}
const fp=Array.from({length:9},(_,a)=>{let z=mul(1000001000000n,pow(402000000000n,a))+mul(a===1?550000000000n:409000000000n,pow(402000000000n,15-a));return z<SCALE?z:SCALE});
const f=m=>area.has(m)?fp[area.get(m)]:0n;
const R=[100000000n,24019373n,3922511n,484310n,48034n,39792n,2830n]; // last two require scale1e9! replace explicitly below
const R24=[BIG,240193730000000000000000n,39225110000000000000000n,4843100000000000000000n,480340000000000000000n,39792000000000000000n,2830000000000000000n];
const nb=Array.from({length:16},()=>Array.from({length:16},()=>new Map())), cl=new Map();
for(let v=0;v<16;v++){
 function dfs(w,prev,k,code,first){nb[v][w].set(code,k);if(w===v&&k>=4&&prev!==first)cl.set(code,k);if(k===6)return;for(let x of P.adj[w])if(x!==prev){let e=P.eid(w,x);dfs(x,w,k+1,code+(1n<<BigInt(4*e)),k===0?x:first)}}
 dfs(v,-1,0,0n,-1)
}
let cache=new Map();
function weights(stubs){
 let st=[...stubs].sort((a,b)=>a-b),key=st.join(',');if(cache.has(key))return cache.get(key);
 const codes=new Map();
 function put(code,k){codes.set(code,k);for(let [cycle,l] of cl)if(k+l<=6)codes.set(code+cycle,k+l)}
 if(st.length===2){for(let [x,k] of nb[st[0]][st[1]])put(x,k)}
 else {for(let i=1;i<4;i++){let j=[1,2,3].filter(x=>x!==i);for(let [x,k] of nb[st[0]][st[i]])for(let [y,l] of nb[st[j[0]]][st[j[1]]])if(k+l<=6)put(x+y,k+l)}}
 const out=new Map();
 for(let [code,D] of codes){let es=[],par=0n,w=BIG;for(let i=0;i<32;i++){let n=Number((code>>BigInt(4*i))&15n);if(n){es.push([i,n]);w=mul(w,R24[n],BIG);if(n%2)par|=1n<<BigInt(i)}}es.sort((a,b)=>b[1]-a[1]);let dsu=Array.from({length:16},(_,i)=>i);function root(x){while(x!==dsu[x])x=dsu[x];return x}for(let [i,n] of es){let a=i>>1,b=P.shift(a,i%2,1),x=root(a),y=root(b);if(x===y)w*=BigInt((n+1)**2);else dsu[x]=y}
 if(st.length===4&&st.every(x=>root(x)===root(st[0])))w*=2n;
 out.set(par,(out.get(par)||0n)+w)
 }cache.set(key,out);return out
}
function low(st,F,N){let z=0n;for(let [par,w] of weights(st)){let a=f(par^F),b=f(par^N);z+=mul(mul(w,a,SCALE),b,SCALE)}return div(z*SCALE,BIG)}


const FF=Array.from({length:9},(_,a)=>Number(div(fp[a],1000000n))), GA=Array.from({length:9},(_,a)=>{let z=0;for(let i=0;i<=8;i++)for(let j=0;j<=8;j++)if(i+j>=a)z=Math.max(z,Math.ceil(FF[i]*FF[j]/1e6));return z});
const areaNum=new Map([...area].map(([k,a])=>[Number(k)>>>0,a]));
const Wsum=new Float64Array(65536).fill(-1);
function stubKey(a,b,c,d){if(a>b)[a,b]=[b,a];if(c>d)[c,d]=[d,c];if(a>c)[a,c]=[c,a];if(b>d)[b,d]=[d,b];if(b>c)[b,c]=[c,b];return a|(b<<4)|(c<<8)|(d<<12)}
function sumW(key){if(Wsum[key]>=0)return Wsum[key];let st=[key&15,(key>>4)&15,(key>>8)&15,(key>>12)&15],ss=0n;for(let v of weights(st).values())ss+=v;let u=Number(div(ss*1000000n,BIG));if(!Number.isSafeInteger(u))throw Error('weight sum overflow');return Wsum[key]=u}
const PC=Array.from({length:3},(_,a)=>Array.from({length:192},(_,e)=>{let v=(e/3)|0,x=G.coords(v);return x[a]}));
const PE=Array.from({length:3},(_,a)=>Array.from({length:192},(_,e)=>{let v=(e/3)|0,d=e%3,x=G.coords(v);return P.id(x.filter((_,i)=>i!==a))*2+(d<a?d:d-1)}));
const PV=Array.from({length:3},(_,a)=>Array.from({length:192},(_,e)=>P.id(G.coords((e/3)|0).filter((_,i)=>i!==a))));
const NB=Array.from({length:16},(_,v)=>P.adj[v].reduce((m,x)=>m|(1<<x),1<<v));
const CAPS={1:{1:426,3:292,5:226,7:178},2:{2:276,4:230,6:204},3:{3:141,5:126},4:{4:82}};
function thin10(es){
 let bm=[0,0,0],counts=[0,0,0];for(let e of es){let a=e%3;bm[a]|=1<<PC[a][e];counts[a]++}
 let out=[null,null,null];for(let a=0;a<3;a++)if(bm[a]&&!(bm[a]&(bm[a]-1))){
 let bond=Math.log2(bm[a])|0,st=[],m=[0,0],len=[0,0];for(let e of es){if(e%3===a)st.push(PV[a][e]);else{let side=PC[a][e]===bond?0:1;m[side]=(m[side]^(1<<PE[a][e]))>>>0;len[side]++}}
 let cap=[867,867];if(st.length===2){let x=P.coords(st[0]),y=P.coords(st[1]),d=Math.min((x[0]-y[0]+4)%4,(y[0]-x[0]+4)%4)+Math.min((x[1]-y[1]+4)%4,(y[1]-x[1]+4)%4);cap=len.map(k=>CAPS[d]?.[k]||867)}
 out[a]={bond,st,m,cap,pm:(m[0]^m[1])>>>0}
 }return out
}
function tempErr(st){let seen=0,priv=0;for(let v of st){let b=1<<v;if(seen&b)priv&=~b;else{seen|=b;priv|=b}}let best=0;for(let m=priv;;m=(m-1)&priv){let k=0,good=true;for(let v=0;v<16;v++)if(m>>v&1){k++;if((NB[v]&m)!==(1<<v)){good=false;break}}if(good&&k>best)best=k;if(!m)break}return Math.min(78000,Number(div(48460n*4n*658048n**BigInt(best),1000000n**BigInt(best)))+50)}
const terr=new Int32Array(65536).fill(-1);
function terrKey(key){if(terr[key]>=0)return terr[key];let st=[key&15,(key>>4)&15,(key>>8)&15,(key>>12)&15];return terr[key]=tempErr(st)}
function transferMin(a,b,ma,mb,v){
 for(let i=0;i<3;i++){let A=a[i],B=b[i];if(!A||!B)continue;let dist=(A.bond-B.bond+4)%4,u;
 if(dist===1)u=A.cap[1]*B.cap[0]+13185;else if(dist===3)u=A.cap[0]*B.cap[1]+13185;else if(dist===2)u=Math.ceil(145*(A.cap[0]*B.cap[1]+A.cap[1]*B.cap[0])/10000)+13185;
 else {if(A.st.length!==2||B.st.length!==2)continue;let key=stubKey(...A.st,...B.st),ar=areaNum.get((A.pm^B.pm)>>>0);let numerator=ar===undefined?0:4*sumW(key)*GA[ar];if(numerator>2e12)continue;if(!Number.isSafeInteger(numerator))throw Error('low numerator');let low=Math.ceil(numerator/1e6);u=low+6200+terrKey(key)+Math.ceil(ma*mb/1e6)}
 // u in millionths, squared desired billionths; numerator <2^53 when bound useful.
 if(u<2000000)v=Math.min(v,Math.ceil(u*u/1000));
 }return v
}

function fullRows(L){
 let A=orbitListFast(L);console.log(['orbit generation done',A.all.length,A.templates.length]);let ts=A.templates.map(t=>templateData(G,t,L)),tab=makeTables(L),buckets=Array.from({length:8},()=>[]);
 for(let t of ts){t.thin=thin10(t.c.es);t.mean=t.c.par.includes('1')?0:Number(div(2n*products[t.ids[0]]*1000000n,PROD))}
 for(let b of A.all){b.thin=thin10(b.es);buckets[b.par].push(b)}
 console.log('thin metadata done');let out={};for(let a of ts){let eq=new Uint16Array(192),cf=new Uint16Array(192);for(let i=0;i<L;i++){eq[a.c.es[i]]=1<<i;let mask=G.conf[a.c.es[i]];for(let j=0;j<192;j++)if(mask&(1n<<BigInt(j)))cf[j]|=1<<i}
 let key=parseInt(a.c.par,2),row=0,rl=0;for(let b of buckets[key]){let v=quickLocal(a,b,ts[b.id],tab,eq,cf,L);rl+=v;row+=transferMin(a.thin,b.thin,a.mean,ts[b.id].mean,v)}
 if(!Number.isSafeInteger(row)||!Number.isSafeInteger(rl))throw Error('row overflow');let k=a.c.par.replace(/0/g,'').length;if(!out[k])out[k]={row:0n,local:0n};out[k].row+=BigInt(row)*BigInt(a.orb);out[k].local+=BigInt(rl)*BigInt(a.orb);
 if(a.id%10===0)console.log([a.id,ts.length,String(row),String(rl),a.orb,k]);
 }return{out,orbits:ts.length,count:A.all.length,products:products.length,cache:cache.size}
}
let result=fullRows(10);console.log(JSON.stringify(result,(_,v)=>typeof v==='bigint'?v.toString():v));for(let k in result.out){let row=result.out[k].row;console.log(k,'HS units1e-12',String(div(row*1000n*1201n**20n,5000n**20n)))}

