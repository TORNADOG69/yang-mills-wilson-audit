from fractions import Fraction as F
from scipy.special import iv
import numpy as np
W2=F(33509433600000000,2562890625); P=F(2568376107921309696,12775903461749293056)
JH=W2/2**24; print('J_H = W_H^2/2^24 =',float(JH),' (my ||T||^2 = 0.7793223272462256)')
lhs=F(127,500)**24*W2**2*F(110224,100000); rhs=F(1249,1250)**24
print('bracket =',float(lhs),' 0.9992^24 =',float(rhs),' holds:',lhs<rhs, ' per-face =',float(lhs)**(1/24))
print('P < 0.202:',P<F(202,1000))
for b in (1.0,1.12,2.3,2.5): print('beta',b,' r2=I2/I1=%.5f'%(iv(2,b)/iv(1,b)),' 2 r4/r2? r4/r2=%.5f r6/r2=%.6f'%(iv(4,b)/iv(2,b),iv(6,b)/iv(2,b)))
# per-face pieces at beta 2.5, fundamental only, fixed support
q=(F(127,500))*W2**F(1,12) if False else (127/500)*float(W2)**(1/12)
print('q_F (no purity) = %.5f ; with purity P^(1/24): %.5f'%(q, q*float(P)**(1/24)))
