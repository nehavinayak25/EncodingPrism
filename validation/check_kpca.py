import json,numpy as np
D=json.load(open('data.json'));R=json.load(open('kp.json'))
I=np.eye(2);Z=np.diag([1,-1]);H=np.array([[1,1],[1,-1]])/np.sqrt(2)
def kron(*a):
    r=np.array([[1.]])
    for x in a:r=np.kron(r,x)
    return r
ry=lambda t:np.array([[np.cos(t/2),-np.sin(t/2)],[np.sin(t/2),np.cos(t/2)]])
rz=lambda t:np.diag([np.exp(-1j*t/2),np.exp(1j*t/2)])
def S(X):X=np.array(X,float);return (X-X.min(0))/(X.max(0)-X.min(0))
def states(key):
    if key=='order_amplitude':X=np.array(D['order']['X'],float);return X/np.linalg.norm(X,axis=1,keepdims=True)
    if key=='order_angle':return np.array([kron(*[ry(np.pi*s) for s in r])@np.eye(4)[0] for r in S(D['order']['X'])])
    if key=='order_basis':
        B=np.minimum(np.floor(S(D['order']['X'])*4),3).astype(int);return np.array([np.eye(16)[b[0]*4+b[1]] for b in B])
    if key=='chai_time':return np.array([kron(*[rz(2*np.pi*s) for s in r])@kron(H,H)@np.eye(4)[0] for r in S(D['chai']['X'])])
    X=np.array(D['fault']['X'],float)[:20,:3];n=3;Sx=S(X)
    zop=lambda i:kron(*[Z if k==i else I for k in range(n)])
    out=[]
    for r in Sx:
        th=np.pi*r;G=sum(th[i]*zop(i) for i in range(n))+sum(th[i]*th[j]/np.pi*zop(i)@zop(j) for i in range(n) for j in range(i+1,n))
        out.append(np.diag(np.exp(-1j*np.diag(G)/2))@kron(H,H,H)@np.eye(8)[0])
    return np.array(out)
for key,v in R.items():
    psi=states(key);rho=np.einsum('ni,nj->nij',psi,psi.conj()).reshape(len(psi),-1);F=np.concatenate([rho.real,rho.imag],1);F=F-F.mean(0)
    U,s,Vt=np.linalg.svd(F,full_matrices=False);coords=U[:,:2]*s[:2];ev=s[:2]**2/np.sum(s**2)
    js=np.array(v['xy']);err=max(min(np.abs(js[:,c]-coords[:,c]).max(),np.abs(js[:,c]+coords[:,c]).max()) for c in range(2))
    print(f'{key:16s} coord diff {err:.1e}  var share js {np.round(v["ev"],4)} numpy {np.round(ev,4)}  eig gap {s[1]**2-s[2]**2 if len(s)>2 else 0:.3g}')
