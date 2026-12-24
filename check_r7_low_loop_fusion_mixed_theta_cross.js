function gcd(a,b){a=a<0n?-a:a;b=b<0n?-b:b;while(b){let t=a%b;a=b;b=t}return a}
function F(a,b=1n){a=BigInt(a);b=BigInt(b);let g=gcd(a,b);return[a/g,b/g]}
let add=(x,y)=>F(x[0]*y[1]+y[0]*x[1],x[1]*y[1]),mul=(x,y)=>F(x[0]*y[0],x[1]*y[1]),div=(x,y)=>F(x[0]*y[1],x[1]*y[0]),sub=(x,y)=>add(x,F(-y[0],y[1])),pow=(x,n)=>[x[0]**BigInt(n),x[1]**BigInt(n)],lt=(x,y)=>x[0]*y[1]<y[0]*x[1],assert=(b,m)=>{if(!b)throw Error(m)};
function I(n,t){let a=F(t,2),q=pow(a,n);for(let k=1;k<=n;k++)q=div(q,F(k));let s=F(0);for(let k=0;k<=30;k++){s=add(s,q);q=div(mul(q,pow(a,2)),F((k+1)*(k+n+1)))}return[s,add(s,mul(q,F(64,63)))]}

let ru=F(2402,10000),rl=F(39225,1000000),r2u=F(39226,1000000),r1l=F(24019,100000);
assert(lt(div(I(2,1)[1],I(1,1)[0]),ru),"r1u");assert(lt(r1l,div(I(2,1)[0],I(1,1)[1])),"r1l");assert(lt(rl,div(I(3,1)[0],I(1,1)[1])),"r2l");assert(lt(div(I(3,1)[1],I(1,1)[0]),r2u),"r2u");assert(lt(div(r2u,pow(r1l,2)),F(681,1000)),"theta kinetic ratio");
const id=(x,y,z)=>((x+4)%4)+4*((y+4)%4)+16*((z+4)%4),xyz=u=>[u%4,(u>>2)%4,u>>4],dirs=[[1,0,0],[-1,0,0],[0,1,0],[0,-1,0],[0,0,1],[0,0,-1]],step=(u,d)=>id(...xyz(u).map((x,i)=>x+d[i])),adj=Array.from({length:64},(_,u)=>dirs.map(d=>step(u,d))),eid=(a,b)=>64*Math.min(a,b)+Math.max(a,b),conf=new Map;for(let u=0;u<64;u++)for(let i=0;i<3;i++)for(let j=i+1;j<3;j++){let v=step(u,dirs[2*i]),w=step(u,dirs[2*j]),x=step(v,dirs[2*j]);let es=[eid(u,v),eid(v,x),eid(x,w),eid(w,u)];for(let e of es){if(!conf.has(e))conf.set(e,new Set);for(let f of es)conf.get(e).add(f)}}function loops(L){let out=[];for(let s=0;s<64;s++){function dfs(path,seen){let u=path.at(-1);if(path.length===L){if(adj[u].includes(s)&&path[1]<u){let edges=path.map((v,i)=>eid(v,path[(i+1)%L]));let ax=new Set(path.map((v,i)=>xyz(v).findIndex((x,k)=>x!==xyz(path[(i+1)%L])[k])));out.push({v:new Set(path),e:new Set(edges),wind:ax.size===1});}return}for(let v of adj[u])if(v>s&&!seen.has(v)){seen.add(v);dfs([...path,v],seen);seen.delete(v)}}dfs([s],new Set([s]))}return out}let L4=loops(4),L6=loops(6);assert(L4.length===240&&L4.filter(a=>a.wind).length===48&&L6.length===2560,"cycles");
let edge=[...conf.keys()].sort((a,b)=>a-b),E=new Map(edge.map((e,i)=>[e,1n<<BigInt(i)]));assert(edge.length===192,"edges");for(let a of [...L4,...L6]){a.mask=[...a.e].reduce((s,e)=>s|E.get(e),0n);a.q=0;for(let e of a.e){let i=xyz(e>>6),j=xyz(e&63);for(let k=0;k<3;k++)if(Math.abs(i[k]-j[k])===3)a.q^=1<<k}}
function pc(x){let n=0;while(x){x&=x-1n;n++}return n}
function count(B,qa=null,qb=null){let M=new Map;for(let a of L4)if(qa===null||a.q===qa)for(let b of B)if(qb===null||b.q===qb){let ov=a.mask&b.mask,xx=a.mask^b.mask;if(xx===0n)continue;let xh=xx.toString(16),o=pc(ov);for(let ss=ov;;ss=(ss-1n)&ov){let ky=xh+":"+ss.toString(16),prev=M.get(ky);if(prev)prev[0]++;else M.set(ky,[1,o,pc(ss)]);if(ss===0n)break}}let best={};for(let [n,o,s] of M.values()){let k=[o,s].join(",");best[k]=Math.max(best[k]||0,n)}return {best,keys:M.size}}
function check(B,res,expected,keys,caps){assert(res.keys===keys,"keys");assert(Object.keys(res.best).length===Object.keys(expected).length,"types");for(let [k,n]of Object.entries(expected)){assert(res.best[k]===n,"multiplicity "+k);let[o,s]=k.split(",").map(Number),d=4+B[0].e.size-2*o+2*s;let ratio=mul(F(n),div(pow(ru,2*o),pow(rl,s)));assert(lt(ratio,F(caps[d],1000000)),"weight "+k+" at "+d)}}
check(L4,count(L4),{"1,1":2,"1,0":2,"0,0":2},30600,{6:115400,8:2942000});
assert(lt(pow(div(pow(ru,2),rl),4),F(4683,1000)),"equal 4x4");
check(L6,count(L6),{"3,3":1,"3,2":1,"3,1":2,"3,0":16,"2,2":1,"2,1":2,"2,0":6,"1,1":1,"1,0":4,"0,0":3},673840,{4:3073,6:20000,8:231000,10:3183000});
const cases=[
[0,0,{"3,3":1,"3,2":1,"3,1":2,"3,0":12,"1,1":1,"1,0":4,"2,2":1,"2,1":2,"2,0":6,"0,0":3},298432,{4:2305,6:19974,8:230785,10:3183000}],
[0,1,{"2,2":1,"2,1":2,"2,0":4,"1,1":1,"1,0":4,"3,3":1,"3,2":1,"3,1":2,"3,0":16,"0,0":2},81872,{4:3073,6:13316,8:230785,10:3183000}],
[1,0,{"2,2":1,"2,1":1,"2,0":2,"1,1":1,"1,0":1,"0,0":1},25472,{6:6658,8:84866,10:2164000}],
[1,1,{"3,3":1,"3,2":1,"3,1":1,"3,0":2,"2,2":1,"2,1":1,"2,0":2,"1,1":1,"1,0":2,"0,0":1},8576,{4:385,6:6658,8:124829,10:3183000}],
[1,2,{"1,1":1,"1,0":1,"0,0":1},6528,{8:57697,10:1471000}]];
for(let [qa,qb,expected,n,caps]of cases)check(L6,count(L6,qa,qb),expected,n,caps);
let count3=Array(64).fill(0),count4=Array(64).fill(0);function paths(u,seen,l){if(l===3)count3[u]++;if(l===4){count4[u]++;return}for(let v of adj[u])if(!seen.has(v)){seen.add(v);paths(v,seen,l+1);seen.delete(v)}}paths(0,new Set([0]),0);let max3=Math.max(...count3),max4=Math.max(...count4);console.log("max length3 and 4 simple paths",max3,max4);assert(max3<=6&&max4<=24,"path maximum");
console.log("all exact fusion frame and theta path cap checks PASS");

let testTheta=(o,m,num)=>assert(lt(mul(F(m),pow(r2u,o)),F(num,1000000)),"theta correction "+o);
for(let [o,m,n]of [[1,5,196131],[2,8,12310],[3,18,1087],[4,48,114],[1,10,392261],[2,16,24620],[3,30,1811]])testTheta(o,m,n);
console.log("exact theta correction coefficients PASS");
