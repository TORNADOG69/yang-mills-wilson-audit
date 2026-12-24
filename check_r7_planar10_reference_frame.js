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
const C=G.cycles(8), C2=P.cycles(8);
const keymask=c=>c.mask.toString();
function orbits(){let lookup=new Map(C.map(c=>[keymask(c),c])),used=new Set(),out=[];let perm=[[0,1,2],[0,2,1],[1,0,2],[1,2,0],[2,0,1],[2,1,0]];for(let c of C){if(used.has(keymask(c)))continue;let orbit=new Set();for(let t=0;t<64;t++)for(let p of perm)for(let s=0;s<8;s++){let path=c.path.map(v=>{let x=G.coords(v),z=G.coords(t);return G.id(p.map((a,k)=>(z[k]+((s>>k)&1?-1:1)*x[a]+4)%4))});let m=keymask(G.cycle(path));if(!lookup.has(m))throw Error('missing symmetry');orbit.add(m)}for(let m of orbit)used.add(m);out.push({...c,orb:orbit.size})}return out}
function masks(g,c,arms){let blocks=[];for(let i=0;i<c.es.length;i++){let e=c.es[i];blocks.push({m:1n<<BigInt(e),c:g.conf[e],p:arms?658048n:433128n})}
 if(arms)for(let i=0;i<c.es.length;i++)for(let l=2;l<=3;l++){let es=Array.from({length:l},(_,k)=>c.es[(i+k)%c.es.length]),m=es.reduce((s,e)=>s|(1n<<BigInt(e)),0n);if(g.face.some(f=>(f.m&m)===m))blocks.push({m,c:es.reduce((s,e)=>s|g.conf[e],0n),p:l===2?567000n:513000n})}
 let U=10n**96n,den=1000000n,out=new Map();
 function go(i,m,c,p,k){if(i===blocks.length){let key=m.toString();let old=out.get(key);if(!old||p<old.p)out.set(key,{m,c,p,k});return}go(i+1,m,c,p,k);let b=blocks[i];if(!(b.m&c))go(i+1,m|b.m,c|b.c,p*b.p/den,k+1)}
 go(0,0n,0n,U,0);return [...out.values()].sort((a,b)=>a.p<b.p?-1:a.p>b.p?1:0)
}
function singleMIS(g,c){let max=0;for(let m=0;m<(1<<c.es.length);m++){let conflict=0n,k=0,good=true;for(let i=0;i<c.es.length;i++)if(m>>i&1){let e=c.es[i],eM=1n<<BigInt(e);if(eM&conflict){good=false;break}conflict|=g.conf[e];k++}if(good&&k>max)max=k}return max}
const M=10n**96n;
function privateLists(a,b){return a.filter(x=>!(x.m&b))}
function local(a,b){let A=privateLists(a.ms,b.mask),B=privateLists(b.ms,a.mask),x=A[0].p,y=B[0].p,j=M*M;
 for(let u of A){if(u.p*y>=j)break;for(let v of B){if(u.p*v.p>=j)break;if(!(u.m&v.c)){j=u.p*v.p;break}}}
 let xq=div(x*x*SCALE,M*M),yq=div(y*y*SCALE,M*M),jq=div(j*j*SCALE,M**4n);
 return [mul(a.V,b.V),4n*mul(xq,b.V),4n*mul(yq,a.V),16n*jq].reduce((x,y)=>x<y?x:y)
}
function prepare(g,c,arms){c.ms=masks(g,c,arms);c.k=singleMIS(g,c);c.V=SCALE+3n*pow(arms?341953000000n:133746000000n,c.k);return c}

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

function axisInfo(c,a){
 if(c.width[a]!==1)return null;
 let bond=[...c.bonds[a]][0],next=(bond+1)%4, ep=[[],[]],st=[];
 const project=v=>P.id(G.coords(v).filter((_,i)=>i!==a));
 for(let i=0;i<8;i++){let v=c.path[i],w=c.path[(i+1)%8],x=G.coords(v)[a],y=G.coords(w)[a];if(x!==y){st.push(project(v));continue}let k=x===bond?0:1;ep[k].push(P.eid(project(v),project(w)))}
 let pm=ep.map(es=>es.reduce((s,e)=>s^(1n<<BigInt(e)),0n)),caps=[];
 if(st.length===2){let dx=P.coords(st[0]),dy=P.coords(st[1]),d=dx.reduce((s,x,i)=>s+Math.min((x-dy[i]+4)%4,(dy[i]-x+4)%4),0); for(let es of ep){let k=es.length;let cap=({1:{1:.440,3:.321,5:.272},2:{2:.339,4:.260},3:{3:.187}})[d]?.[k];if(!cap)throw Error('endpoint '+d+':'+k);caps.push(fr(cap))}}
 else if(st.length===4){for(let es of ep){if(es.length!==2)throw Error('four-cross arity');caps.push(P.conf[es[0]]&(1n<<BigInt(es[1]))?1187000000000n:696000000000n)}}
 else throw Error('cross number');
 return {a,bond,st,pm,caps}
}
function temporalk(st){let count=new Map();for(let v of st)count.set(v,(count.get(v)||0)+1);let vs=[...count].filter(([v,n])=>n===1).map(([v])=>v);let best=0;for(let m=0;m<1<<vs.length;m++){let k=0,good=true;for(let i=0;i<vs.length;i++)if(m>>i&1){k++;for(let j=0;j<i;j++)if(m>>j&1&&P.adj[vs[i]].includes(vs[j]))good=false}if(good&&k>best)best=k}return best}
const temcap=(st,amp)=>BigInt(amp)*pow(658048000000n,temporalk(st));
const min=(a,b)=>a<b?a:b;
function setup(c){prepare(G,c,true);c.axis=Array.from({length:3},(_,a)=>axisInfo(c,a));let mean=c.par.includes('1')?0n:div(2n*c.ms[0].p*SCALE,M);if(mean){for(let A of c.axis){if(A?.st.length!==2)continue;let v=2n*low(A.st,A.pm[0],A.pm[1])+3100000000n+min(53000000000n,mul(48460000000n,temcap(A.st,2))+50000000n);if(v<mean)mean=v}}c.mean=mean;return c}
function sq(x){return mul(x,x)}
function reference(A,B){let st=[...A.st,...B.st];return 4n*low(st,A.pm[0]^B.pm[0],A.pm[1]^B.pm[1])+6200000000n+min(78000000000n,mul(48460000000n,temcap(st,4))+50000000n)}
function cov(a,b){
 let z=local(a,b);
 for(let i=0;i<3;i++){let A=a.axis[i],B=b.axis[i];if(!A||!B)continue;let dist=(A.bond-B.bond+4)%4,v;
 if(dist===0){if(A.st.length!==2||B.st.length!==2)continue;v=reference(A,B)+mul(a.mean,b.mean)}
 else if(dist===1)v=mul(A.caps[1],B.caps[0])+13184010000n;
 else if(dist===3)v=mul(A.caps[0],B.caps[1])+13184010000n;
 else v=mul(14500000000n,mul(A.caps[0],B.caps[1])+mul(A.caps[1],B.caps[0]))+13184010000n;
 let s=sq(v);if(s<z)z=s;
 }return z
}

function refRows(){
 let all=C2.map(c=>prepare(P,c,false)),out={};
 for(let c of all){let row=0n,hs=0n;for(let b of all)if(c.par===b.par){let z=local(c,b);row+=rt(z*SCALE);hs+=z}let a=out[c.par]||(out[c.par]={max:0n,hs:0n,n:0});if(row>a.max)a.max=row;a.hs+=hs;a.n++}
 return out
}
function width2(c,a){let b=[...c.bonds[a]],lo=b.find(x=>b.includes((x+1)%4)),hi=(lo+2)%4;
 let e=[0,0,0],p=G.coords;
 for(let i=0;i<8;i++){let x=p(c.path[i])[a],y=p(c.path[(i+1)%8])[a];if(x===y)e[(x-lo+4)%4]++}
 let cap=k=>[0n,670000000000n,339000000000n,500000000000n][k];if(!cap(e[0])||!cap(e[2]))throw Error('bad width2 '+c.path+' '+a+' '+e+' '+lo);
 return [cap(e[0]),cap(e[2])]
}
const sectors={
 '0':{m:112n,A:4071000000000n,refHS:631n},
 '1':{m:168n,A:5452000000000n,refHS:1481n},
 '2':{m:248n,A:5850000000000n,refHS:2572n}
};
function groups(c,a){let w=c.width[a],p=sectors[String(c.par.replace(/0/g,'').length)],m=p.m,A=p.A,sm=rt(m*SCALE*SCALE),r=14500000000n,sd=1059000000000n;
 if(w===0)return m*(2n*sq(16400000000n)+sq(480000000n));
 if(w===3||w===4)return 4n*m*sq(1121000000000n); // compatible winding orientation excludes width4
 let cap=w===1?axisInfo(c,a).caps:width2(c,a),mx=cap[0]>cap[1]?cap[0]:cap[1],mn=cap[0]<cap[1]?cap[0]:cap[1];
 let rem=w===1?98000000n:6594000000n;
 let row=sq(mul(A,cap[0])+mul(sm,rem))+sq(mul(A,cap[1])+mul(sm,rem));
 if(w===1){row+=2n*m*sq(mul(mul(r+sq(r),sd),mx)+194000000n)}
 else {row+=sq(mul(A,mn)+mul(sm,rem));row+=m*sq(mul(mul(2n*r,sd),mx)+13187000000n)}
 return row
}
function planarSums(){let self={},cross={};for(let k of ['0','1','2']){let p=sectors[k];self[k]=BigInt(k==='0'?12:k==='1'?24:12)*p.refHS*SCALE;cross[k]=0n}
 for(let c of C){let k=String(c.par.replace(/0/g,'').length),planar=c.width.some(x=>x===0);for(let a=0;a<3;a++)if(c.par[a]==='0'){let v=groups(c,a);if(planar)self[k]+=v;else cross[k]+=v}}
 return {self,cross}
}

function groupCaps(c,a){let w=c.width[a],p=sectors[String(c.par.replace(/0/g,'').length)],m=p.m,A=p.A,sm=rt(m*SCALE*SCALE),r=14500000000n,sd=1059000000000n;
 if(w===0){let at=G.coords(c.path[0])[a];return Array.from({length:4},(_,b)=>b===at?null:m*sq((b-at+4)%4===2?480000000n:16400000000n))}
 if(w>=3)return Array(4).fill(m*sq(1121000000000n));
 let cap=w===1?axisInfo(c,a).caps:width2(c,a),mx=cap[0]>cap[1]?cap[0]:cap[1],mn=cap[0]<cap[1]?cap[0]:cap[1];
 let rem=w===1?98000000n:6594000000n;
 const lo=w===1?[...c.bonds[a]][0]:[...c.bonds[a]].find(x=>c.bonds[a].has((x+1)%4));let out=Array(4).fill(0n);
 const val=n=>sq(mul(A,n)+mul(sm,rem));
 out[lo]=val(cap[1]);out[(lo+w)%4]=val(cap[0]);
 if(w===1){out[(lo+2)%4]=out[(lo+3)%4]=m*sq(mul(mul(r+sq(r),sd),mx)+194000000n)}
 else {out[(lo+1)%4]=val(mn);out[(lo+3)%4]=m*sq(mul(mul(2n*r,sd),mx)+13187000000n)}
 return out
}
function refinedPlanar(){
 let Cpl=C.filter(c=>c.width.some(x=>x===0)).map(setup),O=orbits().map(setup),buckets=new Map();
 for(let c of Cpl){let a=c.width.findIndex(x=>x===0),b=G.coords(c.path[0])[a],key=[c.par,a,b].join(',');if(!buckets.has(key))buckets.set(key,[]);buckets.get(key).push(c)}
 let self={},cross={};for(let k of ['0','1','2']){let p=sectors[k];self[k]=BigInt(k==='0'?12:k==='1'?24:12)*p.refHS*SCALE;cross[k]=0n}
 for(let c of O){let k=String(c.par.replace(/0/g,'').length),planar=c.width.some(x=>x===0),total=0n;
 for(let a=0;a<3;a++)if(c.par[a]==='0'){let cap=groupCaps(c,a);for(let b=0;b<4;b++){if(cap[b]===null)continue;let row=0n;for(let d of buckets.get([c.par,a,b].join(','))||[])row+=cov(c,d);total+=row<cap[b]?row:cap[b]}}
 if(planar)self[k]+=BigInt(c.orb)*total;else cross[k]+=BigInt(c.orb)*total;
 console.log([c.path,c.par,c.orb,String(total)]);
 }return {self,cross}
}


function orbit2(cs){let lookup=new Map(cs.map(c=>[keymask(c),c])),used=new Set(),out=[];for(let c of cs){if(used.has(keymask(c)))continue;let orb=new Set();for(let t=0;t<16;t++)for(let p of [[0,1],[1,0]])for(let signs=0;signs<4;signs++){let z=P.coords(t),path=c.path.map(v=>{let x=P.coords(v);return P.id(p.map((a,k)=>(z[k]+((signs>>k)&1?-1:1)*x[a]+4)%4))});let m=keymask(P.cycle(path));if(!lookup.has(m))throw Error('missing sym');orb.add(m)}for(let m of orb)used.add(m);out.push({...c,orb:orb.size})}return out}
function do10(){
let C10=P.cycles(10).map(c=>prepare(P,c,false)),O10=orbit2(C10).map(c=>prepare(P,c,false)),out={};
for(let c of C10){c.mean=c.par.includes('1')?0n:min(2n*pow(433128000000n,c.k),2n*f(c.mask))}
for(let c of O10){c.mean=c.par.includes('1')?0n:min(2n*pow(433128000000n,c.k),2n*f(c.mask));let row=0n,hs=0n;for(let b of C10)if(c.par===b.par){let z=min(local(c,b),sq(4n*f(c.mask^b.mask)+mul(c.mean,b.mean)));row+=rt(z*SCALE);hs+=z}let k=String(c.par.replace(/0/g,'').length),a=out[k]||(out[k]={max:0n,hs:0n,n:0});if(row>a.max)a.max=row;a.hs+=hs*BigInt(c.orb);a.n+=c.orb}out['1'].hs/=2n;out['1'].n/=2;
return {out,orbits:O10.length,all:C10.length}
}

const O=do10();console.log(JSON.stringify(O,(_,v)=>typeof v==='bigint'?v.toString():v));
const res={};for(let k of ['0','1','2']){let a=O.out[k],m=BigInt(a.n),sp=k==='0'?2164000000000n:2000000000000n,dh=rt(m*mul(sq(sp),587000000n)*SCALE),rop=rt(a.max*SCALE),h4=m*mul(1044000n,sq(sp));let op=sq(rop+dh)+h4,hs=sq(rt(a.hs*SCALE)+2n*mul(rop,dh)+sq(dh)+h4);let count=BigInt(k==='0'?4992:k==='1'?11136:9216),planeCount=BigInt(k==='1'?24:12),perp=BigInt(k==='0'?8:k==='1'?4:0);let row=m*(2n*sq(16400000000n)+sq(480000000n))+perp*mul(op,1121000000000n);let tot=planeCount*hs+count*row;let weighted=div(tot*1201n**20n,5000n**20n);res[k]={op,hs,row,tot,weighted}};console.log(JSON.stringify(res,(_,v)=>typeof v==='bigint'?v.toString():v));
let C10=G.cycles(10),counts={};for(let c of C10){let k=c.par.replace(/0/g,'').length+':'+c.width.filter(x=>x>0).length;counts[k]=(counts[k]||0)+1}console.log(JSON.stringify({n:C10.length,counts}));
