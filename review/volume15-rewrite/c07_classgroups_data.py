import numpy as np, math, sys, pickle
X=int(sys.argv[1])
h=np.zeros(X+1,dtype=np.int32)
amax=int(math.isqrt(X//3))+1
for a in range(1,amax+1):
    for b in range(-a+1,a+1):
        # D=4ac-b^2, c>=a, D<=X
        if (4*a*a-b*b)>X: continue
        step=4*a
        # c=a case
        D0=4*a*a-b*b
        cmin=a
        if not(abs(b)==a or True): pass
        # count c=a only if b>=0
        if b>=0: h[D0]+=1
        # c>a: if |b|==a only b>=0 (b=a)
        if abs(b)==a and b<0: continue
        start=D0+step
        if start<=X: h[start:X+1:step]+=1
pickle.dump(h,open(f'/tmp/c07/h{X}.pkl','wb'))
