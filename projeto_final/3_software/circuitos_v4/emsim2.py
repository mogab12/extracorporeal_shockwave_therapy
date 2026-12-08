import numpy as np
from scipy.optimize import brentq
MU0=4e-7*np.pi; RHO_CU=1.72e-8

def coil(N=200, bore=13e-3, od=35e-3, lc=30e-3, fill=0.6, dL_ratio=0.5, nag=0.6):
    Acu=lc*(od-bore)/2*fill; lmean=np.pi*(od+bore)/2
    R=RHO_CU*N**2*lmean/Acu; rmean=(od+bore)/4
    L0=nag*MU0*N**2*np.pi*rmean**2/lc
    return dict(N=N,R=R,L0=L0,dL=dL_ratio*L0,w=lc/3,od=od,lc=lc)

def sim(cfg, mode='corrente', I_set=20.0, dI=1.0, Vbus=60.0, C=100e-6, V0=130.0, m=0.007,
        s0=-25e-3, s_cut=-3e-3, dt=1e-6, tmax=0.04, Rext=0.05, record=False):
    L0,dL,w=cfg['L0'],cfg['dL'],cfg['w']; R=cfg['R']+Rext
    Vc=V0 if mode=='capacitor' else Vbus
    lam=0.0; s=s0; v=0.0; Ein=0.0; Ejoule=0.0; ph=1; sw=1; t=0.0
    rec=[] 
    while t<tmax:
        Ls=L0+dL*np.exp(-s*s/(2*w*w)); Lps=-dL*s/(w*w)*np.exp(-s*s/(2*w*w))
        i=max(lam/Ls,0.0)
        if ph==1:
            if mode=='corrente':
                if i>I_set+dI/2: sw=0
                elif i<I_set-dI/2: sw=1
                vc=Vbus if sw else 0.0
            else:
                vc=Vc
            if s>=s_cut: ph=2
        if ph==2:
            if i<=1e-4: ph=3; lam=0.0; i=0.0
            vc=-(Vc if mode=='capacitor' else Vbus)
        if ph==3:
            vc=0.0; i=0.0
            if not record: break
        if ph<3:
            lam+=(vc-i*R)*dt
            P=vc*i; Ein+=P*dt; Ejoule+=i*i*R*dt
            if mode=='capacitor': Vc=np.sqrt(max(Vc*Vc-2*P*dt/C,0.0))
        F=0.5*i*i*Lps
        v+=F/m*dt; s+=v*dt; t+=dt
        if record and int(t/dt)%10==0: rec.append((t,i,Vc,s,v,ph))
        if mode=='capacitor' and ph==1 and t>0.02: break   # nunca chegou ao corte
    KE=0.5*m*v*v
    out=dict(vf=v,KE=KE,Ein=Ein,Ej=Ejoule,eta=KE/Ein if Ein>0 else np.nan,t_end=t,s_end=s)
    if record: out['rec']=np.array(rec)
    return out

def size_I(cfg, v_target=6.95, **kw):
    f=lambda I: sim(cfg,I_set=I,**kw)['vf']-v_target
    return brentq(f,2,300,xtol=0.05)

if __name__=='__main__':
    import time; t0=time.time()
    cfg=coil(); print('R=%.3f ohm L0=%.3f mH tau=L0/R=%.2f ms'%(cfg['R'],cfg['L0']*1e3,cfg['L0']/cfg['R']*1e3))
    r=sim(cfg,mode='capacitor'); print('despejo 100uF/130V: v=%.3f m/s eta=%.4f s_end=%.1f mm'%(r['vf'],r['eta'],r['s_end']*1e3))
    print(time.time()-t0)
