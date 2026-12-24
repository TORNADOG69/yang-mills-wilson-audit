const fs=require('fs'),A=(x,m)=>{if(!x)throw Error(m)},N=39226n*2402n**10n,D=1000000n*10000n**10n,scale=10n**16n;
let base=[],raw=new Map,vec=v=>[v[0],v[1]+v[2]+v[4],v[3]+v[5]+v[6],v[7]];
for(let l of fs.readFileSync('/tmp/r7_row10_dumbbell_sector_guard.out','utf8').trim().split('\n')){let a=l.split(' ');let k=a[0]==='k'?+a[1]:a[0]==='disjoint'||a[0]==='T0'?0:-1;if(k<0)continue;base[k]=vec(a.slice(a[0]==='k'?5:1).map(BigInt))}
for(let f of ['high','middle','low']){let p='/tmp/r7_row10_dumbbell_joint_'+f+'.out';if(!fs.existsSync(p))continue;for(let l of fs.readFileSync(p,'utf8').trim().split('\n')){if(!l.startsWith('k '))continue;let a=l.split(' '),k=+a[1],w=a.slice(3,7).map(BigInt),cnt=a.slice(8,12).map(BigInt);if(base[k])A(w.every((v,i)=>v<=base[k][i]),'joint improves baseline');raw.set(k,{w,cnt});base[k]=w;}}
A(base.length===11&&Array.from({length:11},(_,k)=>!!base[k]).every(Boolean),'missing overlap class');
let sums=base.reduce((a,b)=>a.map((x,i)=>x+b[i]),Array(4).fill(0n));
let upper=sums.map((x,i)=>{let den=D*D*scale*(i===1||i===2?3n:1n),num=x*N*N*10n**12n;return (num+den-1n)/den});
console.log('dumbbell classes',Array.from(raw.keys()).sort((a,b)=>a-b),'W',sums.map(String),'ceil E*1e12',upper.map(String));
let M=[];for(let l of fs.readFileSync('/tmp/r7_row10_dumbbell_count_incidence.out','utf8').trim().split('\n')){let a=l.split(' '),k=a[0]==='T0'?0:a[0].startsWith('M')?+a[0].slice(1):-1;if(k>=0&&k<=10)M[k]=vec(a.slice(1).map(BigInt))}
A(M.length===11&&Array.from({length:11},(_,k)=>!!M[k]).every(Boolean),'count incidence incomplete');let c=[];let C=(n,k)=>{let a=1n;for(let j=1;j<=k;j++)a=a*BigInt(n-j+1)/BigInt(j);return a};for(let k=10;k>=0;k--){c[k]=M[k].slice();for(let j=k+1;j<=10;j++)c[k]=c[k].map((x,i)=>x-C(j,k)*c[j][i]);}for(let[k,r]of raw)A(c[k].every((x,i)=>x===r.cnt[i]),'independent pair count k'+k);console.log('PASS dumbbell independent pair counts');
let o=JSON.parse(fs.readFileSync('/tmp/r7_row10_dumbbell_translation_op.json','utf8')),w=Array(4).fill(0n);
for(let r of o){A(Number.isInteger(r.n/r.orbit),'translation orbit ratio');w[r.q]+=BigInt(r.n/r.orbit)*BigInt(r.rowsum)}
A(w.every((x,i)=>x===[705012332412n,637268780172n,55852877232n,0n][i]),'dumbbell momentum exact');
for(let [i,T] of [[0,176808n],[1,53273n],[2,4670n]])A(w[i]*N*1000000000n<T*D*100000000n*(i?3n:1n),'dumbbell op strict');
console.log('PASS dumbbell momentum strict');
A(sums.every((x,i)=>x===[1521313411328312191730688n,435479332921643391846912n,4771560289345628093952n,0n][i]),'dumbbell final exact');
A(upper.every((x,i)=>x===[95682n,9130n,101n,0n][i]),'dumbbell final strict');
console.log('PASS dumbbell self exact and final strict caps');
