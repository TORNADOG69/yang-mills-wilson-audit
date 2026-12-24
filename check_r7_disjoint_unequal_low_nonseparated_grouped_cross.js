const N=64, dirs=[0,1,2],idx=(x,y,z)=>x+4*y+16*z,xyz=x=>[x%4,Math.floor(x/4)%4,Math.floor(x/16)];function step(x,d,s){let a=xyz(x);a[d]=(a[d]+s+4)%4;return idx(...a)}const nbr=Array.from({length:64},(_,x)=>Array.from({length:6},(_,i)=>step(x,i>>1,i%2?-1:1)));function edge(x,y){for(let d=0;d<3;d++){if(step(x,d,1)===y)return 3*x+d;if(step(y,d,1)===x)return 3*y+d}throw Error("bad")};const ewrap=Array.from({length:192},(_,e)=>xyz(Math.floor(e/3))[e%3]===3?1<<(e%3):0);function loops(L){let out=[];for(let root=0;root<64;root++){let path=[root],used=1n<<BigInt(root);function dfs(x,mask){if(path.length===L){if(!nbr[x].includes(root)||path[1]>x)return;let ee=[],q=0;for(let i=0;i<L;i++){let e=edge(path[i],path[(i+1)%L]);ee.push(e);q^=ewrap[e]}out.push({v:path.slice(),vm:mask,e:ee.sort((a,b)=>a-b),q});return}for(let y of nbr[x])if(y>root&&!(mask&(1n<<BigInt(y)))){path.push(y);dfs(y,mask|(1n<<BigInt(y)));path.pop()}}dfs(root,used)}return out}
const L4=loops(4),L6=loops(6),L8=loops(8);let counts=l=>Array.from({length:8},(_,q)=>l.filter(a=>a.q===q).length);
const CF=Array.from({length:192},()=>new Uint8Array(192));for(let e=0;e<192;e++)CF[e][e]=1;for(let x=0;x<64;x++)for(let i=0;i<3;i++)for(let j=i+1;j<3;j++){let es=[3*x+i,3*x+j,3*step(x,i,1)+j,3*step(x,j,1)+i];for(let e of es)for(let f of es)CF[e][f]=1}
const POP=Uint8Array.from({length:4096},(_,x)=>x.toString(2).replace(/0/g,'').length), BIT=Array.from({length:192},(_,e)=>1n<<BigInt(e)), perms=[[0,1,2],[0,2,1],[1,0,2],[1,2,0],[2,0,1],[2,1,0]];
const transforms=[];for(let p of perms)for(let s=0;s<8;s++)for(let t=0;t<64;t++){let sh=xyz(t),vm=Array.from({length:64},(_,v)=>{let a=xyz(v);return idx(...p.map((d,j)=>(sh[j]+((s>>j&1)?-a[d]:a[d])+4)%4))});let em=Uint8Array.from({length:192},(_,e)=>edge(vm[e/3|0],vm[step(e/3|0,e%3,1)]));transforms.push(em)}
const emask=es=>es.reduce((m,e)=>m|BIT[e],0n);for(let l of L4.concat(L6,L8))l.em=emask(l.e);
function tm(l,t){let m=0n;for(let e of l.e)m|=BIT[t[e]];return m}
function orbits(X,Y,typ){let mx=new Map(X.map((x,i)=>[x.em,i])),my=new Map(Y.map((y,i)=>[y.em,i])),seen=new Set,reps=[];for(let i=0;i<X.length;i++)if(!seen.has(i)){let a=X[i],os=new Set,stab=[];for(let t of transforms){let j=mx.get(tm(a,t));if(j===undefined)throw Error("A orb");os.add(j);if(j===i)stab.push(t)}for(let j of os)seen.add(j);let by=new Set;for(let j=0;j<Y.length;j++){if(by.has(j)||(a.vm&Y[j].vm))continue;let b=Y[j],s=new Set;for(let t of stab){let l=my.get(tm(b,t));if(l===undefined||(a.vm&Y[l].vm))throw Error("B orb");s.add(l)}for(let l of s)by.add(l);reps.push({a,b,n:os.size*s.size,typ,q:a.q^b.q})}}return reps}
let reps=orbits(L4,L8,48).concat(orbits(L6,L6,66)),countMap={};for(let x of reps)countMap[x.typ]=(countMap[x.typ]||0)+x.n;if(countMap[48]!==6566400||countMap[66]!==4410240)throw Error("orbit count "+JSON.stringify(countMap));
const U=1000000000n,R=658048n,R2=341953n,DEN=1000000n,ceil=(a,b)=>(a+b-1n)/b,C=x=>BigInt(Math.ceil(x*1e9-1e-6));
const V1=k=>U+ceil(3n*U*R2**BigInt(k),DEN**BigInt(k)),V=(k1,k2)=>ceil(V1(k1)*V1(k2),U),rho=n=>ceil(16n*U*R**BigInt(2*n),DEN**BigInt(2*n)),rho4=n=>ceil(4n*U*R**BigInt(2*n),DEN**BigInt(2*n));
const ETA={4:[1517000000,1260000000,1260000000,0,1260000000,0,0,0],6:[71120000000,7136000000,7136000000,0,7136000000,0,0,0],8:[1125000000000,651000000000,651000000000,103000000000,651000000000,103000000000,103000000000,0]};
const LOWV={4:[1,4,4,0,4,0,0,0],6:[2,4,4,0,4,0,0,0],8:[3,4,4,4,4,4,4,0]};
const etaZ=[20254000000000000n,5851000000000000n,709000000000000n,0n]; // weighted caps at 1e18
const fullZ=etaZ.map(x=>Number(ceil(x*100000n**10n*U,10n**18n*24019n**10n))); // unweighted units U
const powV=Array.from({length:13},(_,i)=>V1(i)),powR=Array.from({length:13},(_,i)=>rho(i)),powR4=Array.from({length:13},(_,i)=>rho4(i));
const cm=new Uint16Array(12),es=new Uint16Array(12),out={};function best(mask){if(!mask)return 0;let out=0,v=-1,max=0;for(let z=mask;z;){let b=z&-z,i=31-Math.clz32(b),deg=POP[cm[i]&mask];z^=b;if(deg===1){mask^=b;out|=b}else if(deg>max){max=deg;v=i}}if(v<0)return out;let a=(1<<v)|best(mask&~cm[v]),b=best(mask&~(1<<v));return out|(POP[a]>=POP[b]?a:b)}
function exact(mp,ss,k){let f=Int32Array.from(ss,x=>mp.get(x)||0);for(let i=0;i<k;i++)for(let x=0;x<f.length;x++)if(!(x>>i&1))f[x]-=f[x|(1<<i)];if(f.some(x=>x<0)||f.reduce((a,b)=>a+b,0)!==(mp.get(0n)||0))throw Error('mobius');return f}


const SEP=Array.from({length:16},()=>new Uint8Array(16));function arc(s,l){let z=0;for(let i=0;i<=l;i++)z|=1<<((s+i)%4);return z}
for(let x=1;x<16;x++)for(let y=1;y<16;y++)for(let sf=0;sf<4;sf++)for(let lf=0;lf<=2;lf++)if(!(x&~arc(sf,lf)))for(let sc=0;sc<4;sc++)for(let lc=0;lc<=2;lc++)if(!(y&~arc(sc,lc))){let d1=(sc-sf+4)%4-lf,d2=4-lf-lc-d1;if(d1>=1&&d2>=1)SEP[x][y]=1}
for(let a of L4.concat(L6,L8)){a.sl=[0,0,0];for(let v of a.v){let p=xyz(v);for(let d=0;d<3;d++)a.sl[d]|=1<<p[d]}}
function sep(a,b,c){for(let d=0;d<3;d++){let x=a.sl[d],y=b.sl[d],z=c.sl[d];if(SEP[x|y][z]||SEP[x|z][y]||SEP[y|z][x])return true}return false;}
let sepcounts={},allcounts={};

function masks12(cm){let out=[];function rec(i,S,forbid){if(i===12){let maximal=true;for(let j=0;j<12;j++)if(!(forbid>>j&1)){maximal=false;break}if(maximal)out.push(S);return;}rec(i+1,S,forbid);if(!(forbid>>i&1))rec(i+1,S|(1<<i),forbid|cm[i]);}rec(0,0,0);return out}
let maxmask=0,totm=0;
for(let rep of reps){let {a,b,typ,q,n}=rep,L=a.e.length;es.set(a.e,0);es.set(b.e,L);for(let i=0;i<12;i++)cm[i]=1<<i;for(let i=0;i<12;i++)for(let j=0;j<i;j++)if(CF[es[i]][es[j]]){cm[i]|=1<<j;cm[j]|=1<<i}
 let masks=masks12(cm),aMask=(1<<L)-1;maxmask=Math.max(maxmask,masks.length);totm+=masks.length;
 for(let D of [4,6]){if(!ETA[D][q])continue;let ls=D===4?L4:L6, f=new Int32Array(4096),sepN=0,allN=0;for(let l of ls)if(l.q===q){allN++;if(sep(a,b,l)){sepN++;continue}let J=0;for(let i=0;i<12;i++)if(l.em&BIT[es[i]])J|=1<<i;f[J]++}
 let entries=[];for(let J=0;J<4096;J++)if(f[J])entries.push([J,f[J]]);
 let eta=ETA[D][q],lv=Number(V1(LOWV[D][q])),bestS=null;for(let mask of masks){let k1=POP[mask&aMask],k2=POP[mask&~aMask],vH=V(k1,k2),group=new Map;for(let[J,n]of entries){let m=J&mask;group.set(m,(group.get(m)||0)+n)}let t=0n;for(let[J,n]of group){let a=k1-POP[J&aMask],b=k2-POP[J&~aMask],z=[vH,powR[a+b],ceil(powR4[a]*powV[k2],U),ceil(powR4[b]*powV[k1],U)],vcond=z.reduce((x,y)=>x<y?x:y);t+=BigInt(Math.min(eta,n*lv))*vcond;}let g=BigInt(Math.min(eta,(allN-sepN)*lv))*vH;if(g<t)t=g;if(bestS===null||t<bestS)bestS=t}
 let key=[typ,POP[q],D].join(':');out[key]=(out[key]||0n)+BigInt(n)*bestS;sepcounts[key]=(sepcounts[key]||0n)+BigInt(n*sepN);allcounts[key]=(allcounts[key]||0n)+BigInt(n*allN);
}
}const res={},sc={},ac={};for(let [key,x] of Object.entries(out)){let [ty,z,D]=key.split(':'),exp=12+(+D),den=BigInt(ty==='66'?2:1)*BigInt((z==='1'||z==='2')?3:1);res[key]=String(ceil(x*24025n**BigInt(exp)*10n**12n,den*U*U*100000n**BigInt(exp)));sc[key]=String(sepcounts[key]/den);ac[key]=String(allcounts[key]/den)}
console.log(JSON.stringify({rep:reps.length,maxmask,totm,res,sc,ac}));