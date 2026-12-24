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



const L=16, POP=Uint8Array.from({length:1<<L},(_,x)=>x.toString(2).replace(/0/g,'').length),CF=G.conf.map(m=>Uint8Array.from({length:192},(_,e)=>Number((m>>BigInt(e))&1n)));
const PERM=[[0,1,2],[0,2,1],[1,0,2],[1,2,0],[2,0,1],[2,1,0]];
const ADD=new Uint8Array(4096),DIF=new Uint8Array(4096);for(let a=0;a<64;a++)for(let b=0;b<64;b++){let x=G.coords(a),y=G.coords(b);ADD[a*64+b]=G.id(x.map((z,i)=>(z+y[i])%4));DIF[a*64+b]=G.id(x.map((z,i)=>(z-y[i]+4)%4))}
const ROT=[];for(let p of PERM)for(let sign=0;sign<8;sign++){let vm=new Uint8Array(64),em=new Uint8Array(192),ax=new Uint8Array(3);for(let i=0;i<3;i++)ax[p[i]]=i;for(let v=0;v<64;v++){let x=G.coords(v);vm[v]=G.id(p.map((a,k)=>((sign>>k&1?-x[a]:x[a])+4)%4))}for(let e=0;e<192;e++){let v=e/3|0,a=e%3;em[e]=G.eid(vm[v],vm[G.shift(v,a,1)])}ROT.push({vm,em,ax})}
const BIT=Array.from({length:192},(_,e)=>1n<<BigInt(e));
function optMask(es){let cm=new Uint16Array(L);for(let i=0;i<L;i++){cm[i]|=1<<i;for(let j=0;j<i;j++)if(CF[es[i]][es[j]]){cm[i]|=1<<j;cm[j]|=1<<i}}
 function best(mask){if(!mask)return 0;let out=0,v=-1,max=0;for(let z=mask;z;){let b=z&-z,i=31-Math.clz32(b),deg=POP[cm[i]&mask];z^=b;if(deg===1){mask^=b;out|=b}else if(deg>max){max=deg;v=i}}if(v<0)return out;let a=(1<<v)|best(mask&~cm[v]),b=best(mask&~(1<<v));return out|(POP[a]>=POP[b]?a:b)}
 return best((1<<L)-1)
}



function normalizedOrbitMoments(rowCB=null,onlyRows=false){
 const groups=new Map(),word=new Uint8Array(L),es=new Uint8Array(L),vis=new Uint8Array(64),ds=[0,0,0];vis[0]=1;
 const dist=Uint8Array.from({length:64},(_,v)=>G.coords(v).reduce((s,x)=>s+Math.min(x,4-x),0));
 let nrep=0,nloop=0,ncand=0,by={},normCounts={};
 const PI=new Uint16Array(384*384);for(let i=0;i<384;i++)for(let j=0;j<384;j++){let t=i>>6,u=j>>6,v=i&63,w=j&63;PI[i*384+j]=(t*6+u)*64+DIF[w*64+v]}
 const amap=new Int8Array(3),flip=new Int8Array(3);
 function cmp(start,rev){amap.fill(-1);let used=0;for(let j=0;j<L;j++){let pos=rev?start-j:start+j;if(pos<0)pos+=L;if(pos>=L)pos-=L;let d=word[pos]^(rev?1:0),a=d>>1,b=d&1;if(amap[a]<0){amap[a]=used++;flip[a]=b}let z=2*amap[a]+(b^flip[a]);if(z!==word[j])return z<word[j]?-1:1}return 0}

 const Astart=new Uint8Array((L+1)*L),Amap=new Uint8Array((L+1)*L),Aflip=new Uint8Array((L+1)*L),Aused=new Uint8Array((L+1)*L),An=new Uint8Array(L+1);
 function admissiblePrefix(j,d){
  word[j]=d;if(j===0){An[1]=0;return true}
  const a=d>>1,b=d&1,prev=j*L,now=(j+1)*L;let n=0;
  for(let i=0;i<An[j];i++){let s=Astart[prev+i],m=Amap[prev+i],f=Aflip[prev+i],u=Aused[prev+i],x=(m>>(2*a))&3;if(!x){x=++u;m|=x<<(2*a);if(b)f|=1<<a}
   let z=2*(x-1)+(b^((f>>a)&1)),target=word[j-s];if(z<target)return false;if(z===target){Astart[now+n]=s;Amap[now+n]=m;Aflip[now+n]=f;Aused[now+n]=u;n++}
  }
  Astart[now+n]=j;Amap[now+n]=1<<(2*a);Aflip[now+n]=b<<a;Aused[now+n]=1;An[j+1]=n+1;
  // Reverse segment ending at newest edge: any smaller available prefix rules out canonicality regardless of unseen suffix.
  let m=0,f=0,u=0;
  for(let i=0;i<=j;i++){let x=word[j-i]^1,a=x>>1,b=x&1,k=(m>>(2*a))&3;if(!k){k=++u;m|=k<<(2*a);if(b)f|=1<<a}let z=2*(k-1)+(b^((f>>a)&1));if(z<word[i])return false;if(z>word[i])break}
  return true
 }

 function rep(used){ncand++;let stab=0;for(let rev=0;rev<2;rev++)for(let i=0;i<L;i++){let a=cmp(i,rev);if(a<0)return;if(a===0)stab++}
 let unused=[1,2,8,48][3-used],orb=3072/(stab*unused);if(!Number.isInteger(orb)||orb<1)throw Error('orbit '+stab+':'+used);
 let par=0;for(let i=0;i<3;i++)if(Math.abs(ds[i]/4)%2)par|=1<<i;
 let mask=optMask(es),k=POP[mask];if(rowCB)rowCB(par,k,es,mask);if(onlyRows){nrep++;nloop+=orb;return}let key=par+':'+k,g=groups.get(key);if(!g){g={N:0,first:new Float64Array(6),second:new Float64Array(2304)};groups.set(key,g)}
 g.N+=orb;nrep++;nloop+=orb;normCounts[par]=(normCounts[par]||0)+1;
 let atoms=new Uint16Array(L+k),m=0;for(let i=0;i<L;i++){let e=es[i],a=e%3,v=e/3|0;atoms[m++]=((a+3)<<6)|v;if(mask>>i&1)atoms[m++]=(a<<6)|v}
 let f=g.first,S=g.second;for(let i=0;i<m;i++){let x=atoms[i];f[x>>6]+=orb;let b=x*384;for(let j=0;j<m;j++)S[PI[b+atoms[j]]]+=orb}
 if(nrep%100000===0)console.log(['canonical reps',L,nrep,nloop,ncand])
 }
 function dfs(v,depth,used){if(dist[v]>L-depth)return;if(depth===L-1){let d=G.adj[v].indexOf(0);if(d<0)return;let a=d>>1,b=d&1;if(a>used||a===used&&b)return;if(!admissiblePrefix(depth,d))return;es[depth]=G.eid(v,0);ds[a]+=b?-1:1;rep(used+(a===used));ds[a]-=b?-1:1;return}
 for(let d=0;d<6;d++){let a=d>>1,b=d&1;if(a>used||a===used&&b)continue;let u=G.adj[v][d];if(vis[u])continue;if(!admissiblePrefix(depth,d))continue;vis[u]=1;es[depth]=G.eid(v,u);ds[a]+=b?-1:1;dfs(u,depth+1,used+(a===used));ds[a]-=b?-1:1;vis[u]=0}}
 dfs(0,0,0);if(onlyRows)return {nrep,nloop,ncand};
 // Accumulate full signed permutations only after summing representative relative incidence.
 let full=new Map();
 for(let rot of ROT){
 let mapT=Uint8Array.from({length:6},(_,t)=>rot.ax[t%3]+(t>=3?3:0)),shift=Array.from({length:3},(_,a)=>rot.em[a]/3|0);
 let idxMap=new Uint16Array(2304);
 for(let t=0;t<6;t++)for(let u=0;u<6;u++)for(let d=0;d<64;d++){let z=ADD[rot.vm[d]*64+shift[u%3]],delta=DIF[z*64+shift[t%3]];idxMap[(t*6+u)*64+d]=(mapT[t]*6+mapT[u])*64+delta}
 for(let [key,g] of groups){let [p,k]=key.split(':').map(Number),q=0;for(let a=0;a<3;a++)if(p>>a&1)q|=1<<rot.ax[a];let kk=q+':'+k,h=full.get(kk);if(!h){h={N:0,first:new Float64Array(6),second:new Float64Array(2304)};full.set(kk,h)}
 h.N+=g.N;for(let t=0;t<6;t++)h.first[mapT[t]]+=g.first[t];for(let i=0;i<2304;i++)h.second[idxMap[i]]+=g.second[i]}
 }
 let hist={};for(let [key,g] of full){if(g.N%48)throw Error('N divisibility '+key);hist[key]=g.N/48}
 return {groups:full,nrep,nloop,ncand,hist,normCounts}
}
function exactPCmoments(groups){
 const CP=Array.from({length:6},()=>[]),CC=Array.from({length:6},()=>[]);
 for(let a=0;a<3;a++){CP[a].push([a+3,0]);CP[a+3].push([a,0]);for(let e=0;e<192;e++)if(e!==a&&CF[a][e])CC[a].push([e%3,e/3|0])}
 const out={},DP={},DC={};
 function mult(g,C){let d=new Float64Array(2304);for(let t=0;t<6;t++)for(let u=0;u<6;u++)for(let z=0;z<64;z++){let x=g.second[(t*6+u)*64+z];if(!x)continue;for(let [v,delta] of C[u])d[(t*6+v)*64+ADD[z*64+delta]]+=x}return d}
 for(let [k,g] of groups){DP[k]=mult(g,CP);DC[k]=mult(g,CC)}
 function first(a,b,C){let m=0n;for(let t=0;t<6;t++)for(let [u,d] of C[t])m+=BigInt(a.first[t])*BigInt(b.first[u]);return 64n*m}
 function second(A,B){let m=0n;for(let t=0;t<6;t++)for(let u=0;u<6;u++)for(let d=0;d<64;d++)m+=BigInt(A[(t*6+u)*64+d])*BigInt(B[(u*6+t)*64+DIF[d]]);return 64n*m}
 const den=3072n**2n;
 for(let [ka,a] of groups)for(let [kb,b] of groups){if(ka.split(':')[0]!==kb.split(':')[0])continue;let na=a.N/48,nb=b.N/48;if(!Number.isInteger(na)||!Number.isInteger(nb))throw Error('N divisibility');
 let M=[BigInt(na)*BigInt(nb)*den,first(a,b,CP),first(a,b,CC),second(DP[ka],DP[kb]),second(DP[ka],DC[kb]),second(DC[ka],DC[kb])];
 out[ka+'|'+kb]={M:M.map(String),den:String(den)}}
 return out
}


function exactSplitMoments(ag,bg){
 const CF=G.conf.map(m=>Uint8Array.from({length:192},(_,e)=>Number((m>>BigInt(e))&1n)));let ADD=new Uint8Array(4096),DIF=new Uint8Array(4096);for(let a=0;a<64;a++)for(let b=0;b<64;b++){let x=G.coords(a),y=G.coords(b);ADD[a*64+b]=G.id(x.map((z,i)=>(z+y[i])%4));DIF[a*64+b]=G.id(x.map((z,i)=>(z-y[i]+4)%4));}
 const A=Array.from({length:6},()=>[]),B=Array.from({length:6},()=>[]),C=Array.from({length:6},()=>[]);
 for(let a=0;a<3;a++){A[a].push([a+3,0]);B[a+3].push([a,0]);for(let e=0;e<192;e++)if(e!==a&&CF[a][e])C[a].push([e%3,e/3|0])}
 const mats=[A,B,C],tr=[B,A,C],out={};
 function mult(g,C){let d=new Float64Array(2304);for(let t=0;t<6;t++)for(let u=0;u<6;u++)for(let z=0;z<64;z++){let x=g.second[(t*6+u)*64+z];if(!x)continue;for(let [v,delta] of C[u]){let key=(t*6+v)*64+ADD[z*64+delta];d[key]+=x;if(!Number.isSafeInteger(d[key]))throw Error('unsafe')}}return d}
 let ap={},bp={};for(let [k,g] of ag)ap[k]=mats.map(c=>mult(g,c));for(let [k,g] of bg)bp[k]=tr.map(c=>mult(g,c));
 function first(a,b,C){let m=0n;for(let t=0;t<6;t++)for(let [u,d] of C[t])m+=BigInt(a.first[t])*BigInt(b.first[u]);return 64n*m}
 function second(A,B){let m=0n;for(let t=0;t<6;t++)for(let u=0;u<6;u++)for(let d=0;d<64;d++)m+=BigInt(A[(t*6+u)*64+d])*BigInt(B[(u*6+t)*64+DIF[d]]);return 64n*m}
 const den=3072n**2n;
 for(let [ka,a] of ag)for(let [kb,b] of bg){if(ka.split(':')[0]!==kb.split(':')[0])continue;let na=a.N/48,nb=b.N/48;if(!Number.isInteger(na)||!Number.isInteger(nb))throw Error('N');let M=[BigInt(na)*BigInt(nb)*den,...mats.map(c=>first(a,b,c))];for(let i=0;i<3;i++)for(let j=i;j<3;j++)M.push(second(ap[ka][i],bp[kb][j]));out[ka+'|'+kb]={M:M.map(String),den:String(den)}}
 return out
}
function LP(A,b,c){
 const m=b.length,n=c.length,B=new Int32Array(m),N=new Int32Array(n+1),D=Array.from({length:m+2},()=>new Float64Array(n+2)),EPS=1e-9;
 for(let i=0;i<m;i++){for(let j=0;j<n;j++)D[i][j]=A[i][j];B[i]=n+i;D[i][n]=-1;D[i][n+1]=b[i]}
 for(let j=0;j<n;j++){N[j]=j;D[m][j]=-c[j]}N[n]=-1;D[m+1][n]=1;
 function pivot(r,s){let inv=1/D[r][s];for(let i=0;i<m+2;i++)if(i!==r){let x=D[i][s]*inv;if(Math.abs(x)>1e-18)for(let j=0;j<n+2;j++)if(j!==s)D[i][j]-=D[r][j]*x}
 for(let j=0;j<n+2;j++)if(j!==s)D[r][j]*=inv;for(let i=0;i<m+2;i++)if(i!==r)D[i][s]*=-inv;D[r][s]=inv;let t=B[r];B[r]=N[s];N[s]=t}
 function simplex(phase){let x=phase===1?m+1:m;for(let it=0;it<10000;it++){let s=-1;for(let j=0;j<=n;j++){if(phase===2&&N[j]===-1)continue;if(s<0||D[x][j]<D[x][s]-EPS||Math.abs(D[x][j]-D[x][s])<=EPS&&N[j]<N[s])s=j}if(D[x][s]>=-EPS)return true;let r=-1;for(let i=0;i<m;i++)if(D[i][s]>EPS){if(r<0)r=i;else{let a=D[i][n+1]/D[i][s],b=D[r][n+1]/D[r][s];if(a<b-EPS||Math.abs(a-b)<=EPS&&B[i]<B[r])r=i}}if(r<0)return false;pivot(r,s)}return false}
 let r=0;for(let i=1;i<m;i++)if(D[i][n+1]<D[r][n+1])r=i;if(D[r][n+1]<-EPS){pivot(r,n);if(!simplex(1)||D[m+1][n+1]<-EPS||Math.abs(D[m+1][n+1])>1e-7)return null;for(let i=0;i<m;i++)if(B[i]===-1){let s=0;for(let j=1;j<=n;j++)if(D[i][j]<D[i][s]-EPS||Math.abs(D[i][j]-D[i][s])<=EPS&&N[j]<N[s])s=j;pivot(i,s)}}
 if(!simplex(2))return null;let x=new Float64Array(n);for(let i=0;i<m;i++)if(B[i]<n)x[B[i]]=D[i][n+1];return x
}

const U=10n**12n,R=658048n,R2=341953n,DEN=1000000n,ceil=(a,b)=>(a+b-1n)/b;
const V=k=>U+ceil(3n*U*R2**BigInt(k),DEN**BigInt(k));
function gg(k,l,p,q,c){let a=k-p,b=l-q,keep=Math.max(a,b,a+b-c,0);return [ceil(V(k)*V(l),U),ceil(4n*V(l)*R**BigInt(2*a),DEN**BigInt(2*a)),ceil(4n*V(k)*R**BigInt(2*b),DEN**BigInt(2*b)),ceil(16n*U*R**BigInt(2*keep),DEN**BigInt(2*keep))].reduce((x,y)=>x<y?x:y)}
function boundSplit(data,ell,kell){let total=0n,sec={},cert={},nfail=0;for(let [key,m] of Object.entries(data)){let [a,b]=key.split('|'),[q,k]=a.split(':').map(Number),l=Number(b.split(':')[1]),M=m.M.map(BigInt),den=BigInt(m.den),grid=[],g=[];
 for(let p=0;p<=k;p++)for(let q=0;q<=l;q++)for(let c=0;c<=4*Math.min(k,l);c++){grid.push([1,p,q,c,p*p,p*q,p*c,q*q,q*c,c*c]);g.push(rt(gg(k,l,p,q,c)*U))}
 let A=grid.map(z=>[...z.map(x=>-x),...z]),bb=g.map(x=>-Number(x)/1e12),obj=M.map(x=>Number(x)/Number(M[0])),cc=[...obj.map(x=>-x),...obj],x=LP(A,bb,cc),coef;
 if(!x){nfail++;coef=[g.reduce((a,b)=>a>b?a:b),...Array(9).fill(0n)]}else coef=Array.from({length:10},(_,i)=>BigInt(Math.ceil((x[i]-x[i+10])*1e12)));
 let slack=0n;for(let i=0;i<grid.length;i++){let v=g[i]-coef.reduce((s,c,j)=>s+c*BigInt(grid[i][j]),0n);if(v>slack)slack=v}coef[0]+=slack;
 for(let i=0;i<grid.length;i++)if(coef.reduce((s,c,j)=>s+c*BigInt(grid[i][j]),0n)<g[i])throw Error('grid violation');
 let cap=ceil(coef.reduce((s,c,i)=>s+c*M[i],0n),den);if(cap<0n)throw Error('negative');total+=cap;sec[q]=(sec[q]||0n)+cap;cert[key]=coef.map(String)
 }let w=x=>ceil(x*1201n**BigInt(ell+kell),5000n**BigInt(ell+kell));return {total:String(w(total)),sector:Object.fromEntries(Object.entries(sec).map(([k,v])=>[k,String(w(v))])),cert,nfail}}
function rowKernels(groups,cert){
 const CP=Array.from({length:6},()=>[]),BP=Array.from({length:6},()=>[]),CC=Array.from({length:6},()=>[]);
 for(let a=0;a<3;a++){CP[a].push([a+3,0]);BP[a+3].push([a,0]);for(let e=0;e<192;e++)if(e!==a&&CF[a][e])CC[a].push([e%3,e/3|0])}
 function right(g,C){let d=new Float64Array(2304);for(let t=0;t<6;t++)for(let u=0;u<6;u++)for(let z=0;z<64;z++){let x=g[(t*6+u)*64+z];if(!x)continue;for(let [v,delta] of C[u])d[(t*6+v)*64+ADD[z*64+delta]]+=x}return d}
 function left(C,g){let d=new Float64Array(2304);for(let t=0;t<6;t++)for(let [u,z] of C[t])for(let v=0;v<6;v++)for(let w=0;w<64;w++){let x=g[(u*6+v)*64+w];if(x)d[(t*6+v)*64+ADD[z*64+w]]+=x}return d}
 let B={}; const mats=[CP,BP,CC],tr=[BP,CP,CC];for(let [key,g] of groups){let lin=mats.map(C=>C.map(ls=>ls.reduce((s,[u,d])=>s+g.first[u],0))),r=tr.map(C=>right(g.second,C)),quad=[];for(let i=0;i<3;i++)for(let j=i;j<3;j++)quad.push(left(mats[i],r[j]));let n=g.N/48;if(!Number.isInteger(n))throw Error('N');B[key]={n,lin,quad}}
 let out={};const d=3072n*1000000n,up=x=>x<0n?x/d:(x+d-1n)/d;
 for(let [ka,a] of groups){let c0=0n,lin=Array(6).fill(0n),quad=Array(2304).fill(0n);for(let [kb,b] of Object.entries(B)){if(ka.split(':')[0]!==kb.split(':')[0])continue;let c=cert[ka+'|'+kb].map(BigInt);c0+=c[0]*BigInt(b.n)*3072n;for(let t=0;t<6;t++)for(let i=0;i<3;i++)lin[t]+=c[1+i]*BigInt(b.lin[i][t]);for(let i=0;i<2304;i++)for(let j=0;j<6;j++)quad[i]+=c[4+j]*BigInt(b.quad[j][i])}
 let cc=up(c0),ll=lin.map(up),qq=quad.map(up),abs=x=>x<0n?-x:x,lmax=ll.map(abs).reduce((x,y)=>x>y?x:y),qmax=qq.map(abs).reduce((x,y)=>x>y?x:y),worst=abs(cc)+BigInt(2*L)*lmax+BigInt(4*L*L)*qmax,safe=worst<9007199254740991n;
 out[ka]={cc:safe?Number(cc):cc,ll:safe?ll.map(Number):ll,qq:safe?qq.map(Number):qq,safe,worst:String(worst)}
 }
 return out
}
function opReplay(groups,cert){
 let kernels=rowKernels(groups,cert),max={},rows=0;const PI=new Uint16Array(384*384);for(let i=0;i<384;i++)for(let j=0;j<384;j++){let t=i>>6,u=j>>6,v=i&63,w=j&63;PI[i*384+j]=(t*6+u)*64+DIF[w*64+v]}
 const cb=(par,k,es,mask)=>{let K=kernels[par+':'+k],atoms=new Uint16Array(L+k),m=0;for(let i=0;i<L;i++){let e=es[i],a=e%3,v=e/3|0;atoms[m++]=((a+3)<<6)|v;if(mask>>i&1)atoms[m++]=(a<<6)|v}
 let v=K.cc;for(let i=0;i<m;i++){let x=atoms[i];v+=K.ll[x>>6];let b=x*384;for(let j=0;j<m;j++)v+=K.qq[PI[b+atoms[j]]]}
 if(K.safe&&!Number.isSafeInteger(v))throw Error('row overflow');v=BigInt(v);if(v<0n)throw Error('negative row');let c=par.toString(2).replace(/0/g,'').length;if(max[c]===undefined||v>max[c])max[c]=v;rows++
 };
 let R=normalizedOrbitMoments(cb,true),out={};for(let q in max)out[q]=div(max[q]*1000000n*1201n**BigInt(L),5000n**BigInt(L));return {rows,R,max,out,kernels:Object.fromEntries(Object.entries(kernels).map(([k,v])=>[k,{safe:v.safe,worst:v.worst}]))}
}
let O=normalizedOrbitMoments(),M=exactSplitMoments(O.groups,O.groups),C=boundSplit(M,L,L);console.log(JSON.stringify(opReplay(O.groups,C.cert),(_,v)=>typeof v==='bigint'?v.toString():v));
