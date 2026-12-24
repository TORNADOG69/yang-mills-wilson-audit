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



const L=18, POP=new Uint8Array(1<<L);for(let x=1;x<POP.length;x++)POP[x]=POP[x>>1]+(x&1);const CF=G.conf.map(m=>Uint8Array.from({length:192},(_,e)=>Number((m>>BigInt(e))&1n)));
const PERM=[[0,1,2],[0,2,1],[1,0,2],[1,2,0],[2,0,1],[2,1,0]];
const ADD=new Uint8Array(4096),DIF=new Uint8Array(4096);for(let a=0;a<64;a++)for(let b=0;b<64;b++){let x=G.coords(a),y=G.coords(b);ADD[a*64+b]=G.id(x.map((z,i)=>(z+y[i])%4));DIF[a*64+b]=G.id(x.map((z,i)=>(z-y[i]+4)%4))}
const ROT=[];for(let p of PERM)for(let sign=0;sign<8;sign++){let vm=new Uint8Array(64),em=new Uint8Array(192),ax=new Uint8Array(3);for(let i=0;i<3;i++)ax[p[i]]=i;for(let v=0;v<64;v++){let x=G.coords(v);vm[v]=G.id(p.map((a,k)=>((sign>>k&1?-x[a]:x[a])+4)%4))}for(let e=0;e<192;e++){let v=e/3|0,a=e%3;em[e]=G.eid(vm[v],vm[G.shift(v,a,1)])}ROT.push({vm,em,ax})}
const BIT=Array.from({length:192},(_,e)=>1n<<BigInt(e));
const cm=new Uint32Array(L);function optMask(es){cm.fill(0);for(let i=0;i<L;i++){cm[i]|=1<<i;for(let j=0;j<i;j++)if(CF[es[i]][es[j]]){cm[i]|=1<<j;cm[j]|=1<<i}}
 function best(mask){if(!mask)return 0;let out=0,v=-1,max=0;for(let z=mask;z;){let b=z&-z,i=31-Math.clz32(b),deg=POP[cm[i]&mask];z^=b;if(deg===1){mask^=b;out|=b}else if(deg>max){max=deg;v=i}}if(v<0)return out;let a=(1<<v)|best(mask&~cm[v]),b=best(mask&~(1<<v));return out|(POP[a]>=POP[b]?a:b)}
 return best((1<<L)-1)
}




const TARGET=0,MD=new Uint8Array(512);const Q=[0,1,2,3,4,5,6,7].filter(q=>q.toString(2).replace(/0/g,'').length===TARGET);
for(let x=0;x<8;x++)for(let y=0;y<8;y++)for(let z=0;z<8;z++){let a=[x,y,z],b=99;for(let q of Q){let d=0;for(let i=0;i<3;i++){let t=(q>>i&1)?4:0,r=Math.abs(a[i]-t);d+=Math.min(r,8-r)}b=Math.min(b,d)}MD[x*64+y*8+z]=b}

function normalizedOrbitMoments(){
 const groups=new Map(),gs=Array.from({length:8},()=>Array(L+1)),atoms=new Uint16Array(2*L),word=new Uint8Array(L),es=new Uint8Array(L),vis=new Uint8Array(64),ds=[0,0,0];vis[0]=1;
 const dist=Uint8Array.from({length:64},(_,v)=>G.coords(v).reduce((s,x)=>s+Math.min(x,4-x),0));
 let nrep=0,nloop=0,ncand=0,by={},normCounts={};
 const PI=new Uint16Array(384*384),PIF=new Uint8Array(384*384),REV=new Uint16Array(2304);for(let t=0;t<6;t++)for(let u=0;u<6;u++)for(let d=0;d<64;d++)REV[(t*6+u)*64+d]=(u*6+t)*64+DIF[d];for(let i=0;i<384;i++)for(let j=0;j<384;j++){let t=i>>6,u=j>>6,v=i&63,w=j&63,a=(t*6+u)*64+DIF[w*64+v],b=REV[a];PI[i*384+j]=Math.min(a,b);PIF[i*384+j]=a===b&&i!==j?2:1}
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
 if(par.toString(2).replace(/0/g,'').length!==TARGET)throw Error('target parity');let mask=optMask(es),k=POP[mask],key=par+':'+k,g=gs[par][k];if(!g){g={N:0,first:new Float64Array(6),second:new Float64Array(2304)};groups.set(key,g);gs[par][k]=g}
 g.N+=orb;nrep++;nloop+=orb;normCounts[par]=(normCounts[par]||0)+1;
 let m=0;for(let i=0;i<L;i++){let e=es[i],a=e%3,v=e/3|0;atoms[m++]=((a+3)<<6)|v;if(mask>>i&1)atoms[m++]=(a<<6)|v}
 let f=g.first,S=g.second;for(let i=0;i<m;i++){let x=atoms[i];f[x>>6]+=orb;let b=x*384;S[PI[b+x]]+=orb;for(let j=i+1;j<m;j++){let z=b+atoms[j];S[PI[z]]+=orb*PIF[z]}}
 if(nrep%100000===0)console.log(['canonical reps',L,nrep,nloop,ncand])
 }
 function dfs(v,depth,used){if(dist[v]>L-depth||MD[(ds[0]&7)*64+(ds[1]&7)*8+(ds[2]&7)]>L-depth)return;if(depth===L-1){let d=G.adj[v].indexOf(0);if(d<0)return;let a=d>>1,b=d&1;if(a>used||a===used&&b)return;if(!admissiblePrefix(depth,d))return;es[depth]=G.eid(v,0);ds[a]+=b?-1:1;if(MD[(ds[0]&7)*64+(ds[1]&7)*8+(ds[2]&7)]===0)rep(used+(a===used));ds[a]-=b?-1:1;return}
 for(let d=0;d<6;d++){let a=d>>1,b=d&1;if(a>used||a===used&&b)continue;let u=G.adj[v][d];if(vis[u])continue;if(!admissiblePrefix(depth,d))continue;vis[u]=1;es[depth]=G.eid(v,u);ds[a]+=b?-1:1;dfs(u,depth+1,used+(a===used));ds[a]-=b?-1:1;vis[u]=0}}
 dfs(0,0,0);for(let g of groups.values())for(let i=0;i<2304;i++)if(i>REV[i])g.second[i]=g.second[REV[i]];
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



let O=normalizedOrbitMoments();console.log(['D18 neutral generated',O.nrep,O.nloop,O.ncand]);
const lowGen="const SCALE=10n**12n, BIG=10n**24n;\nconst div=(a,b)=>(a+b-1n)/b;\nconst mul=(a,b,S=SCALE)=>div(a*b,S);\nconst rt=(n)=>{if(n<=1n)return n;let x=1n<<BigInt(Math.ceil(n.toString(2).length/2));for(;;){let y=(x+n/x)>>1n;if(y>=x)return x*x===n?x:x+1n;x=y}};\nconst pow=(x,n,S=SCALE)=>{let y=S;while(n--)y=mul(y,x,S);return y};\nconst fr=x=>BigInt(Math.ceil(x*1e12));\nfunction graph(d){\n let N=4**d, coords=v=>Array.from({length:d},(_,a)=>(v>>(2*a))&3), id=c=>c.reduce((s,a,i)=>s+(a<<(2*i)),0);\n function shift(v,a,s){let c=coords(v);c[a]=(c[a]+s+4)%4;return id(c)}\n let adj=Array.from({length:N},(_,v)=>Array.from({length:2*d},(_,k)=>shift(v,k>>1,k%2? -1:1)));\n const eid=(v,w)=>{let k=adj[v].indexOf(w);return k%2? w*d+(k>>1):v*d+(k>>1)};\n let face=[],conf=Array.from({length:N*d},(_,i)=>1n<<BigInt(i));\n for(let v=0;v<N;v++)for(let a=0;a<d;a++)for(let b=a+1;b<d;b++){\n let u=shift(v,a,1),w=shift(v,b,1),q=shift(u,b,1);let e=[eid(v,u),eid(v,w),eid(u,q),eid(w,q)],m=e.reduce((s,i)=>s|(1n<<BigInt(i)),0n);face.push({e,m});for(let i of e)conf[i]|=m\n }\n function cycle(path){let es=path.map((v,i)=>eid(v,path[(i+1)%path.length])),mask=es.reduce((s,e)=>s|(1n<<BigInt(e)),0n);let par=Array(d).fill(0), bonds=Array.from({length:d},()=>new Set()),nums=Array(d).fill(0);for(let i=0;i<path.length;i++){let v=path[i],w=path[(i+1)%path.length],k=adj[v].indexOf(w),a=k>>1;par[a]+=(k%2?-1:1);bonds[a].add(coords(k%2?w:v)[a]);nums[a]++}return {path,es,mask,par:par.map(x=>x===0?0:1).join(''),width:bonds.map(x=>x.size),bonds,nums};}\n function cycles(L){let out=[];for(let v=0;v<N;v++){let p=[v],seen=new Set(p);function go(w){if(p.length===L){if(adj[w].includes(v)&&p[1]<w)out.push(cycle([...p]));return}for(let z of adj[w])if(z>v&&!seen.has(z)){seen.add(z);p.push(z);go(z);p.pop();seen.delete(z)}}go(v)}return out}\n return {d,N,coords,id,shift,adj,eid,face,conf,cycle,cycles}\n}\nconst G=graph(3), P=graph(2);\n\n\n\nconst L=14, POP=new Uint8Array(1<<L);for(let x=1;x<POP.length;x++)POP[x]=POP[x>>1]+(x&1);const CF=G.conf.map(m=>Uint8Array.from({length:192},(_,e)=>Number((m>>BigInt(e))&1n)));\nconst PERM=[[0,1,2],[0,2,1],[1,0,2],[1,2,0],[2,0,1],[2,1,0]];\nconst ADD=new Uint8Array(4096),DIF=new Uint8Array(4096);for(let a=0;a<64;a++)for(let b=0;b<64;b++){let x=G.coords(a),y=G.coords(b);ADD[a*64+b]=G.id(x.map((z,i)=>(z+y[i])%4));DIF[a*64+b]=G.id(x.map((z,i)=>(z-y[i]+4)%4))}\nconst ROT=[];for(let p of PERM)for(let sign=0;sign<8;sign++){let vm=new Uint8Array(64),em=new Uint8Array(192),ax=new Uint8Array(3);for(let i=0;i<3;i++)ax[p[i]]=i;for(let v=0;v<64;v++){let x=G.coords(v);vm[v]=G.id(p.map((a,k)=>((sign>>k&1?-x[a]:x[a])+4)%4))}for(let e=0;e<192;e++){let v=e/3|0,a=e%3;em[e]=G.eid(vm[v],vm[G.shift(v,a,1)])}ROT.push({vm,em,ax})}\nconst BIT=Array.from({length:192},(_,e)=>1n<<BigInt(e));\nconst cm=new Uint32Array(L);function optMask(es){cm.fill(0);for(let i=0;i<L;i++){cm[i]|=1<<i;for(let j=0;j<i;j++)if(CF[es[i]][es[j]]){cm[i]|=1<<j;cm[j]|=1<<i}}\n function best(mask){if(!mask)return 0;let out=0,v=-1,max=0;for(let z=mask;z;){let b=z&-z,i=31-Math.clz32(b),deg=POP[cm[i]&mask];z^=b;if(deg===1){mask^=b;out|=b}else if(deg>max){max=deg;v=i}}if(v<0)return out;let a=(1<<v)|best(mask&~cm[v]),b=best(mask&~(1<<v));return out|(POP[a]>=POP[b]?a:b)}\n return best((1<<L)-1)\n}\n\n\n\nfunction normalizedOrbitMoments(){\n const groups=new Map(),gs=Array.from({length:8},()=>Array(L+1)),atoms=new Uint16Array(2*L),word=new Uint8Array(L),es=new Uint8Array(L),vis=new Uint8Array(64),ds=[0,0,0];vis[0]=1;\n const dist=Uint8Array.from({length:64},(_,v)=>G.coords(v).reduce((s,x)=>s+Math.min(x,4-x),0));\n let nrep=0,nloop=0,ncand=0,by={},normCounts={};\n const PI=new Uint16Array(384*384),PIF=new Uint8Array(384*384),REV=new Uint16Array(2304);for(let t=0;t<6;t++)for(let u=0;u<6;u++)for(let d=0;d<64;d++)REV[(t*6+u)*64+d]=(u*6+t)*64+DIF[d];for(let i=0;i<384;i++)for(let j=0;j<384;j++){let t=i>>6,u=j>>6,v=i&63,w=j&63,a=(t*6+u)*64+DIF[w*64+v],b=REV[a];PI[i*384+j]=Math.min(a,b);PIF[i*384+j]=a===b&&i!==j?2:1}\n const amap=new Int8Array(3),flip=new Int8Array(3);\n function cmp(start,rev){amap.fill(-1);let used=0;for(let j=0;j<L;j++){let pos=rev?start-j:start+j;if(pos<0)pos+=L;if(pos>=L)pos-=L;let d=word[pos]^(rev?1:0),a=d>>1,b=d&1;if(amap[a]<0){amap[a]=used++;flip[a]=b}let z=2*amap[a]+(b^flip[a]);if(z!==word[j])return z<word[j]?-1:1}return 0}\n\n const Astart=new Uint8Array((L+1)*L),Amap=new Uint8Array((L+1)*L),Aflip=new Uint8Array((L+1)*L),Aused=new Uint8Array((L+1)*L),An=new Uint8Array(L+1);\n function admissiblePrefix(j,d){\n  word[j]=d;if(j===0){An[1]=0;return true}\n  const a=d>>1,b=d&1,prev=j*L,now=(j+1)*L;let n=0;\n  for(let i=0;i<An[j];i++){let s=Astart[prev+i],m=Amap[prev+i],f=Aflip[prev+i],u=Aused[prev+i],x=(m>>(2*a))&3;if(!x){x=++u;m|=x<<(2*a);if(b)f|=1<<a}\n   let z=2*(x-1)+(b^((f>>a)&1)),target=word[j-s];if(z<target)return false;if(z===target){Astart[now+n]=s;Amap[now+n]=m;Aflip[now+n]=f;Aused[now+n]=u;n++}\n  }\n  Astart[now+n]=j;Amap[now+n]=1<<(2*a);Aflip[now+n]=b<<a;Aused[now+n]=1;An[j+1]=n+1;\n  // Reverse segment ending at newest edge: any smaller available prefix rules out canonicality regardless of unseen suffix.\n  let m=0,f=0,u=0;\n  for(let i=0;i<=j;i++){let x=word[j-i]^1,a=x>>1,b=x&1,k=(m>>(2*a))&3;if(!k){k=++u;m|=k<<(2*a);if(b)f|=1<<a}let z=2*(k-1)+(b^((f>>a)&1));if(z<word[i])return false;if(z>word[i])break}\n  return true\n }\n\n function rep(used){ncand++;let stab=0;for(let rev=0;rev<2;rev++)for(let i=0;i<L;i++){let a=cmp(i,rev);if(a<0)return;if(a===0)stab++}\n let unused=[1,2,8,48][3-used],orb=3072/(stab*unused);if(!Number.isInteger(orb)||orb<1)throw Error('orbit '+stab+':'+used);\n let par=0;for(let i=0;i<3;i++)if(Math.abs(ds[i]/4)%2)par|=1<<i;\n let mask=optMask(es),k=POP[mask],key=par+':'+k,g=gs[par][k];if(!g){g={N:0,first:new Float64Array(6),second:new Float64Array(2304)};groups.set(key,g);gs[par][k]=g}\n g.N+=orb;nrep++;nloop+=orb;normCounts[par]=(normCounts[par]||0)+1;\n let m=0;for(let i=0;i<L;i++){let e=es[i],a=e%3,v=e/3|0;atoms[m++]=((a+3)<<6)|v;if(mask>>i&1)atoms[m++]=(a<<6)|v}\n let f=g.first,S=g.second;for(let i=0;i<m;i++){let x=atoms[i];f[x>>6]+=orb;let b=x*384;S[PI[b+x]]+=orb;for(let j=i+1;j<m;j++){let z=b+atoms[j];S[PI[z]]+=orb*PIF[z]}}\n if(nrep%10000===0)console.log(['canonical reps',L,nrep,nloop,ncand])\n }\n function dfs(v,depth,used){if(dist[v]>L-depth)return;if(depth===L-1){let d=G.adj[v].indexOf(0);if(d<0)return;let a=d>>1,b=d&1;if(a>used||a===used&&b)return;if(!admissiblePrefix(depth,d))return;es[depth]=G.eid(v,0);ds[a]+=b?-1:1;rep(used+(a===used));ds[a]-=b?-1:1;return}\n for(let d=0;d<6;d++){let a=d>>1,b=d&1;if(a>used||a===used&&b)continue;let u=G.adj[v][d];if(vis[u])continue;if(!admissiblePrefix(depth,d))continue;vis[u]=1;es[depth]=G.eid(v,u);ds[a]+=b?-1:1;dfs(u,depth+1,used+(a===used));ds[a]-=b?-1:1;vis[u]=0}}\n dfs(0,0,0);for(let g of groups.values())for(let i=0;i<2304;i++)if(i>REV[i])g.second[i]=g.second[REV[i]];\n // Accumulate full signed permutations only after summing representative relative incidence.\n let full=new Map();\n for(let rot of ROT){\n let mapT=Uint8Array.from({length:6},(_,t)=>rot.ax[t%3]+(t>=3?3:0)),shift=Array.from({length:3},(_,a)=>rot.em[a]/3|0);\n let idxMap=new Uint16Array(2304);\n for(let t=0;t<6;t++)for(let u=0;u<6;u++)for(let d=0;d<64;d++){let z=ADD[rot.vm[d]*64+shift[u%3]],delta=DIF[z*64+shift[t%3]];idxMap[(t*6+u)*64+d]=(mapT[t]*6+mapT[u])*64+delta}\n for(let [key,g] of groups){let [p,k]=key.split(':').map(Number),q=0;for(let a=0;a<3;a++)if(p>>a&1)q|=1<<rot.ax[a];let kk=q+':'+k,h=full.get(kk);if(!h){h={N:0,first:new Float64Array(6),second:new Float64Array(2304)};full.set(kk,h)}\n h.N+=g.N;for(let t=0;t<6;t++)h.first[mapT[t]]+=g.first[t];for(let i=0;i<2304;i++)h.second[idxMap[i]]+=g.second[i]}\n }\n let hist={};for(let [key,g] of full){if(g.N%48)throw Error('N divisibility '+key);hist[key]=g.N/48}\n return {groups:full,nrep,nloop,ncand,hist,normCounts}\n}\n";
let out={};out['18x18']=exactSplitMoments(O.groups,O.groups);
for(let L of [12,14,16]){let g=eval(lowGen.replace("const L=14","const L="+L).replace("nrep%10000===0","nrep%100000===0")+"normalizedOrbitMoments()");out[L+'x18']=exactSplitMoments(g.groups,O.groups)}
console.log(JSON.stringify({nrep:O.nrep,nloop:O.nloop,ncand:O.ncand,hist:O.hist,out}));
