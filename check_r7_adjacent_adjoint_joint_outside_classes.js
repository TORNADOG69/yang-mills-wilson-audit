// Exact adjacent-pair surgery via distinct outside path stubs.
const cache=new Map();const match=a=>{if(!a.length)return [[]];return a.slice(1).flatMap(b=>match(a.filter(x=>x!==a[0]&&x!==b)).map(m=>[[a[0],b],...m]))};
const M=n=>{if(!cache.has(n))cache.set(n,match(Array.from({length:n},(_,i)=>i)));return cache.get(n)};
for(const [deg,maxN,maxD,expected] of [[[4,4,4],7,4,15],[[4,4,6],15,8,18],[[4,6,6],31,15,24]]){
 let [d0,d1,d2]=deg,count=0,attain=0;
 for(let a=0;a<=Math.min(d0,d1);a++)for(let b=0;b<=Math.min(d0-a,d2);b++)for(let c=0;c<=Math.min(d1-a,d2-b);c++){
  if((d0-a-b)%2||(d1-a-c)%2||(d2-b-c)%2)continue;count++;
  const groups=deg.map(()=>[]);let t=0;
  const join=(i,j,n)=>{for(let k=0;k<n;k++){groups[i].push(t);groups[j].push(t);t++}};
  join(0,1,a);join(0,2,b);join(1,2,c);for(let i=0;i<3;i++)join(i,i,(deg[i]-groups[i].length)/2);
  const z=(e,f)=>{
   let g=groups.map(x=>x.slice()),N=t;
   if(e)for(let k=0;k<2;k++){g[0].push(N);g[1].push(N++);}
   if(f)for(let k=0;k<2;k++){g[0].push(N);g[2].push(N++);}
   // Important: repeated path labels still correspond to DISTINCT stubs.
   const P=g.map(labels=>M(labels.length).map(m=>m.map(([u,v])=>[labels[u],labels[v]])));
   let p=Int32Array.from({length:N},(_,i)=>i),sz=Int32Array.from({length:N},()=>1),his=[],Z=0;
   const F=x=>{while(p[x]!==x)x=p[x];return x};
   const rec=(i,l)=>{if(i===3){Z+=4**l;return}for(const m of P[i]){let k=his.length,n=l;for(const [u,v] of m){let a=F(u),b=F(v);if(a!==b){if(sz[a]>sz[b]){let t=a;a=b;b=t}p[a]=b;sz[b]+=sz[a];his.push(a);n--}}rec(i+1,n);while(his.length>k){let a=his.pop(),b=p[a];sz[b]-=sz[a];p[a]=a}}};
   rec(0,N);if(!Number.isSafeInteger(Z))throw Error('integer range');return BigInt(Z);
  };
  const z00=z(0,0),z10=z(1,0),z01=z(0,1),z11=z(1,1);
  const d=BigInt((4+d0)*(6+d0)*(4+d1)*(4+d2));
  const num=16n*z11-4n*BigInt((6+d0)*(4+d2))*z10-4n*BigInt((6+d0)*(4+d1))*z01+d*z00,den=d*z00;
  if(num>BigInt(maxN)*den/BigInt(maxD)&&num*BigInt(maxD)>den*BigInt(maxN))throw Error('ratio exceeded');
  if(num*BigInt(maxD)===den*BigInt(maxN))attain++;
 }
 if(count!==expected||!attain)throw Error('class count/max');
 console.log('PASS',deg,count,maxN+'/'+maxD,attain);
}
