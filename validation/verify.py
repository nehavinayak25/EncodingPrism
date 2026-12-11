import json,numpy as np
d=json.load(open('k.json'));X=np.array(d['X'],float);n=X.shape[1]
S=(X-X.min(0))/(X.max(0)-X.min(0))
I=np.eye(2);Z=np.diag([1,-1]);H=np.array([[1,1],[1,-1]])/np.sqrt(2)
def kron(*a):
    r=np.array([[1.]])
    for x in a:r=np.kron(r,x)
    return r
ry=lambda t:np.array([[np.cos(t/2),-np.sin(t/2)],[np.sin(t/2),np.cos(t/2)]])
rz=lambda t:np.diag([np.exp(-1j*t/2),np.exp(1j*t/2)])
z0=np.zeros(2**n);z0[0]=1
def K(states):A=np.array(states);return np.abs(A.conj()@A.T)**2
def zop(i):return kron(*[Z if k==i else I for k in range(n)])
Hn=kron(*[H]*n)
res={}
res['angle']=K([kron(*[ry(np.pi*s) for s in r])@z0 for r in S])
res['angle2']=K([kron(*[ry(2*np.pi*s) for s in r])@z0 for r in S])
res['time']=K([kron(*[rz(2.3*np.pi*s) for s in r])@Hn@z0 for r in S])
def zz(r):
    th=1.7*np.pi*r;G=sum(th[i]*zop(i) for i in range(n))+sum(th[i]*th[j]/np.pi*zop(i)@zop(j) for i in range(n) for j in range(i+1,n))
    return np.diag(np.exp(-1j*np.diag(G)/2))@Hn@z0
res['zz']=K([zz(r) for r in S])
def amp(R):
    A=np.zeros((len(R),4));A[:,:R.shape[1]]=R;return K(list(A/np.linalg.norm(A,axis=1,keepdims=True)))
res['amp']=amp(X);res['ampstd']=amp((X-X.mean(0))/X.std(0))
B=np.minimum(np.floor(S*4),3).astype(int)
def bstate(b):v=np.zeros(4**n);v[int(''.join(f'{x:02b}' for x in b),2)]=1;return v
res['basis']=K([bstate(b) for b in B])
for k,v in res.items():print(f'{k:7s} max |JS - numpy| = {np.abs(np.array(d[k])-v).max():.2e}')
# Fourier spectrum check: 2 qubits, feature s1 on q0, s2 on q1, L uploads with random 2-qubit unitaries between
rng=np.random.default_rng(1)
def randU():q,_=np.linalg.qr(rng.normal(size=(4,4))+1j*rng.normal(size=(4,4)));return q
for c,L in [(np.pi,1),(2*np.pi,2),(4*np.pi,1)]:
    Us=[randU() for _ in range(L+1)];N=64
    def f(s1,s2):
        psi=np.zeros(4,complex);psi[0]=1;psi=Us[0]@psi
        for l in range(L):psi=Us[l+1]@(np.kron(ry(c*s1),ry(c*s2))@psi)
        return np.real(psi.conj()@np.kron(Z,I)@psi)
    # sample over a full period of the base frequency c: s in [0, 2pi/c)
    g=np.array([[f(a*2*np.pi/c/N,b*2*np.pi/c/N) for b in range(N)] for a in range(N)])
    F=np.abs(np.fft.fft2(g))/N**2;kk=[(i if i<N/2 else i-N,j if j<N/2 else j-N) for i in range(N) for j in range(N) if F[i,j]>1e-9]
    print(f'c={c/np.pi:.0f}pi L={L}: max |k| in Fourier transform = {max(max(abs(a),abs(b)) for a,b in kk)} (predicted {L}), terms found {len(kk)} of at most {(2*L+1)**2}')
