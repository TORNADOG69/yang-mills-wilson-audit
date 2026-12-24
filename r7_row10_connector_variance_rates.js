const fs=require('fs');
let dc=[[16n,3n],[12n,1n]],bpow=new Map(),bs=fs.readFileSync('/tmp/r7_row10_connector_variance.out','utf8').trim().split('\n').map(l=>l.split(' ').slice(0,2).map(Number)),out=[];
let fund=[1000,539,539,545,550,555,560,564,567,571,574,576],adj=[1000,216,228,239,246,252,257,262,266,269,272,274],pair=[1000,482,483,484,485,486,487,488,488,489,490,490];
function gpow(d){if(!bpow.has(d))bpow.set(d,[199n**BigInt(d),200n**BigInt(d)]);return bpow.get(d)}
for(let [th,B] of bs){let max=0,rates=new Int16Array(2*11*6);for(let a=0;a<=1;a++)for(let p=0;p<=5;p++)for(let s=0;s+2*p<=10;s++){
 let b=a+p+s,[dn,dd]=dc[th],bn=BigInt(B),bd=1000n;
 let n1=dn*BigInt(fund[b])**BigInt(2*s)*BigInt(adj[b])**BigInt(2*a)*BigInt(pair[b])**BigInt(2*p),d1=dd*1000n**BigInt(2*b),n2=bn*86n**BigInt(s+p)*47n**BigInt(a),d2=bd*100n**BigInt(b);
 let [n,d]=n1*d2<n2*d1?[n1,d1]:[n2,d2];
 let approx=Math.min(Number(dn)/Number(dd)*(fund[b]/1000)**(2*s)*(adj[b]/1000)**(2*a)*(pair[b]/1000)**(2*p),Number(bn)/1000*.86**(s+p)*.47**a);
 let k=Math.max(0,Math.floor(Math.log(approx/(Number(bn)/1000))/Math.log(.995)));
 function ge(k){let[u,v]=gpow(k);return bn*u*d>=n*bd*v}
 while(k&&!ge(k))k--;while(ge(k+1))k++;if(!ge(k)||ge(k+1))throw Error("rate");
 rates[(a*11+s)*6+p]=k;max=Math.max(max,k)
}
function wt(th,d){let[u,v]=gpow(d),n=BigInt(B)*u*100000000n,den=1000n*v;return Number((n+den-1n)/den)}
out.push([th,B,max].join(' '),[...rates].join(' '),Array.from({length:max+1},(_,d)=>wt(th,d)).join(' '));}
fs.writeFileSync('/tmp/r7_row10_connector_variance_rates.txt',bs.length+'\n'+out.join('\n')+'\n');
