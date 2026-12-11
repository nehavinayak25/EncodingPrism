import json,numpy as np,matplotlib
matplotlib.use('Agg');import matplotlib.pyplot as plt
from matplotlib.colors import LinearSegmentedColormap
F=json.load(open('figdata.json'))
B='#3a5ba0';M='#e0115f'
plt.rcParams.update({'font.size':8,'font.family':'serif','axes.titlesize':8.5})
def pts(ax,xy,y,s=14):
    xy=np.array(xy);y=np.array(y)
    ax.scatter(xy[y==0,0],xy[y==0,1],s=s,facecolors='none',edgecolors=B,linewidths=0.9,label='class 0')
    ax.scatter(xy[y==1,0],xy[y==1,1],s=s,marker='s',color=M,linewidths=0,label='class 1')
# Figure 2: kernel PCA maps
names={'basis':'Basis','amplitude':'Amplitude','angle':'Angle','time':'Time-evolution (t = 1)'}
fig,axs=plt.subplots(1,4,figsize=(6.8,1.95))
for ax,(e,v) in zip(axs,F['map']['enc'].items()):
    xy=np.array(v['xy']);r=np.abs(xy).max()*1.15 or 1
    pts(ax,xy,F['map']['y']);ax.set_xlim(-r,r);ax.set_ylim(-r,r);ax.set_aspect('equal');ax.set_xticks([]);ax.set_yticks([])
    ax.set_title(names[e]);ax.set_xlabel(f"axes {round(100*(v['ev'][0]+v['ev'][1]))}% of spread\naccuracy {round(100*v['acc'])}%",fontsize=7.5)
axs[0].scatter([],[],s=14,facecolors='none',edgecolors=B,label='small order');axs[0].scatter([],[],s=14,marker='s',color=M,label='bulk order')
h,l=axs[0].get_legend_handles_labels();fig.legend(h[2:],l[2:],loc='lower center',ncol=2,frameon=False,bbox_to_anchor=(0.5,-0.2))
plt.tight_layout();plt.savefig('paper/figs/fig2_order_map.pdf',bbox_inches='tight')
# Figure 3: metro
me=F['metro'];X=np.array(me['X']);y=np.array(me['y']);lo,hi=X.min(0),X.max(0)
cm=LinearSegmentedColormap.from_list('bm',[B,'#ffffff',M])
fig,axs=plt.subplots(2,3,figsize=(6.8,4.6),gridspec_kw={'height_ratios':[1.25,1]})
for k,c in enumerate(me['cases']):
    ax=axs[0,k];G=np.array(c['grid']);gx=np.linspace(lo[0],hi[0],G.shape[1]);gy=np.linspace(lo[1],hi[1],G.shape[0])
    ax.imshow(np.clip(G,-1,1),origin='lower',extent=[lo[0],hi[0],lo[1],hi[1]],aspect='auto',cmap=cm,vmin=-1.6,vmax=1.6,alpha=.55)
    ax.contour(gx,gy,G,levels=[0],colors='k',linewidths=0.9)
    pts(ax,X,y,12);w=c['wrong'];ax.scatter(X[w,0],X[w,1],s=70,facecolors='none',edgecolors='k',linewidths=0.7,linestyle=(0,(2,1.5)))
    ax.set_title(f"{c['lab']}\nall points {round(100*c['train'])}%, held out {round(100*c['loo'])}%",fontsize=8)
    ax.set_xlabel('hour of day');ax.set_ylabel('temperature (°C)' if k==0 else '');ax.set_xlim(lo[0],hi[0]);ax.set_ylim(lo[1],hi[1])
    ax=axs[1,k];R=np.array(me['ref']);pw=R[:,2]/R[:,2].max()
    for (a,b,p) in zip(R[:,0],R[:,1],pw):ax.add_patch(plt.Rectangle((a-.25,b-.25),.5,.5,color=B,alpha=float(p)*.8,lw=0))
    fr=np.array(c['fr']);mm=fr[:,2]/fr[:,2].max();ins=(np.abs(fr[:,0])<=3.25)&(fr[:,1]<=3.25)
    ax.scatter(fr[ins,0],fr[ins,1],s=6+80*mm[ins],color=M,zorder=3)
    ax.set_xlim(-3.25,3.25);ax.set_ylim(-.25,3.25);ax.set_xlabel('cycles across hour of day');ax.set_ylabel('cycles across temperature' if k==0 else '');ax.set_xticks(range(-3,4));ax.set_yticks(range(0,4))
plt.tight_layout();plt.savefig('paper/figs/fig3_metro.pdf',bbox_inches='tight')
print('done')
