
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

const U=10n**12n,R=658048n,R2=341953n,DEN=1000000n,ce=(a,b)=>(a+b-1n)/b,V=4800000000000n;
function gg(w,l,p,q,c){let a=w-p,b=2*l-q,keep=Math.max(a,b,a+b-c,0),vL=U+ce(3n*U*R2**BigInt(l),DEN**BigInt(l));return [ce(V*vL,U),ce(12n*vL*R**BigInt(a),DEN**BigInt(a)),ce(4n*V*R**BigInt(b),DEN**BigInt(b)),ce(48n*U*R**BigInt(keep),DEN**BigInt(keep))].reduce((a,b)=>a<b?a:b)}
function bound(data,L){let sec={},cert={},nfail=0,done=0;const kinetic=k=>[39227n**BigInt(k)*1201n**BigInt(12-2*k+L),1000000n**BigInt(k)*5000n**BigInt(12-2*k+L)];
for(let[key,m]of Object.entries(data)){let [a,b]=key.split('|'),[q,k,w]=a.split(':').map(Number),[q2,l]=b.split(':').map(Number);if(q2!==q)throw Error('charge');let z=q.toString(2).replace(/0/g,'').length;if(![0,1,3,7].includes(q)){let qq=[0,1,3,7][z],ref=qq+':'+k+':'+w+'|'+qq+':'+l;if(JSON.stringify(m)!==JSON.stringify(data[ref]))throw Error('cubic moment');continue}
let s=m.M.map(BigInt),M=s,den=BigInt(m.den),grid=[],g=[];
for(let p=0;p<=w;p++)for(let q=0;q<=2*l;q+=2)for(let c=0;c<=4*Math.min(w,2*l);c+=2){grid.push([1,p,q,c,p*p,p*q,p*c,q*q,q*c,c*c]);g.push(gg(w,l,p,q,c))}
let A=grid.map(z=>[...z.map(x=>-x),...z]),bb=g.map(x=>-Number(x)/1e12),obj=M.map(x=>Number(x)/Number(M[0])),cc=[...obj.map(x=>-x),...obj],x=LP(A,bb,cc),coef;
if(!x){nfail++;coef=[g.reduce((a,b)=>a>b?a:b),0n,0n,0n,0n,0n,0n,0n,0n,0n]}else coef=Array.from({length:10},(_,i)=>BigInt(Math.ceil((x[i]-x[i+10])*1e12)));
let slack=0n;for(let i=0;i<grid.length;i++){let v=g[i]-coef.reduce((s,c,j)=>s+c*BigInt(grid[i][j]),0n);if(v>slack)slack=v}coef[0]+=slack;for(let i=0;i<grid.length;i++)if(coef.reduce((s,c,j)=>s+c*BigInt(grid[i][j]),0n)<g[i])throw Error('grid');
let cap=ce(coef.reduce((s,c,i)=>s+c*M[i],0n),den);if(cap<0n)throw Error('negative');let[la,da]=kinetic(k),v=ce(cap*la,da);sec[q]=(sec[q]||0n)+v;cert[key]=coef.map(String);done++}
return {sector:Object.fromEntries(Object.entries(sec).map(([k,v])=>[k,String(v)])),cert,nfail,done}}
// invoke bound(data,L); exact outward LP majorant.
