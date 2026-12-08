"""Substitutos de machine, time e micropython para rodar o firmware do Pico sem hardware.
Cada acesso a pino ou relógio consome um tempo virtual (custo aproximado do MicroPython com
@micropython.native) e faz a planta avançar esse tempo."""
import math, types

PLANTA = None
CUSTO_US = {'pin_read': 2.0, 'pin_write': 2.0, 'ticks': 1.5, 'pwm': 3.0, 'adc': 4.0}


def _gasta(chave):
    PLANTA.avanca(CUSTO_US[chave] * 1e-6)


# ------------------------------------------------------------------ HX711 virtual (protocolo por bits)
class _HX:
    def __init__(self):
        self.bits = []; self.sck = 0

    def dt(self):
        if not self.bits:
            return 0                                   # 0 = conversão pronta
        return self.bits[0]

    def clock(self, nivel):
        if nivel == 1 and self.sck == 0:
            if not self.bits:
                cont = int(PLANTA.forca * 20000.0) & 0xFFFFFF
                self.bits = [(cont >> (23 - k)) & 1 for k in range(24)] + [0]
            else:
                pass
        if nivel == 0 and self.sck == 1 and self.bits:
            self.bits.pop(0)
        self.sck = nivel

HX = _HX()


class Pin:
    IN, OUT, PULL_UP = 0, 1, 2

    def __init__(self, n, modo=0, pull=None, value=None):
        self.n = n
        if value is not None:
            self.value(value)

    def value(self, v=None):
        p = PLANTA
        if v is None:
            _gasta('pin_read')
            return {10: p.s1, 11: p.s2}.get(self.n, lambda: _ler(self.n))()
        _gasta('pin_write')
        if self.n == 2:
            if v == 1 and p.sd == 0: p.cortes.append((p.t, p.x))
            p.sd = v
        elif self.n == 3: p.lin = v
        elif self.n == 5: HX.clock(v)
        elif self.n == 8: p.fan = v


def _ler(n):
    p = PLANTA
    if n == 4: return HX.dt()
    if n == 12: return 0 if p.pedal else 1
    if n == 13: return 0 if p.emg == 0 else 1
    if n == 14: return 0 if p.pac == 0 else 1
    return 1


class PWM:
    def __init__(self, pin): self.pin = pin
    def freq(self, f): pass
    def duty_u16(self, d):
        _gasta('pwm'); PLANTA.duty = d


class ADC:
    def __init__(self, n): self.n = n
    def read_u16(self):
        _gasta('adc'); p = PLANTA
        if self.n == 26:
            return int(min(65535, p.Vc * 15 / 135 / 3.3 * 65535))
        if self.n == 27:
            T = p.T + 273.15
            r = 10000.0 * math.exp(3950.0 * (1 / T - 1 / 298.15))
            return int(65535 * r / (r + 10000.0))
        if self.n == 28:
            return int(min(65535, p.i() * 0.025 / 3.3 * 65535))
        return 0


machine = types.ModuleType('machine'); machine.Pin, machine.PWM, machine.ADC = Pin, PWM, ADC

# ------------------------------------------------------------------ relógio virtual
utime = types.ModuleType('time')
def ticks_us():
    _gasta('ticks'); return int(round(PLANTA.t * 1e6))
def ticks_ms():
    _gasta('ticks'); return int(PLANTA.t * 1e3)
def ticks_diff(a, b): return a - b
def ticks_add(a, b): return a + b
def sleep_us(n): PLANTA.avanca(n * 1e-6)
def sleep_ms(n): PLANTA.avanca(n * 1e-3)
for f in (ticks_us, ticks_ms, ticks_diff, ticks_add, sleep_us, sleep_ms):
    setattr(utime, f.__name__, f)

micropython = types.ModuleType('micropython'); micropython.native = lambda f: f


def carregar_firmware(caminho):
    """Importa o firmware com machine/time/micropython substituídos."""
    import sys, importlib
    salvo = sys.modules.get('time')
    sys.modules['machine'], sys.modules['micropython'] = machine, micropython
    sys.modules['time'] = utime
    sys.path.insert(0, caminho)
    try:
        for m in ('eswt_fw', 'calib'):
            sys.modules.pop(m, None)
        fw = importlib.import_module('eswt_fw')
    finally:
        sys.modules['time'] = salvo
    return fw
