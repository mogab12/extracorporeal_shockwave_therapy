import runner, json, sys
quebrado = sys.argv[1] == '1'
p, fw = runner.novo(); c = fw.Console(); p.fan_quebrado = quebrado
p.pedal = 1; p.forca = 15; c.efd_alvo = 0.5; c.f_ajuste = 16; c.n_max = 100000
reg = []; ult = [0.0]
def cen(p):
    if p.t - ult[0] > 1.0:
        reg.append((p.t, p.T, c.n, c.freq_permitida(p.T), c.estado)); ult[0] = p.t
runner.sessao(p, c, 600.0, cen)
json.dump(dict(reg=reg, log=c.log[::10]), open(f'term_{int(quebrado)}.json', 'w'))
print('fim', c.n, p.T)
