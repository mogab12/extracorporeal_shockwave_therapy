import matplotlib; matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch, FancyArrowPatch
NAVY='#0B2545'; TEAL='#1C7293'; AMBER='#E09F3E'; RED='#B23A48'; GREEN='#2E8B57'; GRAY='#6B7A89'; LIGHT='#E8F1F5'
def box(ax,x,y,w,h,t,fc,tc='white',fs=9):
    ax.add_patch(FancyBboxPatch((x,y),w,h,boxstyle='round,pad=0.02,rounding_size=0.08',fc=fc,ec='none'))
    ax.text(x+w/2,y+h/2,t,ha='center',va='center',color=tc,fontsize=fs)
def arr(ax,p,q,c='k',t=None,off=(0,0.12),fs=8,ls='-',rad=0):
    ax.add_patch(FancyArrowPatch(p,q,arrowstyle='-|>',mutation_scale=12,color=c,lw=1.3,linestyle=ls,connectionstyle=f'arc3,rad={rad}'))
    if t: ax.text((p[0]+q[0])/2+off[0],(p[1]+q[1])/2+off[1],t,ha='center',va='bottom',fontsize=fs,color=c)

# ===== diagrama multidomínio =====
fig,ax=plt.subplots(figsize=(14,5.4)); ax.set_xlim(0,14); ax.set_ylim(0,5.4); ax.axis('off')
doms=[(0.1,'ELÉTRICO\n(console)',AMBER),(3.0,'MAGNÉTICO',TEAL),(5.9,'MECÂNICO\n(projétil)',NAVY),(8.8,'MECÂNICO-ONDA\n(transmissor)','#4a5a6a'),(11.7,'ACÚSTICO\n(tecido)',GREEN)]
for x,t,c in doms:
    ax.add_patch(FancyBboxPatch((x,0.9),2.2,3.7,boxstyle='round,pad=0.02,rounding_size=0.1',fc=c,alpha=0.12,ec=c))
    ax.text(x+1.1,4.35,t,ha='center',va='center',fontsize=9.5,fontweight='bold',color=c)
box(ax,0.3,2.6,1.8,1.0,'$C_{bus}$ + meia-ponte\n(Fig. C1, C2)',AMBER)
box(ax,0.3,1.15,1.8,1.0,'$R_{bob}$, $L_\\sigma$, $R_{Fe}$\n(Fig. C4)',AMBER)
box(ax,3.2,1.9,1.8,1.3,'$\\mathcal{R}_{eq}(x,\\phi)$\n(Fig. C3)',TEAL)
box(ax,6.1,1.9,1.8,1.3,'massa $m$\n(Fig. C5a, C5d)',NAVY)
box(ax,9.0,1.9,1.8,1.3,'linha $\\mathcal{Z}_t$, $L_t/c$\n+ fixação (C5b)','#4a5a6a')
box(ax,11.9,1.9,1.8,1.3,'$Z_2A$ ou $Z_{rad}$\n+ difração (§5.4 v3)',GREEN)
arr(ax,(1.2,2.6),(1.2,2.15),AMBER); ax.text(1.35,2.35,'$v_{AB}$, $i$',fontsize=8)
arr(ax,(2.1,1.65),(3.2,2.4),'k','girador $N$:\n$\\mathcal{F}=Ni$, $v=N\\dot\\phi$',off=(-0.05,-0.05))
arr(ax,(5.0,2.55),(6.1,2.55),'k','$F=-\\frac{1}{2}\\phi^2\\frac{d\\mathcal{R}}{dx}$',off=(0,0.1))
arr(ax,(7.9,2.55),(9.0,2.55),'k','contato\nunilateral\n$(F_c,u)$',off=(0,0.1))
arr(ax,(10.8,2.55),(11.9,2.55),'k','$T_p$, $T_I$\n$(p,\\dot w)$',off=(0,0.1))
# realimentações
arr(ax,(7.0,1.9),(4.1,1.9),RED,None,ls='--',rad=-0.35)
ax.text(5.55,1.05,'posição $x$ modula $\\mathcal{R}(x)$ e $L(x)$;  $\\dot x$ gera $e_{mov}$',ha='center',fontsize=8,color=RED)
arr(ax,(9.9,3.2),(7.0,3.2),RED,None,ls='--',rad=0.35)
ax.text(8.45,3.95,'repique: $v_p\'$ (Eq. 20)',ha='center',fontsize=8,color=RED)
# térmico
ax.add_patch(FancyBboxPatch((1.0,0.05),6.0,0.55,boxstyle='round,pad=0.02,rounding_size=0.08',fc=GRAY,alpha=0.2,ec=GRAY))
ax.text(4.0,0.32,'TÉRMICO (Fig. C6): perdas $i^2R$, Foucault, carregador → $T_{bob}$, $T_{carc}$',ha='center',fontsize=8.5,color='#333')
for x in (1.2,4.1): arr(ax,(x,1.15 if x<2 else 1.9),(x,0.62),GRAY,ls=':')
ax.text(7,5.2,'Cadeia de conversão multidomínio: variáveis conjugadas (esforço, fluxo) em cada porta',ha='center',fontsize=11,fontweight='bold',color=NAVY)
plt.savefig('fig/b01_multidominio.png',dpi=150,bbox_inches='tight'); plt.close()

# ===== diagrama de controle =====
fig,ax=plt.subplots(figsize=(14,5.8)); ax.set_xlim(0,14); ax.set_ylim(0,5.8); ax.axis('off')
box(ax,0.1,3.6,1.9,1.2,'Protocolo\n(EFD alvo, $f$, $N$,\nponteira)',NAVY)
box(ax,2.5,3.6,2.1,1.2,'Tabela de calibração\nEFD → $I_{set}$\n(por ponteira)',TEAL)
box(ax,5.1,3.3,2.5,1.8,'Sequenciador de disparo\npermite se: $V_{bus}\\geq V_{min}$,\n$T_{bob}<T_{max}$, $F_{contato}$ ok,\nprojétil em repouso',TEAL,fs=8.5)
box(ax,8.1,3.6,2.1,1.2,'Controle de corrente\npor histerese\n$i_{ref}=I_{set}$',TEAL)
box(ax,10.7,3.6,1.5,1.2,'Meia-ponte\n$S_1$, $S_2$',AMBER)
box(ax,12.5,3.6,1.4,1.2,'Bobina +\nprojétil',NAVY)
arr(ax,(2.0,4.2),(2.5,4.2)); arr(ax,(4.6,4.2),(5.1,4.2)); arr(ax,(7.6,4.2),(8.1,4.2),t='disparo'); arr(ax,(10.2,4.2),(10.7,4.2),t='gates'); arr(ax,(12.2,4.2),(12.5,4.2))
# sensores
box(ax,8.1,1.6,5.8,1.2,'Sensores: $i$ ($R_{sh}$), $v_{bus}$ (divisor), $T_{bob}$ (NTC),\n$F_{contato}$ (célula de carga), posição do projétil\n(óptico/Hall no tubo, ou estimativa por $e_{mov}$) → define $s_{cut}$',GRAY,fs=8.3)
arr(ax,(13.2,3.6),(13.2,2.8),GRAY)
arr(ax,(9.1,2.8),(9.1,3.6),GRAY,t='$i$',off=(0.15,-0.1))
arr(ax,(8.1,2.6),(7.2,3.3),GRAY); ax.text(7.95,3.05,'$v_{bus}$, $T$, $F$, $x$',fontsize=8,color=GRAY,ha='left')
# retorno e carregador
box(ax,5.1,1.6,2.5,1.2,'Atuador de retorno\n(após impacto)',NAVY)
arr(ax,(6.35,3.3),(6.35,2.8),TEAL,t='')
box(ax,2.5,1.6,2.1,1.2,'Carregador\n(enable, $I_{carga}$)',AMBER)
arr(ax,(5.1,3.8),(3.55,2.8),TEAL,rad=0.2)
# interlock hardware
ax.add_patch(FancyBboxPatch((0.1,0.1),13.8,1.0,boxstyle='round,pad=0.02,rounding_size=0.08',fc=RED,alpha=0.15,ec=RED))
ax.text(7.0,0.6,'INTERLOCK DE HARDWARE (independente do MCU): botão de emergência NF → corta a alimentação dos gate drivers,\ndesabilita o carregador e fecha K1 (descarga de $C_{bus}$ por $R_{desc}$)',ha='center',va='center',fontsize=9,color=RED)
ax.text(7,5.5,'Arquitetura de controle: dose por corrente de referência, disparo condicionado por estado',ha='center',fontsize=11,fontweight='bold',color=NAVY)
plt.savefig('fig/b02_controle.png',dpi=150,bbox_inches='tight'); plt.close()
print('ok')
