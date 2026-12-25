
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

const U=10n**12n,R=576000n,DEN=1000000n,ce=(a,b)=>(a+b-1n)/b,F=ce(64n*U,3n),VT=[1020n,1040n,1080n,1120n,1180n,1240n,1350n,1500n,1650n,1850n,2200n,2600n,3200n,4000n,5400n,7000n,10000n,16000n,22000n,43000n].map(x=>x*U/1000n),rp=Array.from({length:121},(_,k)=>ce(U*R**BigInt(k),DEN**BigInt(k)));
function gg(w,l,p,c,v1,v2){let t=Math.max(0,w+l-p),best=0n;for(let a=Math.max(0,t-l);a<=Math.min(w,t);a++){let b=t-a,keep=Math.max(a,b,t-c,0);let g=[ce(v1*v2,U),ce(F*v2*rp[a],U*U),ce(F*v1*rp[b],U*U),ce(F*F*rp[keep],U*U)].reduce((x,y)=>x<y?x:y);if(g>best)best=g}return best}
function bound(data){let total=0n,sector={},cert={},nfail=0,done=0;for(let [key,m]of Object.entries(data)){let[a,b]=key.split('|'),[q,w,n,pm,v1]=a.split(':').map(Number),[q2,l,n2,pm2,v2]=b.split(':').map(Number);if(q2!==q)throw Error('charge');let z=q.toString(2).replace(/0/g,'').length;if(![0,1,3,7].includes(q)){let qq=[0,1,3,7][z],ref=[qq,w,n,pm,v1].join(':')+'|'+[qq,l,n2,pm2,v2].join(':');if(JSON.stringify(m)!==JSON.stringify(data[ref]))throw Error('cubic moments');continue}
let M=m.M.map(BigInt),den=BigInt(m.den),grid=[],g=[];
for(let p=0;p<=pm+pm2;p++)for(let c=0;c<=Math.min(n2*pm,n*pm2,(4+pm2-2*n2)*pm,(4+pm-2*n)*pm2);c++){grid.push([1,p,c,p*p,p*c,c*c]);g.push(gg(w,l,p,c,VT[v1],VT[v2]))}
let A=grid.map(z=>[...z.map(x=>-x),...z]),bb=g.map(x=>-Number(x)/1e12),obj=M.map(x=>Number(x)/Number(M[0])),cc=[...obj.map(x=>-x),...obj],x=LP(A,bb,cc),coef;
if(!x){nfail++;coef=[g.reduce((a,b)=>a>b?a:b),0n,0n,0n,0n,0n]}else coef=Array.from({length:6},(_,i)=>BigInt(Math.ceil((x[i]-x[i+6])*1e12)));
let slack=0n;for(let i=0;i<grid.length;i++){let v=g[i]-coef.reduce((s,c,j)=>s+c*BigInt(grid[i][j]),0n);if(v>slack)slack=v}coef[0]+=slack;for(let i=0;i<grid.length;i++)if(coef.reduce((s,c,j)=>s+c*BigInt(grid[i][j]),0n)<g[i])throw Error('grid');
let cap=ce(coef.reduce((s,c,i)=>s+c*M[i],0n),den);if(cap<0n)throw Error('negative');let v=ce(cap*1201n**28n,5000n**28n);sector[q]=(sector[q]||0n)+v;cert[key]=coef.map(String);done++}
for(let[q,s]of Object.entries(sector))total+=s*BigInt([1,3,3,1][Number(q).toString(2).replace(/0/g,'').length]);return {total:String(total),sector:Object.fromEntries(Object.entries(sector).map(([k,v])=>[k,String(v)])),cert,nfail,done}}
