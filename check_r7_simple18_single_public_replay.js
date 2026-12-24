// Standalone exact replay of full simple18 single-charge covariance data.
// Usage: node check_r7_simple18_single_public_replay.js [directory] [--self-only]
// Directory contains saved full merged header/group parts, countSpecific moment/cert/meta files,
// count-specific guard source and targeted canonical raw generator. No network or cloud tools.
const fs=require("fs"),path=require("path"),dir=process.argv[2]&&!process.argv[2].startsWith("--")?process.argv[2]:".",selfOnly=process.argv.includes("--self-only");
function locate(n){for(let p of [path.join(dir,n),path.join(dir,"data",n),path.join(__dirname,n),path.join(__dirname,"data",n)])if(fs.existsSync(p))return p;throw Error("missing "+n)}
const read=n=>JSON.parse(fs.readFileSync(locate(n),"utf8")),textRead=n=>fs.readFileSync(locate(n),"utf8");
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


const h=read("d18_target1_full_merged_header.json");if(h.target!==1||h.nrep!==5884964||h.nloop!==18063912960||h.ncand!==11223887||h.parts.length!==24)throw Error("header count");const groups=new Map();
for(let f of h.parts){let d=read(f);for(let [k,g]of Object.entries(d)){if(groups.has(k)||g.first.length!==6||g.second.length!==2304||!Number.isSafeInteger(g.N)||g.N%48||h.hist[k]!==g.N/48)throw Error("group "+k);groups.set(k,{N:g.N,first:Float64Array.from(g.first),second:Float64Array.from(g.second)})}}
if(groups.size!==24||Object.keys(h.hist).length!==24||[...groups.values()].reduce((s,g)=>s+g.N/48,0)!==h.nloop)throw Error("global count");
const inv=d=>G.id(G.coords(d).map(x=>(4-x)%4));for(let [key,g]of groups){let [charge,k]=key.split(":").map(Number),m=BigInt(18+k),N=BigInt(g.N);if(![1,2,4].includes(charge)||g.first.some(x=>!Number.isSafeInteger(x)||x<0)||g.second.some(x=>!Number.isSafeInteger(x)||x<0))throw Error("group integer");if([...g.first].reduce((s,x)=>s+BigInt(x),0n)!==N*m||[...g.second].reduce((s,x)=>s+BigInt(x),0n)!==N*m*m)throw Error("group totals");for(let t=0;t<6;t++){let row=0n;for(let u=0;u<6;u++)for(let d=0;d<64;d++){let x=g.second[(t*6+u)*64+d];row+=BigInt(x);if(x!==g.second[(u*6+t)*64+inv(d)])throw Error("reverse transpose")}if(row!==BigInt(g.first[t])*m||g.second[(t*6+t)*64]!==g.first[t])throw Error("row/diag");if(t<3&&g.second[(t*6+t+3)*64]!==g.first[t])throw Error("selected subset")}}
let guard=textRead("check_r7_split_pc_count_specific_guard.js");guard=guard.slice(0,guard.indexOf('if(typeof require!=="undefined"&&require.main===module)'));
function verify(L,M){let key="d18_target1_"+L+"x18_countSpecific",meta=read(key+"_meta.json"),data={},cert={};for(let j=1;j<=meta.momentParts;j++)for(let [k,v]of Object.entries(read(key+"_moments_part"+j+".json"))){if(data[k])throw Error("duplicate moment");data[k]=v}for(let j=1;j<=meta.certificateParts;j++)for(let [k,v]of Object.entries(read(key+"_certificate_part"+j+".json"))){if(cert[k])throw Error("duplicate cert");cert[k]=v}if(Object.keys(M).length!==Object.keys(data).length||Object.keys(cert).length!==Object.keys(data).length)throw Error("moment/cert count");for(let [k,v]of Object.entries(M))if(JSON.stringify(v)!==JSON.stringify(data[k]))throw Error("moment mismatch "+k);
let result=eval(guard+`\n(function(){let total=0n,sec={};for(let [key,m]of Object.entries(data)){let [a,b]=key.split('|'),[q,k]=a.split(':').map(Number),l=Number(b.split(':')[1]),v=cert[key].map(BigInt),MM=m.M.map(BigInt),den=BigInt(m.den);if(v.length!==10||MM.length!==10)throw Error('coeff length');for(let p=0;p<=k;p++)for(let q=0;q<=l;q++)for(let c=0;c<=4*Math.min(k,l);c++){let z=[1,p,q,c,p*p,p*q,p*c,q*q,q*c,c*c],cap=v.reduce((s,x,i)=>s+x*BigInt(z[i]),0n);if(cap<gg(k,l,p,q,c))throw Error('grid '+key)}let cap=ceil(v.reduce((s,x,i)=>s+x*MM[i],0n),den);if(cap<0n)throw Error('negative');total+=cap;sec[q]=(sec[q]||0n)+cap}let w=x=>ceil(x*1201n**BigInt(L+18),5000n**BigInt(L+18));return {total:String(w(total)),sector:Object.fromEntries(Object.entries(sec).map(([k,v])=>[k,String(w(v))]))}})()`);if(result.total!==meta.total||Object.keys(result.sector).some(k=>result.sector[k]!==meta.sector[k]))throw Error("guard total mismatch");return {L,buckets:Object.keys(M).length,...result,nfail:meta.nfail}}
let out=[verify(18,exactSplitMoments(groups,groups))];if(!selfOnly){let src=textRead("check_r7_simple18_targeted_prefix_raw_leaf_pruned.js");for(let L of [4,6,8,10,12,14,16]){let t=src.replace("const L=18","const L="+L).replace("Number(process.argv[2]||2)","1").replace("String(process.argv[3]||'')","''");t=t.slice(0,t.lastIndexOf("let O=normalizedOrbitMoments();"))+"normalizedOrbitMoments()";let lower=eval(t);out.push(verify(L,exactSplitMoments(lower.groups,groups)))}}console.log(JSON.stringify({status:"PASS",nrep:h.nrep,nloop:h.nloop,ncand:h.ncand,groups:groups.size,out},null,2));