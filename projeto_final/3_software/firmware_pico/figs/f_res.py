import json, numpy as np, matplotlib
matplotlib.use("Agg"); import matplotlib.pyplot as plt
INK="#16202B"; MUTED="#5B6672"; GRID="#E4E1DA"; B="#0A7BA8"; O="#C8680A"; P="#6A4C93"; G="#2E7D5B"; RED="#A8323E"
plt.rcParams.update({"font.family":"DejaVu Sans","font.size":12,"axes.edgecolor":MUTED,"axes.labelcolor":INK,"xtick.color":MUTED,"ytick.color":MUTED,
 "axes.spines.top":False,"axes.spines.right":False,"axes.grid":True,"grid.color":GRID,"axes.axisbelow":True,"savefig.dpi":200})
S='/home/claude/mcu/sim/'; F='/home/claude/mcu/figs/'
d=json.load(open(S+'abcd.json'))
# ---------------- A: um disparo
r=np.load(S+'A_rec.npy'); A=d['A']; t0,t1,tc,t2,t3,esc=A['ultimo']
t=(r[:,0]*1e6-t0)/1e3
m=(t>-0.5)&(t<24)
f,ax=plt.subplots(3,1,figsize=(13,8.2),sharex=True,gridspec_kw=dict(height_ratios=[1.25,1,1]))
a=ax[0]; a.grid(axis='y',visible=False)
sig=[('SD (GP2)',5,P),('LIN (GP3)',6,P),('HIN (LM311)',7,O),('S1 traseiro (GP10)',8,B),('S2 dianteiro (GP11)',9,B)]
for k,(lab,col,c) in enumerate(sig):
    y0=(len(sig)-1-k)*1.5
    a.step(t[m],r[m,col]*1.0+y0,where='post',color=c,lw=1.4)
    a.text(-0.6,y0+0.4,lab,ha='right',va='center',fontsize=10.5,color=c)
a.set_yticks([]); a.set_xlim(-0.5,24)
for x,l in ((0,'início'),((t1-t0)/1e3,'sai de S1'),((tc-t0)/1e3,'corte'),((t2-t0)/1e3,'S2'),((t3-t0)/1e3,'')):
    for aa in ax: aa.axvline(x,color=MUTED,ls=':',lw=1)
    if l: a.text(x,7.6,l,ha='center',fontsize=10,color=INK)
a.set_ylim(-0.4,8.2)
a=ax[1]; a.plot(t[m],r[m,1],color=B,lw=1.4,label='corrente na bobina'); a.plot(t[m],r[m,10],color=O,lw=1.4,ls='--',label='referência I_set (GP15 + RC)')
a.set_ylabel('A'); a.legend(frameon=False,loc='upper right',fontsize=10.5)
a=ax[2]; a.plot(t[m],r[m,2]*1e3,color=G,lw=1.6); a.axhspan(-15,15,color=GRID,alpha=0.6,lw=0); a.axhline(0,color=MUTED,lw=0.8)
a.text(23.5,-13,'bobina',ha='right',fontsize=10,color=MUTED); a.set_ylabel('posição (mm)'); a.set_xlabel('tempo desde o início do disparo (ms)')
xc=A['cortes'][0][1]*1e3; a.annotate(f'corte em {xc:.1f} mm'.replace('.',',').replace('-','−'),xy=((tc-t0)/1e3,xc),xytext=((tc-t0)/1e3-7,12),fontsize=10.5,arrowprops=dict(arrowstyle='-',color=MUTED))
ti,vi=A['impactos'][0]; a.annotate(f'impacto a {vi:.2f} m/s'.replace('.',','),xy=((ti*1e6-t0)/1e3,35),xytext=((ti*1e6-t0)/1e3-8,26),fontsize=10.5,arrowprops=dict(arrowstyle='-',color=MUTED))
f.tight_layout(); f.savefig(F+'resA.png',facecolor='white'); plt.close(f)

# ---------------- B: onde a corrente zera
f,a=plt.subplots(figsize=(11,5))
cases=[(0.0,3.0,'nominal',B),(0.05,3.0,'atrito 0,05 N',O),(0.09,3.0,'atrito 0,09 N',RED),(0.0,2.5,'carcaça ΔL/L₀ = 2,5',P)]
for fr,dl,lab,c in cases:
    for esc,ls,mk in ((False,'-','o'),(True,'--','s')):
        pts=[(b['I'],b['xzero']) for b in d['B'] if b['fr']==fr and b['dlr']==dl and b['esc']==esc and b['xzero'] is not None]
        a.plot([p[0] for p in pts],[p[1] for p in pts],ls=ls,marker=mk,ms=5,color=c,lw=1.8,label=f'{lab}'+(' (escala ligada)' if esc else ''))
a.axhline(0,color=INK,lw=1.2); a.text(20.3,0.15,'centro magnético: depois dele a força freia',ha='right',va='bottom',fontsize=10.5,color=INK)
a.set_xlabel('corrente de referência I_set (A)'); a.set_ylabel('posição em que a corrente zera (mm)')
a.legend(frameon=False,fontsize=9.5,ncol=2,loc='lower left')
a.set_ylim(-6,1.8)
f.tight_layout(); f.savefig(F+'resB.png',facecolor='white'); plt.close(f)

# ---------------- C: malha de dose
f,(a,b)=plt.subplots(1,2,figsize=(13,4.8))
for KI,c,lab in (('1.0',B,'com correção disparo a disparo'),('0.0',RED,'só tabela (sem correção)')):
    lg=d['C'][KI]['log']; n=[l[1] for l in lg]
    a.plot(n,[l[4] for l in lg],color=c,lw=1.8,marker='o',ms=3.5,label=lab)
    b.plot(n,[l[2] for l in lg],color=c,lw=1.8,marker='o',ms=3.5)
n_deg=[l[1] for l in d['C']['1.0']['log'] if l[0]/1e3>3.0][0]
for aa in (a,b): aa.axvline(n_deg-0.5,color=MUTED,ls=':',lw=1.2)
a.axhline(0.25,color=G,ls='--',lw=1.2); a.text(47,0.255,'alvo 0,25',ha='right',fontsize=10,color=G)
a.text(n_deg,0.215,'  atrito\n  +0,06 N',fontsize=10,color=MUTED)
a.set_title('(a) dose medida pelo firmware',loc='left',fontsize=12,color=INK); a.set_xlabel('disparo'); a.set_ylabel('EFD, Ø12 (mJ/mm²)'); a.legend(frameon=False,fontsize=10,loc='center right',bbox_to_anchor=(1,0.38))
b.set_title('(b) corrente de referência I_set',loc='left',fontsize=12,color=INK); b.set_xlabel('disparo'); b.set_ylabel('A')
f.tight_layout(w_pad=3); f.savefig(F+'resC.png',facecolor='white'); plt.close(f)

# ---------------- D: interlocks
D=d['D']; reg=D['reg']
f,a=plt.subplots(figsize=(13,4.6)); a.grid(False)
T=np.linspace(0,8.5,1701)
rows=[('pedal',lambda t:(0.5<t<5.5) or t>6.0,O),('contato na faixa',lambda t:not(2.5<t<3.2),G),('paciente liberado',lambda t:not(4.0<t<4.6),O),('emergência liberada',lambda t:not(7.0<t<7.6),RED)]
for k,(lab,fn,c) in enumerate(rows):
    y=5-k
    on=np.array([fn(x) for x in T])
    a.fill_between(T,y-0.3,y+0.3,where=on,color=c,alpha=0.85,step='mid',lw=0)
    a.fill_between(T,y-0.3,y+0.3,where=~on,color=GRID,step='mid',lw=0)
    a.text(-0.1,y,lab,ha='right',va='center',fontsize=11,color=INK)
imp=[t for t,v in D['imp']]
a.vlines(imp,0.7,1.3,color=B,lw=1.4); a.text(-0.1,1,'disparos',ha='right',va='center',fontsize=11,color=B)
mot=None
for t,est,mo,n in reg:
    if est=='PAUSA' and mo!=mot:
        a.text(t,0.25,mo,fontsize=9.5,color=RED,ha='left',va='center')
    mot=mo if est=='PAUSA' else None
a.set_xlim(0,8.5); a.set_ylim(0,5.6); a.set_yticks([]); a.set_xlabel('tempo (s)')
for s in ('left',): a.spines[s].set_visible(False)
f.tight_layout(); f.savefig(F+'resD.png',facecolor='white'); plt.close(f)
print('ok', n_deg)
