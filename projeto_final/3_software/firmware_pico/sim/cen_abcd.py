import runner, json, numpy as np
out = {}
# ---------- A: um disparo detalhado (EFD 0,25, Ø12)
p, fw = runner.novo(); c = fw.Console(); p.pedal = 1; p.forca = 15; c.efd_alvo = 0.25
p.avanca(0.01); p.rec = []; t_ini = p.t
c.passo(); p.avanca(0.05)
r = np.array(p.rec); r = r[::5]
np.save('A_rec.npy', r)
out['A'] = dict(t0=t_ini, ultimo=c.ultimo, log=c.log, cortes=p.cortes, impactos=p.impactos, i_set=c.log[0][2])
print('A', c.log, p.cortes, p.impactos)
# ---------- B: precisão do corte
B = []
for esc in (True, False):
    for fr, dlr in ((0.0, 3.0), (0.05, 3.0), (0.09, 3.0), (0.0, 2.5)):
        for I in range(8, 21, 2):
            p, fw = runner.novo(friccao=fr); p.dL = dlr * p.L0; fw.ESCALA_PARTIDA = esc; c = fw.Console()
            p.avanca(0.005); c.i_set = float(I)
            v, err = c.disparo(); p.avanca(0.02)
            vt = p.impactos[0][1] if p.impactos else 0
            B.append(dict(esc=esc, fr=fr, dlr=dlr, I=I, xcut=p.cortes[-1][1] * 1e3 if p.cortes else None, xzero=p.zeros[-1][1] * 1e3 if p.zeros else None, vmed=v, vreal=vt))
    print('B esc', esc, [(b['fr'], b['dlr'], b['I'], round(b['xcut'], 2)) for b in B if b['esc'] == esc and b['I'] in (8, 14, 20)])
out['B'] = B
# ---------- C: malha de dose com degrau de atrito
C = {}
for KI in (1.0, 0.0):
    p, fw = runner.novo(); fw.K_I = KI; c = fw.Console(); p.pedal = 1; p.forca = 15; c.efd_alvo = 0.25; c.f_ajuste = 8
    p.dL = 2.5 * p.L0                      # carcaça real pior que a da calibração
    def cen(p):
        p.friccao = 0.06 if p.t > 3.0 else 0.0
    runner.sessao(p, c, 6.0, cen)
    C[str(KI)] = dict(log=c.log, imp=[(t, v) for t, v in p.impactos])
    print('C KI', KI, c.n, c.estado, c.motivo, [(round(l[2], 2), round(l[4], 3)) for l in c.log[::6]])
out['C'] = C
# ---------- D: interlocks
p, fw = runner.novo(); c = fw.Console(); c.efd_alvo = 0.25; c.f_ajuste = 8
def cen(p):
    t = p.t
    p.pedal = 1 if (0.5 < t < 5.5 or t > 6.0) else 0
    p.forca = 2.0 if 2.5 < t < 3.2 else 15.0
    p.pac = 0 if 4.0 < t < 4.6 else 1
    p.emg = 0 if 7.0 < t < 7.6 else 1
reg = []
runner.sessao(p, c, 8.5, cen, reg)
out['D'] = dict(reg=reg, log=c.log, imp=p.impactos)
print('D disparos', c.n, set((r[1], r[2]) for r in reg))
json.dump(out, open('abcd.json', 'w'), default=float)
