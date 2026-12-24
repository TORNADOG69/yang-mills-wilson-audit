# brute check that some 4-colouring of links of the 4^3 torus puts 4 distinct colours on every plaquette, and test Dot's formula
import itertools
n=4
def nbr(x,a,s=1): y=list(x); y[a]=(y[a]+s)%n; return tuple(y)
beta={(0,1):(1,0),(0,2):(0,1),(1,2):(1,1)}; alpha={0:(0,0),1:(0,1),2:(1,1)}
def col(x,i):
    c=list(alpha[i])
    for j in range(3):
        if j==i: continue
        b=beta[tuple(sorted((i,j)))]
        if x[j]%2: c=[(c[0]+b[0])%2,(c[1]+b[1])%2]
    return tuple(c)
bad=0
for x in itertools.product(range(n),repeat=3):
    for a in range(3):
        for b in range(a+1,3):
            cs={col(x,a),col(nbr(x,b),a),col(x,b),col(nbr(x,a),b)}
            if len(cs)!=4: bad+=1
print("plaquettes failing:",bad,"of",64*3)
