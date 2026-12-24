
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

const U=10n**12n,R=576000n,DEN=1000000n,ce=(a,b)=>(a+b-1n)/b,F=[0n,ce(448n*U,9n),ce(224n*U,3n),ce(2048n*U,9n),ce(2432n*U,9n)],VT=[3100n,3200n,3500n,4000n,4500n,5000n,6000n,7000n,8000n,10000n,12000n,16000n,20000n,30000n,40000n].map(x=>x*U/1000n),kappa=ce(U+3n*341953000000n,4n),rp=Array.from({length:65},(_,k)=>ce(U*R**BigInt(2*k),DEN**BigInt(2*k))),V=(v,t)=>v<=2?VT[t]:ce(F[v]*kappa,U);
function gg(k,l,p,q,c,t1,t2,v1,v2){let a=k-p,b=l-q,keep=Math.max(a,b,a+b-c,0),f1=F[t1],f2=F[t2],u=V(t1,v1),v=V(t2,v2);return [ce(u*v,U),ce(f1*v*rp[a],U*U),ce(f2*u*rp[b],U*U),ce(f1*f2*rp[keep],U*U)].reduce((x,y)=>x<y?x:y)}
function bound(data){let sec={},cert={},nfail=0,done=0;for(let[key,m]of Object.entries(data)){let[a,b]=key.split('|'),[q,k,t1,v1]=a.split(':').map(Number),[q2,l,t2,v2]=b.split(':').map(Number);if(q2!==q)throw Error('charge');let z=q.toString(2).replace(/0/g,'').length;if(![0,1,3,7].includes(q)){let qq=[0,1,3,7][z],ref=[qq,k,t1,v1].join(':')+'|'+[qq,l,t2,v2].join(':');if(JSON.stringify(m)!==JSON.stringify(data[ref]))throw Error('cubic moments');continue}
let M=m.M.map(BigInt),den=BigInt(m.den),grid=[],g=[];
for(let p=0;p<=k;p++)for(let r=0;r<=l;r++)for(let c=0;c<=4*Math.min(k,l);c++){grid.push([1,p,r,c,p*p,p*r,p*c,r*r,r*c,c*c]);g.push(gg(k,l,p,r,c,t1,t2,v1,v2))}
let A=grid.map(z=>[...z.map(x=>-x),...z]),bb=g.map(x=>-Number(x)/1e12),obj=M.map(x=>Number(x)/Number(M[0])),cc=[...obj.map(x=>-x),...obj],x=LP(A,bb,cc),coef;
if(!x){nfail++;coef=[g.reduce((a,b)=>a>b?a:b),0n,0n,0n,0n,0n,0n,0n,0n,0n]}else coef=Array.from({length:10},(_,i)=>BigInt(Math.ceil((x[i]-x[i+10])*1e12)));
let slack=0n;for(let i=0;i<grid.length;i++){let v=g[i]-coef.reduce((s,c,j)=>s+c*BigInt(grid[i][j]),0n);if(v>slack)slack=v}coef[0]+=slack;for(let i=0;i<grid.length;i++)if(coef.reduce((s,c,j)=>s+c*BigInt(grid[i][j]),0n)<g[i])throw Error('grid');let cap=ce(coef.reduce((s,c,i)=>s+c*M[i],0n),den);if(cap<0n)throw Error('negative');let v=ce(cap*1201n**28n,5000n**28n),tag=[t1,t2,q].join(':');sec[tag]=(sec[tag]||0n)+v;cert[key]=coef.map(String);done++}
return {sector:Object.fromEntries(Object.entries(sec).map(([k,v])=>[k,String(v)])),cert,nfail,done}}
