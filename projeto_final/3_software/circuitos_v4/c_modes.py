import matplotlib; matplotlib.use('Agg')
import matplotlib.pyplot as plt, schemdraw
from c_console import half_bridge
import schemdraw.elements as elm
cols=['#E09F3E','#2E8B57','#B23A48']
titles=['(1) Magnetização: $S_1$ e $S_2$ ligados\n$v_{AB}=+V_{bus}$, $di/dt>0$',
        '(2) Roda livre: só $S_2$ ligado\n$v_{AB}\\approx0$, regula $i$ por histerese',
        '(3) Desmagnetização: ambos desligados\n$v_{AB}=-V_{bus}$, energia volta a $C_{bus}$']
paths=[[(0,8),(3,8),(3,5),(9,5),(9,0),(0,0)],
       [(3,0),(3,5),(9,5),(9,0),(3,0)],
       [(0,0),(3,0),(3,5),(9,5),(9,8),(0,8)]]
fig,axs=plt.subplots(1,3,figsize=(15,5.2))
for ax,c,t,p in zip(axs,cols,titles,paths):
    d=schemdraw.Drawing(show=False,canvas=ax); half_bridge(d); d.draw(show=False)
    xs,ys=zip(*p); ax.plot(xs,ys,color=c,lw=6,alpha=0.35,solid_capstyle='round',zorder=0)
    ax.set_title(t,fontsize=11); ax.axis('off'); ax.set_aspect('equal')
plt.tight_layout(); plt.savefig('fig/c02_modos.png',dpi=150,bbox_inches='tight')
print('ok')
