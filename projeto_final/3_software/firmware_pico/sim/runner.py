import mocks, planta
def novo(**kw):
    p = planta.Planta(**kw); mocks.PLANTA = p; mocks.HX.__init__()
    fw = mocks.carregar_firmware('/home/claude/mcu/firmware')
    return p, fw
def sessao(p, c, t_fim, cenario=None, registro=None):
    while p.t < t_fim:
        if cenario: cenario(p)
        e = c.passo()
        if registro is not None: registro.append((p.t, c.estado, c.motivo, c.n))
        p.avanca(max(e, 1) * 1e-3)
