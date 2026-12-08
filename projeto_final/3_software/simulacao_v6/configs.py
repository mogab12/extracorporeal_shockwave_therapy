from sim6 import *
import json
P_AUX=3.0   # MCU, gate driver, ventilador, display (W) - estimativa
RTH_FAN=1.7; RTH_NOFAN=6.7; DT_MAX=40.0
CFG={
 'REF': dict(label='Referência (spec atual)', Vbus=56.0, Rext=0.09, dLr=3.0, k=6.0, F0=0.10, s_cut=-3e-3, C=4.7e-3, P_out=100.0, fan=True),
 'OTM': dict(label='Otimizada (recomendada)', Vbus=24.0, Rext=0.09, dLr=3.0, k=6.0, F0=0.10, s_cut=-7e-3, C=9.4e-3, P_out=31.2, fan=True),
 'ECO': dict(label='Econômica (mínima)',      Vbus=24.0, Rext=0.10, dLr=2.5, k=12.0, F0=0.10, s_cut=-7e-3, C=9.4e-3, P_out=72.0, fan=True),
}
def evaluate(c):
    cl=coil(awg=18,dL_ratio=c['dLr'])
    o=size(cl,Vbus=c['Vbus'],Rext=c['Rext'],k=c['k'],F0=c['F0'],s_cut=c['s_cut'])
    od=shot(cl,o['I_set'],Vbus=c['Vbus'],Rext=c['Rext'],k=c['k'],F0=c['F0'],s_cut=c['s_cut'],C=c['C'],P_out=c['P_out'])
    f_pow=(c['P_out']-P_AUX)/o['Ein']
    rth=RTH_FAN if c['fan'] else RTH_NOFAN
    f_th=DT_MAX/(rth*o['Ej_b'])
    r=dict(I=o['I_set'],Ein=o['Ein'],Ejb=o['Ej_b'],eta=o['eta'],f_mec=o['f_mec'],f_pow=f_pow,f_th=f_th,
           f_max=min(o['f_mec'],f_pow,f_th),efd12=efd(o['KE'],12),efd15=efd(o['KE'],15),
           P8=o['Ej_b']*8,dT8=o['Ej_b']*8*rth,Vmin=od['V_end'],v=o['v_imp'],t_ida=o['t_ida'],t_ret=o['t_ret'],
           Emola=o['E_mola'])
    return r
if __name__=='__main__':
    R={}
    for k,c in CFG.items():
        R[k]=evaluate(c); print(k,{a:round(b,3) for a,b in R[k].items()})
    json.dump(R,open('configs.json','w'),indent=1)
