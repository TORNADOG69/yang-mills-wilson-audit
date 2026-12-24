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



function momentL(L){
 const counts=new Uint32Array(8),one=Array.from({length:8},()=>new Uint32Array(64)),two=Array.from({length:8},()=>new Uint32Array(4096)),three=Array.from({length:8},()=>new Uint32Array(262144));
 const code2=new Uint16Array(4096),code3=new Uint32Array(262144);
 for(let a=0;a<64;a++)for(let b=0;b<64;b++){code2[a*64+b]=Math.min(a,b)*64+Math.max(a,b);for(let c=0;c<64;c++){let x=a,y=b,z=c;if(x>y)[x,y]=[y,x];if(y>z)[y,z]=[z,y];if(x>y)[x,y]=[y,x];code3[a*4096+b*64+c]=x*4096+y*64+z}}
 const p=[0],seen=new Uint8Array(64);seen[0]=1;let ds=[0,0,0];
 function dfs(v){if(p.length===L){let k=G.adj[v].indexOf(0);if(k<0||p[1]>=v)return;let a=k>>1,sign=k%2?-1:1;ds[a]+=sign;let par=0;for(let i=0;i<3;i++)if(Math.abs(ds[i]/4)%2)par|=1<<(2-i);ds[a]-=sign;counts[par]++;
 let A=one[par],B=two[par],C=three[par];for(let i=1;i<L;i++){let x=p[i];A[x]++;for(let j=i+1;j<L;j++){let y=p[j];B[code2[x*64+y]]++;for(let h=j+1;h<L;h++)C[code3[x*4096+y*64+p[h]]]++}}
 return}
 for(let k=0;k<6;k++){let u=G.adj[v][k];if(seen[u])continue;let a=k>>1,sign=k%2?-1:1;seen[u]=1;p.push(u);ds[a]+=sign;dfs(u);ds[a]-=sign;p.pop();seen[u]=0}}
 dfs(0);
 let out={};for(let p=0;p<8;p++){let c=BigInt(counts[p]),n=c*64n/BigInt(L),M=[n*n,c*c*64n];for(let j=2;j<=4;j++){let a=j===2?one[p]:j===3?two[p]:three[p],s=0n;for(let v of a)if(v)s+=BigInt(v)*BigInt(v);if(s*64n%BigInt(j))throw Error('moment divisibility');M.push(s*64n/BigInt(j))}out[p]={n:String(n),M:M.map(String)}}
 return out
}
console.log(JSON.stringify(momentL(12)))

