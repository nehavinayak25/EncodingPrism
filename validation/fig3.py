import json,matplotlib
matplotlib.use('Agg');import matplotlib.pyplot as plt
import sys;sys.path.insert(0,'.')
r=json.load(open('results.json'))['noise'];ks=sorted(r,key=int);q=[r[k]['q'] for k in ks]
plt.rcParams.update({'font.size':9,'font.family':'serif'})
fig,ax=plt.subplots(1,2,figsize=(6.6,2.4))
ax[0].plot(q,[r[k]['sd'] for k in ks],'o-',color='k',label='spread (s.d.)');ax[0].plot(q,[r[k]['mean'] for k in ks],'s--',color='0.5',label='mean')
ax[0].set_xlabel('qubits (2 features + noise features)');ax[0].set_ylabel('off-diagonal kernel value');ax[0].legend(frameon=False);ax[0].set_title('(a) Exact kernel values',fontsize=9)
for S,m,c in [(100,'o-','k'),(1000,'s--','0.35'),(10000,'^:','0.6')]:ax[1].plot(q,[r[k][f'zero{S}'] for k in ks],m,color=c,label=f'{S:,} shots')
ax[1].set_xlabel('qubits');ax[1].set_ylabel('pairs estimated as exactly 0 (%)');ax[1].legend(frameon=False);ax[1].set_title('(b) Finite-shot estimates',fontsize=9)
for a in ax:a.spines[['top','right']].set_visible(False)
plt.tight_layout();plt.savefig('paper/figs/fig3_concentration.pdf');plt.savefig('paper/figs/fig3_concentration.png',dpi=200)
