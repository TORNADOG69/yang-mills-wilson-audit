function LP(A,b,c){
 const m=b.length,n=c.length,B=new Int32Array(m),N=new Int32Array(n+1),D=Array.from({length:m+2},()=>new Float64Array(n+2)),EPS=1e-9;
 for(let i=0;i<m;i++){for(let j=0;j<n;j++)D[i][j]=A[i][j];B[i]=n+i;D[i][n]=-1;D[i][n+1]=b[i]}
 for(let j=0;j<n;j++){N[j]=j;D[m][j]=-c[j]}N[n]=-1;D[m+1][n]=1;
 function pivot(r,s){let inv=1/D[r][s];for(let i=0;i<m+2;i++)if(i!==r){let x=D[i][s]*inv;if(Math.abs(x)>1e-18)for(let j=0;j<n+2;j++)if(j!==s)D[i][j]-=D[r][j]*x}
 for(let j=0;j<n+2;j++)if(j!==s)D[r][j]*=inv;for(let i=0;i<m+2;i++)if(i!==r)D[i][s]*=-inv;D[r][s]=inv;let t=B[r];B[r]=N[s];N[s]=t}
 function simplex(phase){let x=phase===1?m+1:m;for(let it=0;it<10000;it++){let s=-1;for(let j=0;j<=n;j++){if(phase===2&&N[j]===-1)continue;if(s<0||D[x][j]<D[x][s]-EPS||Math.abs(D[x][j]-D[x][s])<=EPS&&N[j]<N[s])s=j}if(D[x][s]>=-EPS)return true;let r=-1;for(let i=0;i<m;i++)if(D[i][s]>EPS){if(r<0)r=i;else{let a=D[i][n+1]/D[i][s],b=D[r][n+1]/D[r][s];if(a<b-EPS||Math.abs(a-b)<=EPS&&B[i]<B[r])r=i}}if(r<0)return false;pivot(r,s)}return false}
 let r=0;for(let i=1;i<m;i++)if(D[i][n+1]<D[r][n+1])r=i;if(D[r][n+1]<-EPS){pivot(r,n);if(!simplex(1)||D[m+1][n+1]<-EPS||Math.abs(D[m+1][n+1])>1e-7)return null;for(let i=0;i<m;i++)if(B[i]===-1){let s=0;for(let j=1;j<=n;j++)if(D[i][j]<D[i][s]-EPS||Math.abs(D[i][j]-D[i][s])<=EPS&&N[j]<N[s])s=j;pivot(i,s)}}
 if(!simplex(2))return null;let x=new Float64Array(n);for(let i=0;i<m;i++)if(B[i]<n)x[B[i]]=D[i][n+1];return x
}

const U=10n**12n,R=658048n,A=576000n,R2=275000n,DEN=1000000n,ceil=(a,b)=>(a+b-1n)/b;
const V=k=>U+ceil(3n*U*R2**BigInt(k),DEN**BigInt(k));
const POW=Array.from({length:65},(_,m)=>A**BigInt(2*Math.min(m,11))*R**BigInt(2*Math.max(0,m-11))),DD=Array.from({length:65},(_,m)=>DEN**BigInt(2*m));
const VV=Array.from({length:33},(_,k)=>V(k));
function gg(k,l,p,q,c){let a=k-p,b=l-q,keep=Math.max(a,b,a+b-c,0),joint=0n;for(let t=Math.max(0,keep-b);t<=Math.min(a,keep);t++){let z=POW[t]*POW[keep-t];if(z>joint)joint=z}return [ceil(VV[k]*VV[l],U),ceil(4n*VV[l]*POW[a],DD[a]),ceil(4n*VV[k]*POW[b],DD[b]),ceil(16n*U*joint,DD[keep])].reduce((x,y)=>x<y?x:y)}
function boundSplit(data,ell,kell){let total=0n,sec={},cert={},nfail=0;for(let [key,m] of Object.entries(data)){let [a,b]=key.split('|'),[q,k]=a.split(':').map(Number),l=Number(b.split(':')[1]),M=m.M.map(BigInt),den=BigInt(m.den),grid=[],g=[];
 for(let p=0;p<=k;p++)for(let q=0;q<=l;q++)for(let c=0;c<=4*Math.min(k,l);c++){grid.push([1,p,q,c,p*p,p*q,p*c,q*q,q*c,c*c]);g.push(gg(k,l,p,q,c))}
 let obj=M.map(x=>Number(x)/Number(M[0])),cc=[...obj.map(x=>-x),...obj],active=new Set(),x=null,coef;
 for(let i=0;i<grid.length;i++){let [_,p,q,c]=grid[i];if((p===0||p===k||p%3===0)&&(q===0||q===l||q%3===0)&&(c===0||c===4*Math.min(k,l)||c%(Math.max(2,Math.min(k,l)))===0))active.add(i)}
 for(let round=0;round<16;round++){let ids=[...active],A=ids.map(i=>[...grid[i].map(x=>-x),...grid[i]]),bb=ids.map(i=>-Number(g[i])/1e12);for(let j=0;j<20;j++){let row=Array(20).fill(0);row[j]=1;A.push(row);bb.push(1000)}x=LP(A,bb,cc);if(!x)break;let c0=Array.from({length:10},(_,i)=>x[i]-x[i+10]),viol=[];for(let i=0;i<grid.length;i++)if(!active.has(i)){let v=Number(g[i])/1e12-c0.reduce((t,c,j)=>t+c*grid[i][j],0);if(v>1e-8)viol.push([v,i]);}if(!viol.length)break;viol.sort((a,b)=>b[0]-a[0]);for(let [v,i]of viol.slice(0,40))active.add(i);}
 if(!x){nfail++;coef=[g.reduce((a,b)=>a>b?a:b),...Array(9).fill(0n)]}else coef=Array.from({length:10},(_,i)=>BigInt(Math.ceil((x[i]-x[i+10])*1e12)));
 let slack=0n;for(let i=0;i<grid.length;i++){let v=g[i]-coef.reduce((s,c,j)=>s+c*BigInt(grid[i][j]),0n);if(v>slack)slack=v}coef[0]+=slack;
 for(let i=0;i<grid.length;i++)if(coef.reduce((s,c,j)=>s+c*BigInt(grid[i][j]),0n)<g[i])throw Error('grid violation');
 let cap=ceil(coef.reduce((s,c,i)=>s+c*M[i],0n),den);if(cap<0n)throw Error('negative');total+=cap;sec[q]=(sec[q]||0n)+cap;cert[key]=coef.map(String)
 }let w=x=>ceil(x*1201n**BigInt(ell+kell),5000n**BigInt(ell+kell));return {total:String(w(total)),sector:Object.fromEntries(Object.entries(sec).map(([k,v])=>[k,String(w(v))])),cert,nfail}}

// invoke boundSplit(momentData,ell,kell); exact grid verification, final rational kinetic factor.

function boundSplitSym(data,L,K){
 let rep={},map={};for(let [key,m] of Object.entries(data)){let [a,b]=key.split('|'),[q,k]=a.split(':').map(Number),l=Number(b.split(':')[1]),t=q.toString(2).replace(/0/g,'').length,r=[0,1,3,7][t],key2=r+':'+k+'|'+r+':'+l;if(!data[key2]||JSON.stringify(data[key2])!==JSON.stringify(m))throw Error('symmetry '+key);map[key]=key2;rep[key2]=data[key2]}
 let base=boundSplit(rep,L,K),tot=0n,sec={},cert={};for(let [key,m] of Object.entries(data)){let q=Number(key.split(':')[0]),c=base.cert[map[key]].map(BigInt),M=m.M.map(BigInt),den=BigInt(m.den),cap=ceil(c.reduce((s,x,i)=>s+x*M[i],0n),den);if(cap<0n)throw Error('negative');tot+=cap;sec[q]=(sec[q]||0n)+cap;cert[key]=base.cert[map[key]]}
 let w=x=>ceil(x*1201n**BigInt(L+K),5000n**BigInt(L+K));return {total:String(w(tot)),sector:Object.fromEntries(Object.entries(sec).map(([k,v])=>[k,String(w(v))])),cert,nfail:base.nfail,representativeBuckets:Object.keys(rep).length}
}

if(typeof require!=="undefined"&&require.main===module){const fs=require("fs"),path=require("path");let [group,L,K]=process.argv.slice(2);L=+L;K=+K;let dir=path.join(__dirname,"data"),f=fs.readdirSync(dir).filter(n=>n===group+".json"||n.startsWith(group+"_part")),data={};if(!f.length)throw Error("missing data "+group);for(let n of f){let d=JSON.parse(fs.readFileSync(path.join(dir,n),"utf8"));for(let [k,v] of Object.entries(d)){if(k in data)throw Error("duplicate group "+k);data[k]=v}}let ans;try{ans=boundSplitSym(data,L,K)}catch(e){ans=boundSplit(data,L,K)}let out=path.join(__dirname,group+"_dual576_certificate.json");fs.writeFileSync(out,JSON.stringify(ans));console.log(JSON.stringify({group,total:ans.total,sector:ans.sector,nfail:ans.nfail}));}
