const D=10n**24n,ceil=(a,b)=>(a+b-1n)/b,mul=(a,b)=>ceil(a*b,D),R=2402n*10n**20n,T=3922511n*10n**16n,V=1405n*10n**21n;
const N={4:240n,6:2560n,8:39840n,10:698112n,12:12226560n,14:203258880n,16:3257746560n};
function pow(x,n){let y=D;while(n--)y=mul(y,x);return y}
function S(m){let s=0n;for(let l of [4,6,8,10,12,14,16])if(l<=m)s+=N[l]*BigInt(l)*pow(R,l);return s}
function tr(m,j,infinite=false){let s=S(m),t=ceil(3n*mul(mul(V,T),mul(s,s)),64n);t=mul(t,pow(5n*T,j-1));if(infinite)t=ceil(t*D,D-5n*T);return t}
let a=tr(6,3),b=tr(12,4),c=tr(16,5,true),total=a+b+c;console.log(JSON.stringify({a:String(a),b:String(b),c:String(c),total:String(total),E:String(mul(total,total)),D:String(D)}));
