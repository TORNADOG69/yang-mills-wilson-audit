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
function check(h,Ht,removed,delta){let a=build(h),b=build(Ht),H=(x,y)=>h[((x+6)%6)*6+(y+6)%6],boundary=(x,y)=>new Set([H(x-1,y-1),H(x-1,y),H(x,y-1),H(x,y)]).size>1;
if(b.C.size!==a.C.size+6*delta||b.D.size>a.D.size+43*delta||b.Q.size!==a.Q.size)throw Error('tower incidence');

let pairs=[],cls=[[],[],[],[]];const add=(x,i,list)=>list.push([x.join(','),plus(x,i,1).join(',')]);
for(let x=0;x<6;x++)for(let y=0;y<6;y++){if(boundary(x,y)){if(!removed.has(x+','+y))add([x,y,0,0],2,pairs);}else for(let i=0;i<2;i++){let nx=x+(i===0?1:0),ny=y+(i===1?1:0);if(!boundary(nx,ny))add([x,y,H(x,y),0],i,cls[2*i+(i===0?x:y)%2])}}
pairs.push(...cls.sort((a,b)=>b.length-a.length)[0]);let pair=new Map();for(let [u,v] of pairs){if(pair.has(u)||pair.has(v))throw Error('matching');pair.set(u,v);pair.set(v,u);if(Math.max(b.deg.get(u)||0,b.deg.get(v)||0)<4)throw Error('degree')}
for(let [p,row] of b.rows){if(row.length===2&&pair.get(row[0])===row[1])continue;if(!row.length||row.every(v=>pair.has(v)&&row.includes(pair.get(v))))throw Error('nonzero unselected row '+p+' '+row)}
}
let seed=3,rng=()=>{seed=(1664525*seed+1013904223)>>>0;return seed/2**32};for(let i=0;i<1000;i++){let h=Array(36).fill(0);for(let j=0;j<300;j++){let k=rng()*36|0;h[k]^=1;if(!ok(h))h[k]^=1}let H=(x,y)=>h[((x+6)%6)*6+(y+6)%6],Ht=h.slice(),removed=new Set(),delta=0;for(let x=0;x<6;x++)for(let y=0;y<6;y++)for(let d=0;d<2;d++){let nx=(x+(d===0?1:0))%6,ny=(y+(d===1?1:0))%6;if(!H(x,y)||!H(nx,ny))continue;let count=(x,y)=>H(x-1,y)+H(x+1,y)+H(x,y-1)+H(x,y+1);if(count(x,y)!==1||count(nx,ny)!==1)continue;let layers=rng()*6|0;if(!layers)continue;Ht[x*6+y]=Ht[nx*6+ny]=1+layers;delta+=layers;removed.add(nx+','+ny)}check(h,Ht,removed,delta)}
console.log('PASS 1000 isolated domino plateau profiles, exact raw rows after remove one selected internal-edge endpoint, cavity bound');