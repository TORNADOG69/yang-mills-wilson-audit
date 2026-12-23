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
function check(h){let b=build(h),H=(x,y)=>h[((x+6)%6)*6+(y+6)%6],ext=(x,y)=>{let q=[H(x-1,y-1),H(x-1,y),H(x,y-1),H(x,y)];return [Math.min(...q),Math.max(...q)]},pairs=[],chosen=new Set(),parent=new Map();const has=(x,y,k)=>{let [l,r]=ext(x,y);return l<=k&&k<r},conf=(x,y,k,dx,dy)=>{if(!has(x+dx,y+dy,k))return false;let a=dx?H(dx<0?x-1:x,y-1):H(x-1,dy<0?y-1:y),c=dx?H(dx<0?x-1:x,y):H(x,dy<0?y-1:y);return k+1<Math.min(a,c)||k>Math.max(a,c)},
find=x=>{if(!parent.has(x))parent.set(x,x);while(parent.get(x)!==x){parent.set(x,parent.get(parent.get(x)));x=parent.get(x)}return x},add=(x,i)=>{let u=x.join(','),v=plus(x,i,1).join(',');pairs.push([u,v]);chosen.add([u,v].sort().join(';'));parent.set(find(u),find(v));};
for(let x=0;x<6;x++)for(let y=0;y<6;y++){let [l,r]=ext(x,y);for(let k=l;k<r;k++){let cf=[[1,0],[-1,0],[0,1],[0,-1]].some(([dx,dy])=>conf(x,y,k,dx,dy));if(!cf||(x+y)%2===k%2)add([x,y,k,0],2)}if(l===r){let [a,z]=ext(x+1,y);if(a===z)add([x,y,l,0],0)}}
for(let [u,v] of pairs)if(Math.max(b.deg.get(u)||0,b.deg.get(v)||0)<4)throw Error('degree');
for(let [p,row] of b.rows){if(row.length===2&&chosen.has(row.slice().sort().join(';')))continue;let cnt=new Map();for(let v of row){let k=find(v);cnt.set(k,(cnt.get(k)||0)+1)}if([...cnt.values()].every(k=>k%2===0))throw Error('nonzero omitted transition '+p+' '+row)}
}
function ok(h){const H=(x,y)=>h[((x+6)%6)*6+(y+6)%6];for(let x=0;x<6;x++)for(let y=0;y<6;y++)for(let k=0;k<3;k++){let a=H(x,y)>k,b=H(x+1,y)>k,c=H(x,y+1)>k,d=H(x+1,y+1)>k;if(a===d&&b===c&&a!==b)return false}return true}
let seed=1,rng=()=>{seed=(1664525*seed+1013904223)>>>0;return seed/2**32};for(let i=0;i<500;i++){let h=Array(36).fill(0);for(let j=0;j<500;j++){let k=rng()*36|0,old=h[k];h[k]=rng()*4|0;if(!ok(h))h[k]=old;}check(h)}
console.log('PASS 500 arbitrary multilevel raw transition rows under conflict-independent vertical paths + uniform cycles');