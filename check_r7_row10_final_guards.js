const fs=require('fs'), assert=(x,m)=>{if(!x)throw Error(m)},N=39226n*2402n**10n,D=1000000n*10000n**10n;
let file='/tmp/r7_row10_connector_sector_guard.out',s=Array(8).fill(0n);
for(let l of fs.readFileSync(file,'utf8').trim().split('\n')){let a=l.split(' ');let v=a[0]==='k'?a.slice(5):a[0]==='disjoint'?a.slice(1):null;if(!v)continue;assert(v.length===8,'class');v.forEach((x,i)=>s[i]+=BigInt(x));}
let exact=[140975556123975041737268736n,40683938517247882472473856n,40683938517247882472473856n,1963145940110306061370624n,40683938517247882472473856n,1963145940110306061370624n,1963145940110306061370624n,0n];
assert(s.every((x,i)=>x===exact[i]),'self exact');
for(let [i,T]of [[0,8866495n],[1,2558770n],[3,123470n]])assert(s[i]*N*N*1000000000000n<T*D*D*10000000000000000n,'self strict');
let o=JSON.parse(fs.readFileSync('/tmp/r7_row10_translation_op_joint_optimized.json','utf8')),w=Array(4).fill(0n);
for(let r of o){assert(Number.isInteger(r.n/r.orbit),'translation orbit ratio');w[r.q]+=BigInt(r.n/r.orbit)*BigInt(r.rowsum)}
assert(w.every((x,i)=>x===[3189686909670n,4000633890276n,839970462888n,0n][i]),'momentum exact');
for(let [i,T] of [[0,799931n],[1,334435n],[2,70218n]])assert(w[i]*N*1000000000n<T*D*100000000n*(i?3n:1n),'op strict');
let a=JSON.parse(fs.readFileSync('/tmp/r7_row10_K4_K6_cross.out','utf8')).out,b=JSON.parse(fs.readFileSync('/tmp/r7_row10_Krest_S10_cross.out','utf8'));
for(let [L,q,T]of [[4,0,29975393n],[4,1,3390289n],[6,0,28037231n],[6,1,2691641n]])assert(BigInt(a['0,'+L+','+q].weighted)+BigInt(a['1,'+L+','+q].weighted)<T*1000000n,'K4/K6 strict');
for(let [L,q,T]of [['R',0,219566371n],['R',1,25671925n],['R',2,627969n],['S10',0,234628507n],['S10',1,35568403n],['S10',2,639792n]])assert(BigInt(b['0,'+L+','+q].weighted)+BigInt(b['1,'+L+','+q].weighted)<T*1000000n,'Krest/S10 strict');
console.log('PASS exact row10 V10 connector-sector self, joint translation momentum op, and direct low-family cross');
