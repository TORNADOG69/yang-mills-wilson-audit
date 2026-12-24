
const xyz=v=>[v%4,(v>>2)%4,v>>4],id=(x,y,z)=>((x+4)%4)+4*((y+4)%4)+16*((z+4)%4),key=(a,b)=>Math.min(a,b)*64+Math.max(a,b),E=[],adj=Array.from({length:64},()=>[]),Eid=new Map;
for(let v=0;v<64;v++)for(let a=0;a<3;a++){let p=xyz(v);p[a]++;let w=id(...p),i=E.length;E.push([v,w,a]);Eid.set(key(v,w),i);adj[v].push([w,i]);adj[w].push([v,i])}
const bm=e=>1n<<BigInt(e),mask=es=>es.reduce((m,e)=>m|bm(e),0n),pop=x=>{let n=0;while(x){x&=x-1;n++}return n},assert=(x,m)=>{if(!x)throw Error(m)},Q=10n**24n,ce=(a,b)=>(a+b-1n)/b,cp=s=>{let[a,b=""]=String(s).split(".");return BigInt(a||0)*Q+BigInt(b.padEnd(24,"0"))},cm=(a,b)=>ce(a*b,Q),pow=(a,n)=>{let z=Q;while(n--)z=cm(z,a);return z},min=(a,b)=>a<b?a:b;
const Cf=E.map((x,i)=>bm(i));for(let x=0;x<64;x++)for(let i=0;i<3;i++)for(let j=i+1;j<3;j++){let z=xyz(x),a=z.slice(),b=z.slice(),c=z.slice();a[i]++;b[j]++;c[i]++;c[j]++;let ed=[[x,id(...a)],[id(...a),id(...c)],[id(...c),id(...b)],[id(...b),x]].map(([u,v])=>Eid.get(key(u,v))),m=mask(ed);for(let e of ed)Cf[e]|=m}
const perms=[[0,1,2],[0,2,1],[1,0,2],[1,2,0],[2,0,1],[2,1,0]],rot=[],shift=[];for(let p of perms)for(let b=0;b<8;b++){let V=Array.from({length:64},(_,v)=>id(...p.map((i,j)=>((b>>j)&1?-1:1)*xyz(v)[i])));rot.push(E.map(([u,v])=>Eid.get(key(V[u],V[v]))))}
for(let t=0;t<64;t++){let x=xyz(t),V=Array.from({length:64},(_,v)=>id(...xyz(v).map((z,i)=>z+x[i])));shift.push(E.map(([u,v])=>Eid.get(key(V[u],V[v]))))}
const charge=es=>es.reduce((q,e)=>{let[u,v,a]=E[e];return q^(xyz(u)[a]===3&&xyz(v)[a]===0?1<<a:0)},0);
let D1=cp(".576"),D2=cp(".499"),R2=cp(".275"),r1=cp(".2402"),r2sup=cp(".341953");
const F=[0,539,539,545,550,555,560,564,567,571,574,576].map(x=>BigInt(x)*Q/1000n),A2=[0,216,228,239,246,252,257,262,266,269,272,275].map(x=>BigInt(x)*Q/1000n),P2=[0,482,483,484,485,486,487,488,488,489,490,490].map(x=>BigInt(x)*Q/1000n);
function sqt(x){let l=0n,h=Q;while(h*h<x*Q)h*=2n;while(h-l>1n){let m=(h+l)/2n;if(m*m>=x*Q)h=m;else l=m;}return h}
function atten(s,p){if(!s&&!p)return Q;let best=Q;if(!p)return pow(F[s],s);if(!s)return pow(P2[p],p);for(let i=s;i<=11;i++)for(let j=p;j<=11;j++)if(s*j+p*i<=i*j)best=min(best,cm(pow(F[i],s),pow(P2[j],p)));return best;}

function maskData(es){let n=es.length,local=es.map(e=>es.reduce((s,f,j)=>s+((Cf[e]&bm(f))?1<<j:0),0)),N=1<<n,valid=[],raw=0,at=Array(N).fill(null),best=Array(N).fill(Q);at[0]=Q;
for(let m=0;m<N;m++){let singles=0,pairs=0,ok=true;for(let i=0;i<n;i++)if(m>>i&1){let d=pop(local[i]&m)-1;if(d>1){ok=false;break}if(d===1)pairs++;else singles++;}if(!ok)continue;assert(pairs%2===0,"pair blocks");if(pairs===0)raw=Math.max(raw,singles);let a=atten(singles,pairs/2);at[m]=a;best[m]=a;valid.push({m,a});}
for(let i=0;i<n;i++)for(let m=0;m<N;m++)if(m>>i&1)best[m]=min(best[m],best[m^(1<<i)]);
return {valid,best,V:Q+3n*pow(A2[raw],raw),raw};
}

function loops(L){let out=[];for(let v=0;v<64;v++){function dfs(x,vs,es){if(es.length===L-1){let e=Eid.get(key(x,v));if(e!==undefined&&es[0]<e)out.push(es.concat(e));return}for(let[w,e] of adj[x])if(w>v&&!(vs&(1n<<BigInt(w))))dfs(w,vs|(1n<<BigInt(w)),es.concat(e))}dfs(v,1n<<BigInt(v),[])}return out}
const sq=x=>cm(x,x);
function pairBound(A,B,da,db,exA,exB,forbid){let z=min(cm(da.V,db.V),min(4n*cm(sq(da.best[exA]),db.V),4n*cm(sq(db.best[exB]),da.V)));
for(let {m,a} of da.valid)if(!(m&~exA)){let b=db.best[exB&~forbid[m]];z=min(z,16n*sq(cm(a,b)))}return z}
function geometry(A,B){let ma=mask(A),mb=mask(B),exA=0,exB=0;for(let i=0;i<A.length;i++)if(!(mb&bm(A[i])))exA|=1<<i;for(let j=0;j<B.length;j++)if(!(ma&bm(B[j])))exB|=1<<j;let conf=A.map(e=>B.reduce((s,f,j)=>s+((Cf[e]&bm(f))?1<<j:0),0)),forbid=new Uint16Array(1<<A.length);for(let m=1;m<forbid.length;m++){let t=m&-m,j=31-Math.clz32(t);forbid[m]=forbid[m^t]|conf[j]}return {exA,exB,forbid}}

const pla=[];for(let x=0;x<64;x++)for(let i=0;i<3;i++)for(let j=i+1;j<3;j++){let z=xyz(x),a=z.slice(),b=z.slice(),c=z.slice();a[i]++;b[j]++;c[i]++;c[j]++;let ed=[[x,id(...a)],[id(...a),id(...c)],[id(...c),id(...b)],[id(...b),x]].map(([u,v])=>Eid.get(key(u,v)));pla.push(ed)}
let sixClass=new Map;for(let p=0;p<pla.length;p++)for(let q=0;q<p;q++){let c=pla[p].filter(e=>pla[q].includes(e));if(c.length!==1)continue;let b=mask(pla[p])^mask(pla[q]),axis=E[c[0]][2],key=b.toString();if(sixClass.has(key)&&sixClass.get(key)!==axis)throw Error("ambiguous temporal axis");sixClass.set(key,axis)}
function subgroup6(B,q){if(q){let used=[0,1,2].filter(a=>B.some(e=>E[e][2]===a));if(used.length!==2)throw Error("charged6 plane");let d=[0,1,2].find(a=>!used.includes(a)),coords=new Set(B.flatMap(e=>[xyz(E[e][0])[d],xyz(E[e][1])[d]]));if(coords.size!==1)throw Error("plane");return d*4+[...coords][0];}
let a=sixClass.get(mask(B).toString()),t=a===undefined?3:a,ax=t===3?0:t;let coords=new Set(B.filter(e=>E[e][2]===ax).map(e=>xyz(E[e][0])[ax]));if(coords.size!==1)throw Error("thin bond "+B);return t*4+[...coords][0]}
function sqrtQ(x){let l=0n,h=Q;while(h*h<x*Q)h*=2n;while(h-l>1n){let m=(h+l)/2n;if(m*m>=x*Q)h=m;else l=m}return h}
const rate=cp(".0145"),h2=cp(".000824"),h3=cp(".00001195"),h4=cp(".000000174");
function subOp6(stats,rank){let total=0n;
if(!rank){for(let t=0;t<4;t++){let best=0n,d2=sq(cp(t===3?".252":".212")),same=cp(t===3?"6.745":"5.298"),therm=16n*(h2+sq(h3));for(let a=0;a<4;a++){let ni=stats.N[t*4+a];if(!ni)continue;let row=min(same,stats.V[t*4+a]);for(let b=0;b<4;b++){let nj=stats.N[t*4+b];if(a===b||!nj)continue;let c=(a-b+4)%4===2?2n*cm(rate,d2)+therm:d2+therm;row+=cm(sqrtQ(BigInt(ni*nj)*Q),c)}if(row>best)best=row}total+=best}}
else{let kv=cp("3.462");for(let t=0;t<3;t++){let best=0n;for(let a=0;a<4;a++){let ni=stats.N[t*4+a];if(!ni)continue;let row=min(cp("3.464"),stats.V[t*4+a]);for(let b=0;b<4;b++){let nj=stats.N[t*4+b];if(a===b||!nj)continue;let op=(a-b+4)%4===2?2n*cm(kv,sq(rate)):cm(kv,rate+cm(sq(rate),rate));row+=op+4n*cm(sqrtQ(BigInt(ni*nj)*Q),h4)}if(row>best)best=row}total+=best}}return total}

function axInfo(es,L,grp,q){
let out=[];
for(let a=0;a<3;a++){let bonds=new Set(es.filter(e=>E[e][2]===a).map(e=>xyz(E[e][0])[a]));if(!bonds.size){let v=xyz(E[es[0]][0])[a];out.push({w:0,bond:v,cap:cp("2")});continue}if(bonds.size!==1){out.push({w:2});continue}let b=[...bonds][0],cap=cp("2");
if(L===4)cap=cp(".109636");
else if(L===6&&!q&&(grp/4|0)===a)cap=cp(".212");
else if(L===6&&!q&&(grp/4|0)===3&&a===0)cap=cp(".252");
else if(L===8){let trans=es.filter(e=>E[e][2]===a),sp=[0,0];for(let e of es)if(E[e][2]!==a){let x=xyz(E[e][0])[a];if(x!==b&&x!==(b+1)%4)throw Error("thin support");sp[x===b?0:1]++}if(trans.length===2){let p=xyz(E[trans[0]][0]),r=xyz(E[trans[1]][0]),d=p.reduce((z,x,i)=>z+(i===a?0:Math.min((x-r[i]+4)%4,(r[i]-x+4)%4)),0),v=({1:{1:".440",3:".321",5:".272"},2:{2:".339",4:".260"},3:{3:".187"}})[d];if(!v||!v[sp[0]]||!v[sp[1]])throw Error("thin caps");cap=max(cp(v[sp[0]]),cp(v[sp[1]]))}
else if(trans.length===4){cap=cp("1.187")}else throw Error("thin cross");}
out.push({w:1,bond:b,cap})}return out
}
function transferCap(a,b){let v=4n*Q;for(let i=0;i<3;i++){let A=a[i],B=b[i];if(A.w===2||B.w===2)continue;let p,q,H,mean;
if(A.w===1&&B.w===1){let d=(A.bond-B.bond+4)%4;if(!d)continue;p=d-1;q=3-d;H=h2;mean=h3;}
else if(A.w===0&&B.w===0){let d=(A.bond-B.bond+4)%4;if(!d)continue;p=d;q=4-d;H=h4;mean=h4;}
else{let X=A.w===0?A:B,Y=A.w===1?A:B;p=(X.bond-Y.bond-1+4)%4;q=3-p;H=h3;mean=h3;}
let cap=cm(cm(A.cap,B.cap),pow(rate,p)+pow(rate,q))+16n*H+16n*sq(mean);v=min(v,cap);}
return sq(v)}
const max=(a,b)=>a>b?a:b;
const H=loops(8),low=[loops(4),loops(6)],Ldata=low.map(ls=>ls.map(B=>({B,q:charge(B),db:maskData(B),grp:B.length===6?subgroup6(B,charge(B)):0,axis:axInfo(B,B.length,B.length===6?subgroup6(B,charge(B)):0,charge(B))})));assert(H.length===39840&&low[0].length===240&&low[1].length===2560,"counts "+[H.length,...low.map(x=>x.length)]);
let seen=new Set,reps=[],hmap=new Map(H.map(A=>[mask(A).toString(),A]));for(let [key,A]of hmap){if(seen.has(key))continue;let all=new Set;for(let r of rot){let a=A.map(e=>r[e]);for(let t of shift)all.add(mask(a.map(e=>t[e])).toString())}for(let k of all){assert(hmap.has(k),"orbit missing");seen.add(k)}reps.push({A,n:all.size,q:charge(A)})}assert(reps.length===35&&seen.size===39840,"orbit count");
let result={},raw={},pair={},eta=[{0:cp("1.517"),1:cp("1.26")},{0:cp("71.12"),1:cp("7.136")}];
for(let {A,n,q}of reps){let da=maskData(A),rank=pop(q),AA=axInfo(A,8,0,q);if(rank>1)continue;for(let ell of [0,1]){let L=ell?6:4,eta0=eta[ell][rank],rows=[];
for(let {B,q:qb,db,grp,axis}of Ldata[ell]){if(qb!==q)continue;let {exA,exB,forbid}=geometry(A,B),pc=min(pairBound(A,B,da,db,exA,exB,forbid),transferCap(AA,axis));rows.push({touch:((1<<A.length)-1)^exA,V:db.V,pc,grp});}
let ptotal=rows.reduce((z,x)=>z+x.pc,0n),best=min(ptotal,cm(eta0,da.V));for(let {m}of da.valid){let g=new Map;for(let row of rows){let j=m&row.touch,a=g.get(j)||{v:0n,p:0n,N:Array(16).fill(0),V:Array(16).fill(0n)};a.v+=row.V;a.p+=row.pc;a.N[row.grp]++;a.V[row.grp]+=row.V;g.set(j,a)}let s=0n;for(let [j,o]of g){let am=da.best[m&~j],forecast=min(da.V,4n*sq(am)),op=min(eta0,o.v);if(ell)op=min(op,subOp6(o,rank));s+=min(o.p,cm(op,forecast))}best=min(s,best);}
let k=L+":"+rank;result[k]=(result[k]||0n)+BigInt(n)*cm(pow(r1,L+8),best);pair[k]=(pair[k]||0n)+BigInt(n)*cm(pow(r1,L+8),ptotal);raw[k]=(raw[k]||0n)+BigInt(n);
}}for(let k of Object.keys(result))if(k.endsWith(":1")){result[k]=ce(result[k],3n);pair[k]=ce(pair[k],3n)}
return {result,pair,raw,reps:reps.length,counts:[H.length,...low.map(x=>x.length)]};

