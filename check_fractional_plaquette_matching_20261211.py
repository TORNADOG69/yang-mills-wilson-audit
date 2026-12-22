"""Exact geometry and rational coefficients; no diagonalization or fitted slope."""
from fractions import Fraction
from itertools import combinations, product

def check(b):
    L = b + 4
    verts = list(product(range(L), repeat=3))
    def add(x, y):
        return tuple((a+c) % L for a,c in zip(x,y))
    unit = [tuple(int(j == i) for j in range(3)) for i in range(3)]
    def face(x, i, j):
        return ((x,i), (x,j), (add(x,unit[i]),j), (add(x,unit[j]),i))
    def weight(e, origin=(0,0,0)):
        return all((a-c)%L < b for a,c in zip(e[0],origin))
    W=3*b**3
    counts=[0]*5
    sharp_norm2=Fraction(0)
    for x in verts:
        for i,j in combinations(range(3),2):
            k=sum(weight(e) for e in face(x,i,j))
            counts[k]+=1
            sharp=Fraction(k,8*W)-Fraction(k==4,2*W)
            fractional=Fraction(k,8*W)-Fraction(k,4)/ (2*W)
            assert fractional == 0
            sharp_norm2 += sharp**2
    for x,z in product(range(b-1), range(b)):
        assert sum(weight(e) for e in face((x,b-1,z),0,1)) == 3
    assert sharp_norm2 >= Fraction(b*(b-1),64*b**6)
    assert counts[1:4] == [6*b*b, 3*b, 6*b*(b-1)]
    assert sharp_norm2 == Fraction(10*b-7,96*b**5)
    for i,j in combinations(range(3),2):
        p=face((L-1,0,0),i,j)  # crosses coordinate seam for (0,j)
        marked=[sum(weight(e,origin) for e in p) for origin in verts]
        assert sum(k==4 for k in marked)==b*(b-1)**2
        assert sum(Fraction(k,4) for k in marked)==b**3
    print(f'b={b:2d}: counts={counts}; exact sharp derivative norm²={sharp_norm2}')

if __name__=='__main__':
    for b in (2,3,4,6,8,16):
        check(b)
    print('PASS: sharp boundary witness and exact fractional translation sum')
