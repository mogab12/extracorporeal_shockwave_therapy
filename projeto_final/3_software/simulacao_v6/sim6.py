"""Simulacao v6: modelo acoplado (emsim2) + mola de tracao + valores praticos de componentes.
Ciclo: aceleracao com corrente regulada -> corte -> voo com mola ate o impacto (L_tubo) ->
retorno pela mola (formula fechada) -> frequencia, energia, calor, EFD e queda do barramento."""
import numpy as np
from scipy.optimize import brentq
MU0 = 4e-7*np.pi; RHO_CU = 1.72e-8

AWG = {17: 1.039e-6, 18: 0.823e-6, 19: 0.653e-6}   # secao (m^2)

def coil(N=200, bore=13e-3, od=35e-3, lc=30e-3, awg=18, dL_ratio=3.0, nag=0.6):
    lmean = np.pi*(od+bore)/2
    R = RHO_CU*N*lmean/AWG[awg]
    rmean = (od+bore)/4
    L0 = nag*MU0*N**2*np.pi*rmean**2/lc
    return dict(N=N, R=R, L0=L0, dL=dL_ratio*L0, w=lc/3, lwire=N*lmean, awg=awg)

def shot(cfg, I_set, Vbus=56.0, dI=1.0, Rext=0.09, m=0.007, s0=-25e-3, s_cut=-3e-3,
         k=6.0, F0=0.10, L_tube=0.06, dt=1e-6, record=False, C=None, P_out=0.0, V0=None):
    L0, dL, w = cfg['L0'], cfg['dL'], cfg['w']; Rb = cfg['R']; R = Rb+Rext
    lam = 0.0; s = s0; v = 0.0; Ein = Ej_b = Ej_e = 0.0; ph = 1; sw = 1; t = 0.0
    rec = []; t_cut = None; Vc = Vbus; V0 = V0 or Vbus
    while True:
        e = np.exp(-s*s/(2*w*w)); Ls = L0+dL*e; Lps = -dL*s/(w*w)*e
        i = max(lam/Ls, 0.0)
        if ph == 1:
            if i > I_set+dI/2: sw = 0
            elif i < I_set-dI/2: sw = 1
            vc = Vc if sw else 0.0
            if s >= s_cut: ph = 2; t_cut = t
        if ph == 2:
            vc = -Vc
            if i <= 1e-4: ph = 3; lam = 0.0; i = 0.0; t_off = t
        if ph < 3:
            lam += (vc-i*R)*dt
            Ein += vc*i*dt; Ej_b += i*i*Rb*dt; Ej_e += i*i*Rext*dt
            if C:
                Vc = np.sqrt(max(Vc*Vc - 2*vc*i*dt/C, 1.0))
        if C and Vc < V0:
            Vc = min(np.sqrt(Vc*Vc + 2*P_out*dt/C), V0)
        F = 0.5*i*i*Lps - (F0 + k*(s-s0))
        v += F/m*dt; s += v*dt; t += dt
        if record and int(round(t/dt)) % 10 == 0: rec.append((t, i, s, v, ph, Vc))
        if s >= s0+L_tube: break
        if t > 0.08 or v < -0.5: return None          # nao chegou ao transmissor
    x0 = F0/k; om = np.sqrt(k/m)
    t_ret = np.arccos(x0/(L_tube+x0))/om
    out = dict(v_imp=v, KE=0.5*m*v*v, Ein=Ein, Ej_b=Ej_b, Ej_e=Ej_e, t_ida=t, t_ret=t_ret,
               t_cut=t_cut, t_on=t_off, f_mec=1/(t+t_ret), I_set=I_set,
               E_mola=0.5*k*((L_tube+x0)**2-x0**2), V_end=Vc, V_min=None)
    out['eta'] = out['KE']/Ein
    if record: out['rec'] = np.array(rec)
    return out

def size(cfg, v_target=6.95, **kw):
    def f(I):
        o = shot(cfg, I, **kw)
        return (o['v_imp'] if o else 0.0) - v_target
    I = brentq(f, 3, 80, xtol=0.02)
    return shot(cfg, I, **kw)

def efd(KE, d_mm, eta_rev=0.35):
    return eta_rev*KE/(np.pi*(d_mm/2)**2)*1e3     # mJ/mm2

def f_term(Ej_b, Rth, dT_max=40.0):
    return dT_max/(Rth*Ej_b)

def burst(E_shot_fn, C, V0, P_out, f, n=60, V_min=None):
    """Tensao do barramento ao longo de uma rajada: cada disparo retira E_shot(V),
    a fonte repoe com potencia constante P_out ate V0."""
    V = V0; T = 1.0/f; Vs = []
    for _ in range(n):
        E = E_shot_fn(V)
        V = np.sqrt(max(V*V-2*E/C, 0.0)); Vs.append(V)
        E_rec = min(P_out*T, 0.5*C*(V0*V0-V*V))
        V = np.sqrt(V*V+2*E_rec/C)
    return np.array(Vs)
