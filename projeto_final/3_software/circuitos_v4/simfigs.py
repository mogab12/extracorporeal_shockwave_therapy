import numpy as np, json, matplotlib
matplotlib.use('Agg'); import matplotlib.pyplot as plt
from emsim2 import coil, sim, size_I
from scipy.optimize import brentq
NAVY='#0B2545'; TEAL='#1C7293'; AMBER='#E09F3E'; RED='#B23A48'; GREEN='#2E8B57'; GRAY='#6B7A89'
plt.rcParams.update({'font.size':10,'axes.spines.top':False,'axes.spines.right':False})
c=coil(dL_ratio=1.0); I=size_I(c); r=sim(c,I_set=I,record=True,tmax=0.02); R=r['rec']
Cd=1e-3; Vd=brentq(lambda V: sim(c,mode='capacitor',C=Cd,V0=V,tmax=0.03)['vf']-6.95,5,500,xtol=0.5)
rd=sim(c,mode='capacitor',C=Cd,V0=Vd,record=True,tmax=0.02); Rd=rd['rec']
print('I',I,'eta',r['eta'],'Vd',Vd,'eta_d',rd['eta'])
fig,ax=plt.subplots(1,3,figsize=(13,3.6))
ax[0].plot(R[:,0]*1e3,R[:,1],color=TEAL,lw=1.3,label=f'corrente controlada, $I_{{set}}$={I:.0f} A')
ax[0].plot(Rd[:,0]*1e3,Rd[:,1],color=AMBER,lw=1.3,label=f'despejo de C={Cd*1e3:.0f} mF a {Vd:.0f} V')
ax[0].set_xlabel('t (ms)'); ax[0].set_ylabel('i (A)'); ax[0].set_title('(a) Corrente na bobina'); ax[0].legend(frameon=False,fontsize=8)
ax[1].plot(R[:,0]*1e3,R[:,3]*1e3,color=TEAL,lw=1.5); ax[1].plot(Rd[:,0]*1e3,Rd[:,3]*1e3,color=AMBER,lw=1.5)
ax[1].axhline(-3,ls='--',color=RED,lw=1); ax[1].text(11,-8,'$s_{cut}$ (corte, Eq. 11)',color=RED,fontsize=8)
ax[1].axhline(0,ls=':',color=GRAY,lw=1); ax[1].text(11,2.0,'centro da bobina $x_c$',color=GRAY,fontsize=8); ax[1].set_ylim(-28,25)
ax[1].set_xlabel('t (ms)'); ax[1].set_ylabel('s = x - x_c (mm)'); ax[1].set_title('(b) Posição do projétil')
ax[2].plot(R[:,0]*1e3,R[:,4],color=TEAL,lw=1.5); ax[2].plot(Rd[:,0]*1e3,Rd[:,4],color=AMBER,lw=1.5)
ax[2].axhline(6.95,ls='--',color=GRAY,lw=1); ax[2].annotate('frenagem residual\n(suck-back)',xy=(6.5,7.0),xytext=(10,5.2),fontsize=8,arrowprops=dict(arrowstyle='->',color=AMBER),color=AMBER); ax[2].set_xlabel('t (ms)'); ax[2].set_ylabel('v (m/s)'); ax[2].set_title('(c) Velocidade (alvo 6,95 m/s)')
plt.tight_layout(); plt.savefig('fig/s01_formas_onda_acoplado.png',dpi=150,bbox_inches='tight'); plt.close()

# eficiência vs dL/L0 e OD
drs=np.array([0.3,0.5,1,1.5,2,3,4]); eta=[];etaf=[];Ein=[]
for dr in drs:
    cc=coil(dL_ratio=dr); Ii=size_I(cc); rr=sim(cc,I_set=Ii,record=False)
    eta.append(rr['eta']); Ein.append(rr['Ein'])
    dLeff=cc['dL']*(np.exp(-(3e-3)**2/(2*cc['w']**2))-np.exp(-(25e-3)**2/(2*cc['w']**2)))
    ton=rr['t_end']; Lam=dLeff/(2*(cc['R']+0.05)*ton); etaf.append(Lam/(1+Lam))
ods=np.array([25,30,35,45,55])*1e-3; eta2=[]
for od in ods:
    cc=coil(od=od,dL_ratio=1); Ii=size_I(cc); eta2.append(sim(cc,I_set=Ii)['eta'])
json.dump(dict(drs=drs.tolist(),eta=eta,etaf=etaf,Ein=Ein,ods=ods.tolist(),eta2=eta2),open('sweep.json','w'))
fig,ax=plt.subplots(1,2,figsize=(11,3.8))
ax[0].plot(drs,eta,'o-',color=TEAL,lw=2,label='simulação acoplada (Eqs. 7–10)')
ax[0].plot(drs,etaf,'--',color=RED,lw=1.5,label='fórmula $\\Lambda/(1+\\Lambda)$, Eq. (C9)')
ax[0].axhline(0.20,ls=':',color=GRAY); ax[0].text(0.35,0.205,'$\\eta_{em}$=0,20 assumido na v3',color=GRAY,fontsize=8)
ax[0].set_xlabel('$\\Delta L/L_0$ (fechamento do circuito magnético)'); ax[0].set_ylabel('$\\eta_{em}$'); ax[0].set_title('(a) Eficiência vs. variação de indutância'); ax[0].legend(frameon=False,fontsize=8,loc='center right')
a2=ax[0].twinx(); a2.plot(drs,Ein,'s:',color=AMBER,ms=4); a2.set_ylabel('energia por disparo (J)',color=AMBER); a2.spines['right'].set_visible(True)
ax[1].plot(ods*1e3,eta2,'o-',color=NAVY,lw=2); ax[1].set_xlabel('diâmetro externo do enrolamento (mm), $\\Delta L/L_0=1$'); ax[1].set_ylabel('$\\eta_{em}$'); ax[1].set_title('(b) Eficiência vs. tamanho da bobina')
plt.tight_layout(); plt.savefig('fig/s02_eficiencia.png',dpi=150,bbox_inches='tight'); plt.close()
print(json.dumps(dict(eta=[round(e,3) for e in eta],etaf=[round(e,3) for e in etaf],Ein=[round(e,2) for e in Ein],eta2=[round(e,3) for e in eta2])))
