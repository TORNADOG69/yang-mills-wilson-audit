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
function check(h){let b=build(h),H=(x,y)=>h[((x+6)%6)*6+(y+6)%6],ext=(x,y)=>{let q=[H(x-1,y-1),H(x-1,y),H(x,y-1),H(x,y)];return [Math.min(...q),Math.max(...q),q]},pairs=[],cls=[[],[],[],[]];const add=(x,i,list)=>list.push([x.join(','),plus(x,i,1).join(',')]);
let V1=0,V2=0,T1=0,P=0,B=0,Q=0,J=0,Eu=0;
for(let x=0;x<6;x++)for(let y=0;y<6;y++){let [l,h,ss]=ext(x,y),d=h-l;if(d){if(d===1){V1++;add([x,y,l,0],2,pairs);let count=ss.filter(x=>x===h).length;if(count===1||count===3)T1++}else{V2++;add([x,y,(x+y)%2,0],2,pairs)}}else for(let i=0;i<2;i++){let nx=x+(i===0?1:0),ny=y+(i===1?1:0),[l2,h2]=ext(nx,ny);if(l2===h2){Eu++;add([x,y,l,0],i,cls[2*i+(i===0?x:y)%2])}}}
pairs.push(...cls.sort((a,b)=>b.length-a.length)[0]);let pair=new Map();for(let [u,v] of pairs){if(pair.has(u)||pair.has(v))throw Error('matching');pair.set(u,v);pair.set(v,u);if(Math.max(b.deg.get(u)||0,b.deg.get(v)||0)<4)throw Error('degree')}
let groups=new Map();for(let [p,row] of b.rows){if(row.length===2&&pair.get(row[0])===row[1]){let key=row.slice().sort().join(';');groups.set(key,(groups.get(key)||0)+1);continue;}if(!row.length||row.every(v=>pair.has(v)&&row.includes(pair.get(v))))throw Error('nonzero unselected row '+p+' '+row)}
for(let [u,v] of pairs){let key=[u,v].sort().join(';'),uu=u.split(',').map(Number),vv=v.split(',').map(Number),vert=uu[2]!==vv[2],[l,h,ss]=ext(uu[0],uu[1]),turn=vert&&h-l===1&&ss.filter(x=>x===h).length%2===1,n=groups.get(key);if(n<2||n>(vert&&h-l===1?2:4))throw Error('group size');if(turn&&Math.max(b.deg.get(u),b.deg.get(v))<5)throw Error('turn degree')}
function edge(a,c,L,H){return Math.max(0,Math.min(a,c)-L-1)+Math.max(0,H-Math.max(a,c)-1)}
let qV1=0,qV2=0,qT1=0,qEu=0;
for(let x=0;x<6;x++){
 qEu++; // one uniform separator boundary x-edge
 for(let j=0;j<4;j++) P+=Math.abs(H(x,j)-H(x+1,j))+Math.abs(H(x,j)-H(x,j+1));P+=H(x,0);
 for(let j=-1;j<=4;j++){let q=H(x,j),a=[H(x-1,j),H(x+1,j),H(x,j-1),H(x,j+1)];B+=Math.max(q,...a)-Math.min(q,...a);Q+=Math.max(0,Math.min(...a)-q)+Math.max(0,q-Math.max(...a));let [l,h]=ext(x,j),[lt,ht]=ext(x,j+1);J+=edge(H(x-1,j),q,Math.min(l,lt),Math.max(h,ht));if(l===h&&lt===ht)qEu++}
 for(let j=0;j<=4;j++){let [l,h,ss]=ext(x,j),[lr,hr]=ext(x+1,j),d=h-l;if(d===1){qV1++;if(ss.filter(x=>x===h).length%2===1)qT1++}if(d===2)qV2++;J+=edge(H(x,j-1),H(x,j),Math.min(l,lr),Math.max(h,hr));if(l===h&&lr===hr)qEu++}
}
if(P!==b.C.size-36||Q!==b.Q.size||8*36+4*P+B+J!==b.D.size||qV1!==V1||qV2!==V2||qT1!==T1||qEu!==Eu)throw Error('strip counts '+JSON.stringify({P,Q,B,J,qV1,V1,qV2,V2,qT1,T1,qEu,Eu}));
}
function ok(h){const H=(x,y)=>h[((x+6)%6)*6+(y+6)%6];for(let x=0;x<6;x++)for(let y=0;y<6;y++)for(let k=0;k<2;k++){let a=H(x,y)>k,b=H(x+1,y)>k,c=H(x,y+1)>k,d=H(x+1,y+1)>k;if(a===d&&b===c&&a!==b)return false}return true}
let seed=1,rng=()=>{seed=(1664525*seed+1013904223)>>>0;return seed/2**32};for(let i=0;i<500;i++){let h=Array(36).fill(0);for(let j=0;j<500;j++){let x=rng()*6|0,y=rng()*4|0,k=x*6+y,q=h[k];h[k]=rng()*3|0;if(!ok(h))h[k]=q}check(h)}
console.log('PASS 500 ternary nested band profiles, raw matching groups and exact local counters');