const LENGTH=Number(process.argv[2]||12); (function(){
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



const L=Number(LENGTH), POP=Uint8Array.from({length:1<<L},(_,x)=>x.toString(2).replace(/0/g,'').length),CF=G.conf.map(m=>Uint8Array.from({length:192},(_,e)=>Number((m>>BigInt(e))&1n)));
const PERM=[[0,1,2],[0,2,1],[1,0,2],[1,2,0],[2,0,1],[2,1,0]];
const ADD=new Uint8Array(4096),DIF=new Uint8Array(4096);for(let a=0;a<64;a++)for(let b=0;b<64;b++){let x=G.coords(a),y=G.coords(b);ADD[a*64+b]=G.id(x.map((z,i)=>(z+y[i])%4));DIF[a*64+b]=G.id(x.map((z,i)=>(z-y[i]+4)%4))}
const ROT=[];for(let p of PERM)for(let sign=0;sign<8;sign++){let vm=new Uint8Array(64),em=new Uint8Array(192),ax=new Uint8Array(3);for(let i=0;i<3;i++)ax[p[i]]=i;for(let v=0;v<64;v++){let x=G.coords(v);vm[v]=G.id(p.map((a,k)=>((sign>>k&1?-x[a]:x[a])+4)%4))}for(let e=0;e<192;e++){let v=e/3|0,a=e%3;em[e]=G.eid(vm[v],vm[G.shift(v,a,1)])}ROT.push({vm,em,ax})}
const BIT=Array.from({length:192},(_,e)=>1n<<BigInt(e));
function optMask(es){let cm=new Uint16Array(L);for(let i=0;i<L;i++){cm[i]|=1<<i;for(let j=0;j<i;j++)if(CF[es[i]][es[j]]){cm[i]|=1<<j;cm[j]|=1<<i}}
 function best(mask){if(!mask)return 0;let out=0,v=-1,max=0;for(let z=mask;z;){let b=z&-z,i=31-Math.clz32(b),deg=POP[cm[i]&mask];z^=b;if(deg===1){mask^=b;out|=b}else if(deg>max){max=deg;v=i}}if(v<0)return out;let a=(1<<v)|best(mask&~cm[v]),b=best(mask&~(1<<v));return out|(POP[a]>=POP[b]?a:b)}
 return best((1<<L)-1)
}




const TR=new Uint8Array(64*192),INV=new Uint8Array(64);for(let t=0;t<64;t++){INV[t]=DIF[t];if(ADD[t*64+INV[t]]!==0)throw Error('inverse translation');for(let e=0;e<192;e++)TR[t*192+e]=3*ADD[t*64+(e/3|0)]+e%3;}
const nb=CF.map((r,e)=>Array.from({length:192},(_,i)=>i).filter(i=>i!==e&&r[i]));let amp=[];const rr=658048n,den=1000000n,r2=287000n,U=10n**12n,ceil=(a,b)=>(a+b-1n)/b, rs=597000n;
function stapleR(k){let m=Math.min(k,11),n=k-m;return ceil(U*rs**BigInt(2*m)*rr**BigInt(2*n),den**BigInt(2*k));}
const rv=Array.from({length:2*L+1},(_,k)=>stapleR(k));
for(let k=1;k<=L;k++){let v=U+ceil(3n*U*r2**BigInt(k),den**BigInt(k));let a=new Float64Array((k+1)**2*(4*k+1));for(let p=0;p<=k;p++)for(let q=0;q<=k;q++)for(let c=0;c<=4*k;c++){let m=k-p,n=k-q,j=Math.max(m,n,m+n-c,0);let joint=0n;
 for(let t=Math.max(0,j-n);t<=Math.min(j,m);t++){let z=ceil(rv[t]*rv[j-t],U);if(z>joint)joint=z;}
 let sq=[ceil(v*v,U),ceil(4n*v*rv[m],U),ceil(4n*v*rv[n],U),16n*joint].reduce((a,b)=>a<b?a:b);a[(p*(k+1)+q)*(4*k+1)+c]=Number(rt(sq*U));}amp[k]=a;}
function normalizedOrbitMoments(){
 const support=new Uint8Array(192),contact=new Uint8Array(192),tot=[0n,0n,0n,0n],counts=[0,0,0,0],word=new Uint8Array(L),es=new Uint8Array(L),vis=new Uint8Array(64),ds=[0,0,0];vis[0]=1;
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

 let mask=optMask(es),k=POP[mask],sel=[];support.fill(0);contact.fill(0);
 for(let j=0;j<L;j++){let e=es[j];support[e]=1;if(mask>>j&1){sel.push(e);for(let f of nb[e])contact[f]++}}
 const bits=new Uint16Array(192),bm=new Uint16Array(k),match=new Int8Array(k);for(let i=0;i<k;i++)for(let f of nb[sel[i]])bits[f]|=1<<i;
 let sum=0;for(let t=0;t<64;t++){let p=0,q=0,sa=0,off=t*192,inv=INV[t]*192;
 for(let i=0;i<k;i++){if(support[TR[inv+sel[i]]])p++;else sa|=1<<i;}
 for(let i=0;i<k;i++){let f=TR[off+sel[i]];if(support[f]){q++;bm[i]=0}else bm[i]=bits[f]&sa}
 match.fill(-1);let seen=0,nmatch=0;
 function dfsMatch(i){let b=bm[i]&~seen;while(b){let z=b&-b,j=31-Math.clz32(z);b^=z;seen|=z;if(match[j]<0||dfsMatch(match[j])){match[j]=i;return true}b&=~seen;}return false}
 for(let i=0;i<k;i++){seen=0;if(bm[i]&&dfsMatch(i))nmatch++}
 sum+=amp[k][(p*(k+1)+q)*(4*k+1)+nmatch];}
 if(!Number.isSafeInteger(sum))throw Error('sum unsafe');let charge=POP[par];tot[charge]+=BigInt(sum)*BigInt(orb);counts[charge]+=orb;nrep++;nloop+=orb;
 if(nrep%100000===0)console.log(['canonical reps',L,nrep,nloop,ncand])
 }
 function dfs(v,depth,used){if(dist[v]>L-depth)return;if(depth===L-1){let d=G.adj[v].indexOf(0);if(d<0)return;let a=d>>1,b=d&1;if(a>used||a===used&&b)return;if(!admissiblePrefix(depth,d))return;es[depth]=G.eid(v,0);ds[a]+=b?-1:1;rep(used+(a===used));ds[a]-=b?-1:1;return}
 for(let d=0;d<6;d++){let a=d>>1,b=d&1;if(a>used||a===used&&b)continue;let u=G.adj[v][d];if(vis[u])continue;if(!admissiblePrefix(depth,d))continue;vis[u]=1;es[depth]=G.eid(v,u);ds[a]+=b?-1:1;dfs(u,depth+1,used+(a===used));ds[a]-=b?-1:1;vis[u]=0}}
 dfs(0,0,0);
return {nrep,nloop,ncand,tot:tot.map(String),counts}
}
let R=normalizedOrbitMoments();let m=[1n,3n,3n,1n],d=BigInt(L);let out=R.tot.map((x,i)=>ceil(BigInt(x)*1201n**d,64n*m[i]*5000n**d));console.log("TRACE_MOMENTUM",L,R.nloop,R.nrep,R.counts,R.tot,out.map(String),out.map(x=>Number(x)/1e12));return {R,out:out.map(String)};
})();
