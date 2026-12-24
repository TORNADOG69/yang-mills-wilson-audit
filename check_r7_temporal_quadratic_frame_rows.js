const V=16,id=(x,y)=>(x+4)%4+4*((y+4)%4),und=[],adj=Array.from({length:16},()=>[]),inc=Array.from({length:16},()=>[]);
for(let v=0;v<V;v++)for(let[dx,dy]of[[1,0],[0,1]]){let w=id(v%4+dx,(v>>2)+dy),i=und.length;und.push([v,w]);let c=1n<<BigInt(4*i);adj[v].push([w,c]);adj[w].push([v,c]);inc[v].push([i,dx?0:1]);inc[w].push([i,dx?0:1])}
const N=12,C=Array.from({length:N+1},()=>new Set());for(let s=0;s<V;s++)for(let[f,c]of adj[s]){function cl(v,p,d,z){if(v===s&&p!==f&&d>=4)C[d].add(z);if(d===N)return;for(let[w,o]of adj[v])if(w!==p)cl(w,v,d+1,z+o)}cl(f,s,1,c)}
let CS=Array.from({length:N+1},()=>new Set());CS[0].add(0n);for(let l=4;l<=N;l+=2){for(let z of C[l])CS[l].add(z);for(let k=4;k<=l-4;k+=2)for(let z of C[k])for(let q of CS[l-k])CS[l].add(z+q)}

const edge=new Map(und.map(([u,v],i)=>[Math.min(u,v)*16+Math.max(u,v),i])),xyz=v=>[v%4,v>>2],pair=[];for(let e=0;e<32;e++)for(let f=e;f<32;f++)pair.push([e,f]);let pmp=new Map(pair.map(([e,f],i)=>[e*32+f,i])),orb=Array(pair.length).fill(-1),sz=[];
for(let i=0;i<pair.length;i++)if(orb[i]<0){let [e,f]=pair[i],set=new Set;for(let swap of[0,1])for(let sx of[-1,1])for(let sy of[-1,1])for(let t=0;t<16;t++){let q=xyz(t),fn=v=>{let c=xyz(v);return id(q[0]+sx*c[swap],q[1]+sy*c[1-swap])},em=i=>{let[u,v]=und[i].map(fn);return edge.get(Math.min(u,v)*16+Math.max(u,v))},a=em(e),b=em(f);set.add(pmp.get(Math.min(a,b)*32+Math.max(a,b)))}let j=sz.length;sz.push(set.size);for(let k of set)orb[k]=j}

const Q=1000,mp=(a,b)=>{if(!Number.isSafeInteger(a*b+Q-1))throw Error("overflow");return Math.floor((a*b+Q-1)/Q)},ceil=(a,b)=>Math.floor((a+b-1)/b);
const a=[0,1847,3767,5718,7686,9662,11645],b=[887,36,6669,21086,43392,73634,111835],c=[409,3463,414,35759,156556,410391,845051],d=[1860,2414,19824,4743,254032,1447801,4648011],B0=887;
let ans=[],caps={4:11000,6:27300,8:199000,10:280000,12:1406000};
for(let D=4;D<=12;D+=2){let mx=0,typ=0;for(let z of CS[D]){let ns=Array.from({length:32},(_,i)=>Number((z>>BigInt(4*i))&15n));if(ns.some(n=>n>Math.floor(D/3)))continue;let aa=ns.map(n=>a[n]),bb=ns.map(n=>b[n]),db=ns.map(n=>n===0?0:b[n]+B0),dc=ns.map(n=>n===0?409:c[n]+mp(B0,a[n])),dd=ns.map(n=>n===0?1074:d[n]+2*mp(B0,b[n])+mp(B0,B0));let sA=aa.reduce((x,y)=>x+y,0),sQ=0,sB=db.reduce((x,y)=>x+y,0);for(let e=0;e<32;e++)for(let f=e+1;f<32;f++)sQ+=aa[e]*aa[f];let sums=Array(sz.length).fill(0);
for(let i=0;i<pair.length;i++){let[e,f]=pair[i],v;if(e===f){v=Math.max(0,dd[e]-1574)+mp(db[e],sB-db[e])+mp(1415,mp(dc[e],sA-aa[e])+mp(db[e],ceil(sQ-aa[e]*(sA-aa[e]),Q)))}else{let rem=sA-aa[e]-aa[f],qdis=sQ-aa[e]*aa[f]-(aa[e]+aa[f])*rem;v=Math.max(0,2*mp(bb[e],bb[f])-1574)+2*mp(mp(bb[e],aa[f])+mp(bb[f],aa[e]),rem)+2*mp(mp(aa[e],aa[f]),ceil(qdis,Q))+mp(1415,mp(dc[e],aa[f])+mp(dc[f],aa[e])+mp(mp(aa[e],aa[f]),sB-db[e]-db[f]))}sums[orb[i]]+=v}
for(let i=0;i<sz.length;i++){let v=ceil(sums[i],sz[i]);if(v>mx){mx=v;typ=i}}
}if(mx>=caps[D])throw Error("cap "+D+" "+mx);ans.push([D,mx/1000,typ])}
return {ans,sz};

