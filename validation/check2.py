import json,numpy as np
D=json.load(open('data.json'))
def sc(fit):
    lo,hi=fit.min(0),fit.max(0);return lambda x:np.where(hi>lo,(x-lo)/np.where(hi>lo,hi-lo,1),.5)
def loo_kernel(X,y,enc,c=np.pi,bits=2):
    X=np.array(X,float);y=np.array(y);ok=0
    for i in range(len(X)):
        m=np.arange(len(X))!=i;f=sc(X[m])
        if enc=='rot':
            th=f(X)*c;k=np.prod(np.cos((th[i]-th)/2)**2,axis=1)
        elif enc=='basis':
            B=np.clip(np.floor(f(X)*2**bits),0,2**bits-1);k=np.all(B==B[i],axis=1).astype(float)
        elif enc=='amp':
            A=X/np.linalg.norm(X,axis=1,keepdims=True);k=(A@A[i])**2
        s=[k[m&(y==c_)].mean() for c_ in (0,1)]
        if abs(s[0]-s[1])>1e-12 and int(s[1]>s[0])==y[i]: ok+=1
    return round(100*ok/len(X),1)
def feats(S,c,L):
    cols=[]
    for k2 in range(L+1):
        for k1 in range(-L,L+1):
            if k2==0 and k1<0: continue
            w=c*(k1*S[:,0]+k2*S[:,1])
            cols+= [np.ones(len(S))] if (k1==0 and k2==0) else [np.cos(w),np.sin(w)]
    return np.stack(cols,1)
def fit(X,y,c,L,lam=.3):
    X=np.array(X,float);t=np.where(np.array(y)==1,1.,-1.)
    P=feats(sc(X)(X),c,L);w=np.linalg.solve(P.T@P+lam*np.eye(P.shape[1]),P.T@t);tr=np.mean(np.sign(P@w)==t)
    ok=0
    for i in range(len(X)):
        m=np.arange(len(X))!=i;f=sc(X[m]);Pm=feats(f(X[m]),c,L);w=np.linalg.solve(Pm.T@Pm+lam*np.eye(Pm.shape[1]),Pm.T@t[m]);ok+=np.sign(feats(f(X[i:i+1]),c,L)@w)[0]==t[i]
    return round(100*tr,1),round(100*ok/len(X),1)
P=np.pi
print('chai t=1,2,4',[loo_kernel(D['chai']['X'],D['chai']['y'],'rot',t*P) for t in (1,2,4)])
print('chai bits',[loo_kernel(D['chai']['X'],D['chai']['y'],'basis',bits=b) for b in (1,2,3)])
print('order amp/angle',loo_kernel(D['order']['X'],D['order']['y'],'amp'),loo_kernel(D['order']['X'],D['order']['y'],'rot'))
for c,L in [(P,1),(2*P,1),(4*P,1),(2*P,2),(P,4),(6*P,1)]:print('metro',c/P,L,fit(D['metro']['X'],D['metro']['y'],c,L))
# weight shares used in the paper text
def weights(X,y,c,L,lam=.3):
    X=np.array(X,float);t=np.where(np.array(y)==1,1.,-1.);P=feats(sc(X)(X),c,L);return np.linalg.solve(P.T@P+lam*np.eye(P.shape[1]),P.T@t)
def freqs(L):return [(k1,k2) for k2 in range(L+1) for k1 in range(-L,L+1) if not(k2==0 and k1<0)]
for c,L,lab in [(2*np.pi,2,'2pi L2'),(4*np.pi,1,'t=4')]:
    w=weights(D['metro']['X'],D['metro']['y'],c,L);F=freqs(L)[1:];m2=np.array([w[1+2*i]**2+w[2+2*i]**2 for i in range(len(F))])
    print(lab,'share on k2=0:',round(100*m2[[f[1]==0 for f in F]].sum()/m2.sum(),1),'share on (1,0):',round(100*m2[F.index((1,0))]/m2.sum(),1))
