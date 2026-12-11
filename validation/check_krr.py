import json,numpy as np
D=json.load(open('data.json'))
def sc(fit):
    lo,hi=fit.min(0),fit.max(0);return lambda x:np.where(hi>lo,(x-lo)/np.where(hi>lo,hi-lo,1),.5)
def kfun(Xf,X,enc,c=np.pi,bits=2):
    f=sc(Xf)
    if enc=='rot':th=f(X)*c;return np.prod(np.cos((th[:,None]-th[None])/2)**2,axis=2)
    if enc=='basis':B=np.clip(np.floor(f(X)*2**bits),0,2**bits-1);return np.all(B[:,None]==B[None],axis=2).astype(float)
    A=X/np.linalg.norm(X,axis=1,keepdims=True);return (A@A.T)**2
def loo(d,enc,c=np.pi,bits=2,lam=.1):
    X=np.array(D[d]['X'],float);t=np.where(np.array(D[d]['y'])==1,1.,-1.);ok=0
    for i in range(len(X)):
        m=np.arange(len(X))!=i;K=kfun(X[m],X,enc,c,bits);a=np.linalg.solve(K[np.ix_(m,m)]+lam*np.eye(m.sum()),t[m]);f=K[i,m]@a;ok+=abs(f)>1e-9 and np.sign(f)==t[i]
    return round(100*ok/len(X),1)
print('chai angle',loo('chai','rot'),'chai t4',loo('chai','rot',4*np.pi),'chai b1',loo('chai','basis',bits=1),'order amp',loo('order','amp'),'metro t4',loo('metro','rot',4*np.pi),'fault angle',loo('fault','rot'))
print('paper numbers (kernel ridge):')
print(' scaled copies amp/angle', loo('order','amp'), loo('order','rot'))
print(' box-in-ring bits 1/2/3', [loo('chai','basis',bits=b) for b in (1,2,3)])
print(' box-in-ring t', {t:loo('chai','rot',t*np.pi) for t in (0.2,0.3,0.5,1,1.5,2,2.5,3,4,6)})
X=np.array(D['order']['X'],float);Z=(X-X.mean(0))/X.std(0)
