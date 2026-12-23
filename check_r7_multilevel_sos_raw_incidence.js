// Raw incidence check of multilevel smooth SOS D_out formula
const L=[6,6,8,6],norm=x=>x.map((q,i)=>(q%L[i]+L[i])%L[i]),plus=(x,i,d)=>{let y=x.slice();y[i]+=d;return norm(y)},pk=(x,i,j)=>norm(x).join(',')+';'+i+','+j,ek=(x,i)=>norm(x).join(',')+';'+i;
function faceEdges(x,i,j){return [ek(x,i),ek(x,j),ek(plus(x,i,1),j),ek(plus(x,j,1),i)]}
function test(h){const H=(x,y)=>h[((x+6)%6)*6+(y+6)%6],C=new Map();let P=0,B=0,J=0;const add=(x,i,j)=>C.set(pk(x,i,j),[norm(x),i,j]);const ext=(x,y)=>{let q=[H(x-1,y-1),H(x-1,y),H(x,y-1),H(x,y)];return [Math.min(...q),Math.max(...q)]};
for(let x=0;x<6;x++)for(let y=0;y<6;y++){let q=H(x,y);add([x,y,q,0],0,1);let vals=[q,H(x-1,y),H(x+1,y),H(x,y-1),H(x,y+1)];B+=Math.max(...vals)-Math.min(...vals);
for(let i of [0,1]){let b=i===0?H(x,y-1):H(x-1,y),lo=Math.min(b,q),hi=Math.max(b,q),v=ext(x,y),w=ext(x+(i===0?1:0),y+(i===1?1:0));P+=hi-lo;J+=Math.max(0,lo-Math.min(v[0],w[0])-1)+Math.max(0,Math.max(v[1],w[1])-hi-1);
for(let k=lo;k<hi;k++)add([x,y,k,0],i,2)}
}
if(C.size!==36+P)throw Error('area');let edges=new Map(),vertexLinks=new Map();
for(let [x,i,j] of C.values()){
 const keys=faceEdges(x,i,j);for(let e of keys)edges.set(e,(edges.get(e)||0)+1);
 // At each corner, connect its two signed outgoing surface directions in vertex link.
 for(let a of [0,1])for(let b of [0,1]){let v=plus(plus(x,i,a),j,b).join(','),g=vertexLinks.get(v)||new Map(),d1=2*i+a,d2=2*j+b;if(!g.has(d1))g.set(d1,[]);if(!g.has(d2))g.set(d2,[]);g.get(d1).push(d2);g.get(d2).push(d1);vertexLinks.set(v,g)}}
let smooth=[...edges.values()].every(q=>q===2);for(let g of vertexLinks.values()){let stack=[g.keys().next().value],seen=new Set(stack);while(stack.length){let d=stack.pop();if(g.get(d).length!==2)smooth=false;for(let k of g.get(d))if(!seen.has(k)){seen.add(k);stack.push(k)}}if(seen.size!==g.size)smooth=false}
if(!smooth)throw Error('threshold-smoothness sample failure');
let touched=new Set();for(let e of edges.keys()){let [sx,si]=e.split(';'),x=sx.split(',').map(Number),i=Number(si);for(let j=0;j<4;j++)if(j!==i){touched.add(pk(x,Math.min(i,j),Math.max(i,j)));touched.add(pk(plus(x,j,-1),Math.min(i,j),Math.max(i,j)))}}
for(let p of C.keys())touched.delete(p);if(touched.size!==8*36+4*P+B+J)throw Error('D formula '+touched.size+' '+(8*36+4*P+B+J));
return {P,B,J}};
function ok(h){const H=(x,y)=>h[((x+6)%6)*6+(y+6)%6];for(let x=0;x<6;x++)for(let y=0;y<6;y++)for(let k=0;k<3;k++){let a=H(x,y)>k,b=H(x+1,y)>k,c=H(x,y+1)>k,d=H(x+1,y+1)>k;if(a===d&&b===c&&a!==b)return false}return true}
let seed=1,rng=()=>{seed=(1664525*seed+1013904223)>>>0;return seed/2**32};for(let i=0;i<500;i++){let h=Array(36).fill(0);for(let j=0;j<500;j++){let k=rng()*36|0,old=h[k];h[k]=rng()*4|0;if(!ok(h))h[k]=old;}test(h)}console.log('PASS 500 non-checkerboard multilevel raw incidence, vertex links, exact D formula');