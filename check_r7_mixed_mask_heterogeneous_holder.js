// Exact mixed-exponent generalized Hölder lookup for actual normalized Wilson masks.
// Only verified actual marginal norms (SO3 neighbor dual §8–11, independent replay)
// and deterministic field4/pair upper norms. Returns numerator, denominator for E product X_i².
const PP=[1,2,3,4,5,6,7,8,9,10,11,12,13,16,24,32,0]; // 0=infinity
const DEN=1000000n, T={
f:[539000,539000,545000,550000,555000,560000,564000,567000,571000,574000,575500,577000,580000,586000,597000,605000,658048],
a:[216000,228000,239000,246000,252000,257000,262000,266000,269000,272000,274000,275000,277000,284000,296000,306000,341953],
p:[482000,483000,484000,485000,486000,487000,488000,488000,489000,490000,490000,520000,520000,520000,520000,520000,520000],
};
const gcd=(a,b)=>b?gcd(b,a%b):a,lc=PP.filter(Boolean).reduce((a,b)=>a/gcd(a,b)*b,1);
function minMixed(counts){let states=new Map([[0,1n]]),n=0;
 for(let [typ,c] of Object.entries(counts)){if(!(typ in T)||!Number.isInteger(c)||c<0)throw Error("invalid count");for(let j=0;j<c;j++){n++;let next=new Map();
 for(let [k,v]of states)for(let i=0;i<PP.length;i++){let cost=k+(PP[i]?lc/PP[i]:0);if(cost>lc)continue;let w=v*BigInt(T[typ][i])**2n,old=next.get(cost);if(old===undefined||w<old)next.set(cost,w)}
 // Among equal factor counts, greater Hölder budget with no smaller numerator is dominated.
 let best=null;states=new Map;for(let [k,v]of [...next].sort((a,b)=>a[0]-b[0]))if(best===null||v<best){best=v;states.set(k,v)}
 }}
 let best=null;for(let v of states.values())if(best===null||v<best)best=v;return{num:best,den:DEN**BigInt(2*n),frontier:states.size}
}
function minMixedVar(counts){ // E product X_i (not squared), use L^{2p}, budget 2
 let states=new Map([[0,1n]]),n=0;
 for(let [typ,c]of Object.entries(counts)){if(!(typ in T)||!Number.isInteger(c)||c<0)throw Error("count");for(let j=0;j<c;j++){n++;let next=new Map;
 for(let[k,v]of states)for(let i=0;i<PP.length;i++){let cost=k+(PP[i]?lc/PP[i]:0);if(cost>2*lc)continue;let w=v*BigInt(T[typ][i]),old=next.get(cost);if(old===undefined||w<old)next.set(cost,w)}
 let best=null;states=new Map;for(let[k,v]of [...next].sort((a,b)=>a[0]-b[0]))if(best===null||v<best){best=v;states.set(k,v)}
 }}let best=null;for(let v of states.values())if(best===null||v<best)best=v;return{num:best,den:DEN**BigInt(n),frontier:states.size}
}
// Example: minMixed({f:6,a:2,p:0}) gives exact rational upper; independent of exterior correlations.
