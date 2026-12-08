import mocks, planta, json, sys
p = planta.Planta(); mocks.PLANTA = p
fw = mocks.carregar_firmware('/home/claude/mcu/firmware')
c = fw.Console()
p.pedal, p.forca = 1, 15.0
c.efd_alvo = float(sys.argv[1]) if len(sys.argv) > 1 else 0.25
p.avanca(0.01)
p.rec = []
espera = c.passo()
print('estado', c.estado, c.motivo, 'espera', espera, 'log', c.log, 'cortes', c.ultimo)
import numpy as np
r = np.array(p.rec); np.save('rec_disparo.npy', r)
t0 = c.ultimo[0]*1e-6
# posição no corte
k = np.argmin(abs(r[:,0] - c.ultimo[2]*1e-6)); print('x no corte (mm)', r[k,2]*1e3, 'v real impacto', p.impactos)
