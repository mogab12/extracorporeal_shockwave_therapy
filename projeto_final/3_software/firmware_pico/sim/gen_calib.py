"""Gera firmware/calib.py: tabelas de calibração por corrente de referência, obtidas com a planta.
Regra de corte: o corte mais tardio em que a corrente zera pelo menos 1 mm antes do centro magnético.
No equipamento real, as tabelas vêm dos ensaios 4 e 10 (velocidade e instante de corte)."""
from planta import Planta
import math
MARGEM = -0.001
I_GRID = [7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20]

def dispara(I, x_cut):
    p = Planta(); p.duty = int(I / 21.12 * 65535); p.avanca(300e-6)
    t0 = p.t; p.lin = 1; p.sd = 0
    while p.s1() == 0: p.passo(1e-6)
    t1 = p.t
    while p.x < x_cut and p.t - t0 < 0.04: p.passo(1e-6)
    t2 = p.t; p.sd = 1; p.lin = 0; p.duty = 0
    while p.lam > 0: p.passo(1e-6)
    xz = p.x
    while not p.impactos and p.t - t0 < 0.08: p.avanca(1e-5)
    v = p.impactos[0][1] if p.impactos else 0.0
    return (t1 - t0) * 1e6, (t2 - t1) * 1e6, v, xz

rows = []
for I in I_GRID:
    a, b = -0.014, -0.0015
    if dispara(I, b)[3] <= MARGEM:
        xc = b
    else:
        for _ in range(14):
            m = (a + b) / 2
            if dispara(I, m)[3] <= MARGEM: a = m
            else: b = m
        xc = a
    tp, ta, v, xz = dispara(I, xc)
    efd = 0.35 * 0.5 * 0.007 * v * v / (math.pi * 36) * 1e3
    rows.append((I, tp, ta, v, efd, xc))
    print(I, round(xc * 1e3, 2), round(xz * 1e3, 2), round(tp), round(ta), round(v, 3), round(efd, 3), flush=True)
with open('../firmware/calib.py', 'w') as f:
    f.write('# calib.py — tabelas de calibração por corrente de referência (geradas pela planta;\n')
    f.write('# no equipamento real, substituir pelos valores medidos nos ensaios 4 e 10)\n')
    f.write('I_SET = %r\n' % [r[0] for r in rows])
    f.write('X_CORTE_MM = %r   # posição de corte: corrente zera 1 mm antes do centro\n' % [round(r[5] * 1e3, 2) for r in rows])
    f.write('T_PARTIDA = %r   # us, do disparo até o projétil sair do sensor traseiro\n' % [round(r[1]) for r in rows])
    f.write('T_ATRASO = %r   # us, da saída do sensor traseiro até a posição de corte\n' % [round(r[2]) for r in rows])
    f.write('V_IMPACTO = %r   # m/s\n' % [round(r[3], 3) for r in rows])
    f.write('EFD12 = %r   # mJ/mm², ponteira Ø12\n' % [round(r[4], 4) for r in rows])
