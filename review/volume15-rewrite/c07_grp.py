import numpy as np, math, pickle, sys
from collections import Counter
X=int(sys.argv[1])
h=pickle.load(open(f'/tmp/c07/h{X}.pkl','rb'))
def sqfree_sieve(N):
    s=np.ones(N+1,bool); s[0]=False
    for p in range(2,int(N**0.5)+1):
        s[p*p::p*p]=False
    return s
sf=sqfree_sieve(X)
def fundamental(D):
    if D%4==3: return sf[D]
    if D%4==0:
        m=D//4
        return m%4 in (1,2) and sf[m]
    return False
def reduce(f):
    a,b,c=f
    while True:
        if c<a: a,b,c=c,-b,a
        if b>a or b<=-a:
            # normalize b into (-a,a]
            k=(a-b)//(2*a)
            c=a*k*k+b*k+c; b=b+2*a*k
            continue
        if c<a: continue
        if c==a and b<0: b=-b
        return (a,b,c)
def egcd(a,b):
    if b==0: return (a,1,0)
    g,x,y=egcd(b,a%b); return (g,y,x-(a//b)*y)
def compose(f1,f2):
    a1,b1,c1=f1;a2,b2,c2=f2
    if a1>a2: a1,b1,c1,a2,b2,c2=a2,b2,c2,a1,b1,c1
    s=(b1+b2)//2; n=b2-s
    if a2%a1==0: y1=0; d=a1
    else:
        d,u,v=egcd(a2,a1); y1=u
    if s%d==0:
        y2=-1;x2=0;d1=d
    else:
        d1,x2,y2=egcd(s,d); y2=-y2
    v1=a1//d1; v2=a2//d1
    r=(y1*y2*n-x2*c2)%v1
    b3=b2+2*v2*r; a3=v1*v2
    c3=(c2*d1+r*(b2+v2*r))//v1
    return reduce((a3,b3,c3))
def power(f,k,D):
    res=None; base=f
    while k:
        if k&1: res=base if res is None else compose(res,base)
        base=compose(base,base); k>>=1
    return res
def forms(D):
    out=[]
    a=1
    while 3*a*a<=D:
        for b in range(-a+1,a+1):
            if (b*b+D)%(4*a): continue
            c=(b*b+D)//(4*a)
            if c<a: continue
            if (c==a or abs(b)==a) and b<0: continue
            out.append((a,b,c))
        a+=1
    return out
def threepart(D):
    H=int(h[D]); v=0; t=H
    while t%3==0: t//=3; v+=1
    if v==0: return ()
    if v==1: return (1,)
    fs=forms(D); assert len(fs)==H
    # compute orders of 3-parts: map f -> f^(H/3^v), collect distinct elements of 3-part; then count 3^k torsion
    m=H//3**v
    S=set(power(f,m,D) for f in fs)
    assert len(S)==3**v
    ident=reduce((1,D%2,(D%2+D)//4))
    # r_k = log3 (#G[3^k]/#G[3^{k-1}])
    cnt=[]
    for k in range(1,v+1):
        cnt.append(sum(1 for g in S if power(g,3**k,D)==ident) if True else 0)
    sizes=[1]+cnt
    r=[round(math.log(sizes[k]/sizes[k-1],3)) for k in range(1,v+1)]
    # conjugate type r -> partition
    parts=[]
    for i in range(r[0]):
        parts.append(sum(1 for x in r if x>i))
    return tuple(sorted(parts,reverse=True))
res={}
for D in range(3,X+1):
    if fundamental(D):
        res[D]=threepart(D)
pickle.dump(res,open(f'/tmp/c07/t{X}.pkl','wb'))
c=Counter(res.values()); N=len(res)
print(N)
for k,v in sorted(c.items(),key=lambda x:-x[1])[:12]: print(k,v,v/N)
