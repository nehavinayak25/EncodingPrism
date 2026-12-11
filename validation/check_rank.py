import json,numpy as np
D=json.load(open('data.json'));R=json.load(open('cq.json'))
def rank(v):
    o=np.argsort(v,kind='mergesort');r=np.empty(len(v));i=0
    while i<len(v):
        j=i
        while j+1<len(v) and v[o[j+1]]==v[o[i]]: j+=1
        r[o[i:j+1]]=(i+j)/2;i=j+1
    return r/(len(v)-1)
for n,d in [('orderA','order'),('orderG','order'),('chaiB','chai'),('chaiT4','chai')]:
    X=np.array(D[d]['X'],float);S=(X-X.min(0))/(X.max(0)-X.min(0));g=1/(S.shape[1]*S.var())
    Kc=np.exp(-g*((S[:,None]-S[None])**2).sum(-1));Kq=np.array(R[n]['Kq']);y=np.array(D[d]['y']);iu=np.triu_indices(len(y),1)
    rc,rq=rank(Kc[iu]),rank(Kq[iu]);same=y[iu[0]]==y[iu[1]];dd=rq-rc;rho=np.corrcoef(rc,rq)[0,1]
    print(n,round(rho,4),(same&(dd>.3)).sum(),(~same&(dd>.3)).sum(),(same&(dd<-.3)).sum(),(~same&(dd<-.3)).sum())
