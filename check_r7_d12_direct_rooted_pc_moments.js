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



const L=12, POP=Uint8Array.from({length:1<<L},(_,x)=>x.toString(2).replace(/0/g,'').length),CF=G.conf.map(m=>Uint8Array.from({length:192},(_,e)=>Number((m>>BigInt(e))&1n)));
const PERM=[[0,1,2],[0,2,1],[1,0,2],[1,2,0],[2,0,1],[2,1,0]];
const ADD=new Uint8Array(4096),DIF=new Uint8Array(4096);for(let a=0;a<64;a++)for(let b=0;b<64;b++){let x=G.coords(a),y=G.coords(b);ADD[a*64+b]=G.id(x.map((z,i)=>(z+y[i])%4));DIF[a*64+b]=G.id(x.map((z,i)=>(z-y[i]+4)%4))}
const ROT=[];for(let p of PERM)for(let sign=0;sign<8;sign++){let vm=new Uint8Array(64),em=new Uint8Array(192),ax=new Uint8Array(3);for(let i=0;i<3;i++)ax[p[i]]=i;for(let v=0;v<64;v++){let x=G.coords(v);vm[v]=G.id(p.map((a,k)=>((sign>>k&1?-x[a]:x[a])+4)%4))}for(let e=0;e<192;e++){let v=e/3|0,a=e%3;em[e]=G.eid(vm[v],vm[G.shift(v,a,1)])}ROT.push({vm,em,ax})}
const BIT=Array.from({length:192},(_,e)=>1n<<BigInt(e));
function optMask(es){let cm=new Uint16Array(L);for(let i=0;i<L;i++){cm[i]|=1<<i;for(let j=0;j<i;j++)if(CF[es[i]][es[j]]){cm[i]|=1<<j;cm[j]|=1<<i}}
 function best(mask){if(!mask)return 0;let out=0,v=-1,max=0;for(let z=mask;z;){let b=z&-z,i=31-Math.clz32(b),deg=POP[cm[i]&mask];z^=b;if(deg===1){mask^=b;out|=b}else if(deg>max){max=deg;v=i}}if(v<0)return out;let a=(1<<v)|best(mask&~cm[v]),b=best(mask&~(1<<v));return out|(POP[a]>=POP[b]?a:b)}
 return best((1<<L)-1)
}

function orbitMoments(){
 let groups=new Map(),p=[0],es=[],cm=new Uint16Array(L),vis=new Uint8Array(64),ds=[0,0,0],nrep=0;vis[0]=1;
 const PI=new Uint16Array(384*384);for(let i=0;i<384;i++)for(let j=0;j<384;j++){let t=i>>6,u=j>>6,v=i&63,w=j&63;PI[i*384+j]=(t*6+u)*64+DIF[w*64+v]}
 function add(e){let j=es.length,m=1<<j;cm[j]=m;for(let i=0;i<j;i++)if(CF[e][es[i]]){cm[j]|=1<<i;cm[i]|=m}es.push(e)}
 function rem(){let j=es.length-1,m=~(1<<j);for(let i=0;i<j;i++)cm[i]&=m;es.pop()}
 function best(mask){if(!mask)return 0;let out=0,v=-1,max=0;for(let z=mask;z;){let b=z&-z,i=31-Math.clz32(b),deg=POP[cm[i]&mask];z^=b;if(deg===1){mask^=b;out|=b}else if(deg>max){max=deg;v=i}}if(v<0)return out;let a=(1<<v)|best(mask&~cm[v]),b=best(mask&~(1<<v));return out|(POP[a]>=POP[b]?a:b)}
 const gs=Array.from({length:8},()=>Array(13));
 function rep(par){let mask=best((1<<L)-1),k=POP[mask],g=gs[par][k];if(!g){g={N:0,first:new Float64Array(6),second:new Float64Array(2304)};gs[par][k]=g;groups.set(par+':'+k,g)}
 g.N++;let atoms=new Uint16Array(L+k),m=0;for(let i=0;i<L;i++){let e=es[i],a=e%3,v=e/3|0;atoms[m++]=((a+3)<<6)|v;if(mask>>i&1)atoms[m++]=(a<<6)|v}
 let f=g.first,S=g.second;for(let i=0;i<m;i++){let x=atoms[i];f[x>>6]++;let base=x*384;for(let j=0;j<m;j++)S[PI[base+atoms[j]]]++}
 nrep++;if(nrep%500000===0)console.log(['rooted',nrep])
 }
 function dfs(v){if(p.length===L){let kk=G.adj[v].indexOf(0);if(kk<0||p[1]>=v)return;let a=kk>>1,sign=kk%2?-1:1;ds[a]+=sign;let par=0;for(let i=0;i<3;i++)if(Math.abs(ds[i]/4)%2)par|=1<<i;ds[a]-=sign;add(G.eid(v,0));rep(par);rem();return}
 for(let k=0;k<6;k++){let u=G.adj[v][k];if(vis[u])continue;let a=k>>1,sign=k%2?-1:1;vis[u]=1;p.push(u);add(G.eid(v,u));ds[a]+=sign;dfs(u);ds[a]-=sign;rem();p.pop();vis[u]=0}}
 dfs(0);if(nrep!==2292480)throw Error('count '+nrep);return {groups,nrep,nloop:nrep*64/L}
}
function exactPCmoments(groups){
 const CP=Array.from({length:6},()=>[]),CC=Array.from({length:6},()=>[]);
 for(let a=0;a<3;a++){CP[a].push([a+3,0]);CP[a+3].push([a,0]);for(let e=0;e<192;e++)if(e!==a&&CF[a][e])CC[a].push([e%3,e/3|0])}
 const out={},DP={},DC={};
 function mult(g,C){let d=new Float64Array(2304);for(let t=0;t<6;t++)for(let u=0;u<6;u++)for(let z=0;z<64;z++){let x=g.second[(t*6+u)*64+z];if(!x)continue;for(let [v,delta] of C[u])d[(t*6+v)*64+ADD[z*64+delta]]+=x}return d}
 for(let [k,g] of groups){DP[k]=mult(g,CP);DC[k]=mult(g,CC)}
 function first(a,b,C){let m=0n;for(let t=0;t<6;t++)for(let [u,d] of C[t])m+=BigInt(a.first[t])*BigInt(b.first[u]);return 64n*m}
 function second(A,B){let m=0n;for(let t=0;t<6;t++)for(let u=0;u<6;u++)for(let d=0;d<64;d++)m+=BigInt(A[(t*6+u)*64+d])*BigInt(B[(u*6+t)*64+DIF[d]]);return 64n*m}
 const den=BigInt(L)**2n;
 for(let [ka,a] of groups)for(let [kb,b] of groups){if(ka.split(':')[0]!==kb.split(':')[0])continue;let na=a.N*64/L,nb=b.N*64/L;if(!Number.isInteger(na)||!Number.isInteger(nb))throw Error('N divisibility');
 let M=[BigInt(na)*BigInt(nb)*den,first(a,b,CP),first(a,b,CC),second(DP[ka],DP[kb]),second(DP[ka],DC[kb]),second(DC[ka],DC[kb])];
 out[ka+'|'+kb]={M:M.map(String),den:String(den)}}
 return out
}
let R12=orbitMoments();console.log(['done',R12.nrep,R12.nloop]);let out=exactPCmoments(R12.groups);console.log(JSON.stringify(out))

