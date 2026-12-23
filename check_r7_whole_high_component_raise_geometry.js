// Raw incidence check of multilevel smooth SOS D_out formula
const L=[6,6,8,6],norm=x=>x.map((q,i)=>(q%L[i]+L[i])%L[i]),plus=(x,i,d)=>{let y=x.slice();y[i]+=d;return norm(y)},pk=(x,i,j)=>norm(x).join(',')+';'+i+','+j,ek=(x,i)=>norm(x).join(',')+';'+i;
function faceEdges(x,i,j){return [ek(x,i),ek(x,j),ek(plus(x,i,1),j),ek(plus(x,j,1),i)]}
function build(h){
 const H=(x,y)=>h[((x+6)%6)*6+(y+6)%6],C=new Map(),add=(x,i,j)=>C.set(pk(x,i,j),[norm(x),i,j]);
 for(let x=0;x<6;x++)for(let y=0;y<6;y++){let q=H(x,y);add([x,y,q,0],0,1);for(let i of [0,1]){let b=i===0?H(x,y-1):H(x-1,y);for(let k=Math.min(b,q);k<Math.max(b,q);k++)add([x,y,k,0],i,2)}}
 let E=new Set([...C.values()].flatMap(([x,i,j])=>faceEdges(x,i,j))),D=new Map();
 for(let e of E){let [sx,si]=e.split(';'),x=sx.split(',').map(Number),i=Number(si);for(let j=0;j<4;j++)if(j!==i){let a=Math.min(i,j),b=Math.max(i,j);for(let v of [x,plus(x,j,-1)])D.set(pk(v,a,b),[v,a,b])}}
 for(let p of C.keys())D.delete(p);
 let Q=new Set(),rows=new Map(),deg=new Map();
 for(let e of E){let [sx,si]=e.split(';'),x=sx.split(',').map(Number),i=Number(si);for(let v of [x,plus(x,i,1)]){let k=v.join(',');deg.set(k,(deg.get(k)||0)+1)}}
 for(let [p,[x,i,j]] of D){let k=faceEdges(x,i,j).map(e=>E.has(e));if(k.every(Boolean)){Q.add(p);continue}let v=[x,plus(x,i,1),plus(x,j,1),plus(plus(x,i,1),j,1)],b=[[0,1],[0,3],[1,2],[2,3]],tr=[]; // faceEdges order [x i, x j, x+i j, x+j i]: corner x uses0,1; x+i uses0,2; x+j uses1,3; top uses2,3
 b=[[0,1],[0,2],[1,3],[2,3]];for(let a=0;a<4;a++)if(k[b[a][0]]!==k[b[a][1]])tr.push(v[a].join(','));rows.set(p,tr)}
 return {C,E,D,Q,rows,deg};}
function ok(h){const H=(x,y)=>h[((x+6)%6)*6+(y+6)%6];for(let x=0;x<6;x++)for(let y=0;y<6;y++){let a=H(x,y),b=H(x+1,y),c=H(x,y+1),d=H(x+1,y+1);if(a===d&&b===c&&a!==b)return false}return true}
function geom(mask){const M=(x,y)=>mask[((x+6)%6)*6+(y+6)%6],bd=(x,y)=>new Set([M(x-1,y-1),M(x-1,y),M(x,y-1),M(x,y)]).size>1;let P=0,B=0,Q=0,T=0,Nopp=0,I=0;
for(let x=0;x<6;x++)for(let y=0;y<6;y++){let q=M(x,y),ds=[M(x-1,y),M(x,y+1),M(x+1,y),M(x,y-1)].map(v=>v!==q),k=ds.filter(Boolean).length;if(k)B++;if(k===4)Q++;if(k===2&&!ds.some((z,i)=>z&&ds[(i+1)%4]))Nopp++;P+=Number(M(x+1,y)!==q)+Number(M(x,y+1)!==q);let n=M(x-1,y-1)+M(x-1,y)+M(x,y-1)+M(x,y);if(n===1||n===3)T++;if(M(x,y-1)===q&&bd(x,y)&&bd(x+1,y))I++;if(M(x-1,y)===q&&bd(x,y)&&bd(x,y+1))I++}
if(B-Q!==2*P-T-Nopp)throw Error('turn identity');return {P,B,Q,T,Nopp,I};}
function check(h,Ht){let a=build(h),b=build(Ht),H=(x,y)=>h[((x+6)%6)*6+(y+6)%6],HH=(x,y)=>Ht[((x+6)%6)*6+(y+6)%6],vals=(x,y)=>[H(x-1,y-1),H(x-1,y),H(x,y-1),H(x,y)],boundary=(x,y)=>new Set(vals(x,y)).size>1;
let pairs=[],cls=[[],[],[],[]];const add=(x,i,list)=>list.push([x.join(','),plus(x,i,1).join(',')]);
for(let x=0;x<6;x++)for(let y=0;y<6;y++){if(boundary(x,y)){let k=vals(x,y).reduce((a,b)=>a+b),hi=Math.max(HH(x-1,y-1),HH(x-1,y),HH(x,y-1),HH(x,y)),top=k===3||(k===2&&(x+y)%2===1);add([x,y,top?hi-1:0,0],2,pairs)}else for(let i=0;i<2;i++){let nx=x+(i===0?1:0),ny=y+(i===1?1:0);if(!boundary(nx,ny))add([x,y,HH(x,y),0],i,cls[2*i+(i===0?x:y)%2])}}
pairs.push(...cls.sort((a,b)=>b.length-a.length)[0]);let pair=new Map();for(let [u,v] of pairs){if(pair.has(u)||pair.has(v))throw Error('matching');pair.set(u,v);pair.set(v,u);let uu=u.split(',').map(Number),vv=v.split(',').map(Number),vertical=uu[2]!==vv[2],turn=vertical&&(vals(uu[0],uu[1]).reduce((a,b)=>a+b)%2===1);if(Math.max(b.deg.get(u)||0,b.deg.get(v)||0)<(turn?5:4))throw Error('degree')}
for(let [p,row] of b.rows){if(row.length===2&&pair.get(row[0])===row[1])continue;if(!row.length||row.every(v=>pair.has(v)&&row.includes(pair.get(v))))throw Error('nonzero unselected row '+p+' '+row)}
}
let seed=3,rng=()=>{seed=(1664525*seed+1013904223)>>>0;return seed/2**32};for(let i=0;i<1000;i++){let h=Array(36).fill(0);for(let j=0;j<300;j++){let k=rng()*36|0;h[k]^=1;if(!ok(h))h[k]^=1}let Ht=h.slice(),seen=new Set();for(let k=0;k<36;k++)if(h[k]&&!seen.has(k)){let ht=1+(rng()*6|0),stack=[k],mask=Array(36).fill(0),old=build(Ht);seen.add(k);while(stack.length){let j=stack.pop(),x=j/6|0,y=j%6;Ht[j]=ht;mask[j]=1;for(let v of [[x-1,y],[x+1,y],[x,y-1],[x,y+1]]){let p=((v[0]+6)%6)*6+(v[1]+6)%6;if(h[p]&&!seen.has(p)){seen.add(p);stack.push(p)}}}let z=geom(mask),cur=build(Ht),dh=ht-1;if(cur.C.size!==old.C.size+z.P*dh||cur.D.size>old.D.size+(6*z.P+z.B-z.I)*dh||cur.Q.size!==old.Q.size+z.Q*dh)throw Error('component delta '+JSON.stringify(z));}check(h,Ht)}
console.log('PASS 1000 whole-component profiles: exact local identity, cavity delta bound, Q delta, orientation-adaptive group matching nonspan');