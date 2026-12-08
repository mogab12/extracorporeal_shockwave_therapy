# eswt_fw.py — firmware do console ESWT radial eletromagnético (PMR3540, EPUSP)
# Alvo: Raspberry Pi Pico (RP2040) com MicroPython.
#
# Divisão de tarefas:
#   Nível 1 (corrente) é HARDWARE: LM311 com histerese liga/desliga S1 pelo pino HIN do IR2110.
#   O firmware faz os níveis 2 (sequência do disparo), 3 (dose) e 4 (supervisório).
#
# Convenção dos sensores ópticos (TCRT5000 + comparador): 0 = projétil na frente do sensor.

from machine import Pin, PWM, ADC
import gc
import math
import time
import micropython
import calib

# ------------------------------------------------------------------ pinagem
PIN_SD, PIN_LIN = 2, 3          # IR2110: SD=1 desliga S1 e S2 (pull-up externo); LIN liga S2
PIN_HX_DT, PIN_HX_SCK = 4, 5    # HX711 (célula de carga)
PIN_K1, PIN_FAN = 7, 8          # relé de descarga do barramento; ventilador (via MOSFET)
PIN_S1, PIN_S2 = 10, 11         # sensor óptico traseiro (repouso/partida) e dianteiro (velocidade)
PIN_PEDAL, PIN_EMG, PIN_PAC = 12, 13, 14   # pedal, estado da emergência, parada do paciente
PIN_REF = 15                    # PWM -> filtro RC -> divisor -> referência do LM311
ADC_VBUS, ADC_NTC, ADC_ISH = 26, 27, 28

# ------------------------------------------------------------------ constantes de hardware
A_POR_DUTY = 21.12        # A de referência por duty unitário: 3,3 V * 0,16 / 0,025 ohm
K_VBUS = 3.3 * (120 + 15) / 15 / 65535    # divisor 120k/15k
L_EFF = 8.0e-3            # comprimento efetivo visto pelo sensor dianteiro (calibrar)
M_PROJ = 0.007            # kg
ETA_REV = 0.35            # fração da energia que chega ao tecido (medir no ensaio 6)
A_MOLA = 59.7             # m/s², desaceleração pela mola entre o sensor dianteiro e o impacto
D_S2 = 0.007              # m, do centro da janela do sensor dianteiro até o impacto

# ------------------------------------------------------------------ limites
I_MIN, I_MAX = 7.0, 20.0
V_MIN_DISPARO = 22.5      # V no barramento para liberar o disparo
T_DERATE, T_STOP = 55.0, 65.0   # °C no enrolamento
F_MIN, F_MAX = 5.0, 40.0  # N de força de contato (a definir com o Dr. Clécio)
T_MAX_VOO = 12000         # us do corte até o sensor dianteiro
T_MAX_RETORNO = 120       # ms para o projétil voltar ao repouso
K_I = 1.0                 # A por (m/s): ganho da correção disparo a disparo
ESCALA_PARTIDA = False    # True: escala o atraso pela partida medida (ver simulação B)

PRONTO, DISPARO, RETORNO, PAUSA, FALHA = 'PRONTO', 'DISPARO', 'RETORNO', 'PAUSA', 'FALHA'


def interp(x, xs, ys):
    if x <= xs[0]:
        return ys[0]
    for k in range(1, len(xs)):
        if x <= xs[k]:
            f = (x - xs[k - 1]) / (xs[k] - xs[k - 1])
            return ys[k - 1] + f * (ys[k] - ys[k - 1])
    return ys[-1]


class HX711:
    """Leitura da célula de carga por bit-bang (24 bits, ganho 128)."""
    def __init__(self, dt, sck, escala=1.0 / 20000.0, zero=0):
        self.dt = Pin(dt, Pin.IN)
        self.sck = Pin(sck, Pin.OUT, value=0)
        self.escala, self.zero = escala, zero

    def pronto(self):
        return self.dt.value() == 0

    def ler_newton(self):
        v = 0
        for _ in range(24):
            self.sck.value(1)
            v = (v << 1) | self.dt.value()
            self.sck.value(0)
        self.sck.value(1)
        self.sck.value(0)                     # 25º pulso: canal A, ganho 128
        if v & 0x800000:
            v -= 0x1000000
        return (v - self.zero) * self.escala


class Console:
    def __init__(self):
        self.sd = Pin(PIN_SD, Pin.OUT, value=1)       # começa desligado (seguro)
        self.lin = Pin(PIN_LIN, Pin.OUT, value=0)
        self.ref = PWM(Pin(PIN_REF))
        self.ref.freq(200_000)
        self.ref.duty_u16(0)
        self.k1 = Pin(PIN_K1, Pin.OUT, value=0)
        self.fan = Pin(PIN_FAN, Pin.OUT, value=0)
        self.s1 = Pin(PIN_S1, Pin.IN, Pin.PULL_UP)
        self.s2 = Pin(PIN_S2, Pin.IN, Pin.PULL_UP)
        self.pedal = Pin(PIN_PEDAL, Pin.IN, Pin.PULL_UP)   # 0 = pressionado
        self.emg = Pin(PIN_EMG, Pin.IN, Pin.PULL_UP)       # 0 = emergência acionada
        self.pac = Pin(PIN_PAC, Pin.IN, Pin.PULL_UP)       # 0 = paciente pediu parada
        self.adc_vbus, self.adc_ntc = ADC(ADC_VBUS), ADC(ADC_NTC)
        self.hx = HX711(PIN_HX_DT, PIN_HX_SCK)
        self.forca = 0.0
        self.estado = PRONTO
        self.motivo = ''
        self.n = 0
        self.log = []
        # parâmetros da sessão (vindos da interface)
        self.efd_alvo, self.diam_mm, self.f_ajuste, self.n_max = 0.20, 12, 8.0, 2000
        self.tendao = False
        self.i_set = None

    # ---------------------------------------------------------- medidas lentas
    def vbus(self):
        return self.adc_vbus.read_u16() * K_VBUS

    def temperatura(self):
        # NTC 10k (B = 3950) para o GND, resistor de 10k para 3,3 V
        r = self.adc_ntc.read_u16()
        r = max(1, min(65534, r))
        rntc = 10000.0 * r / (65535 - r)
        return 1.0 / (1.0 / 298.15 + math.log(rntc / 10000.0) / 3950.0) - 273.15

    # ---------------------------------------------------------- dose (nível 3)
    def v_alvo(self):
        area = 3.14159 * (self.diam_mm / 2) ** 2              # mm²
        ke = self.efd_alvo * area / ETA_REV * 1e-3              # J
        return (2 * ke / M_PROJ) ** 0.5

    def i_inicial(self):
        return interp(self.v_alvo(), calib.V_IMPACTO, calib.I_SET)

    def corrige(self, v_med):
        self.i_set += K_I * (self.v_alvo() - v_med)
        self.i_set = max(I_MIN, min(self.i_max_indicacao(), self.i_set))

    def i_max_indicacao(self):
        # indicação em tendão: dose limitada a 0,28 mJ/mm² (Wang, 2012)
        return interp(0.28, calib.EFD12, calib.I_SET) if self.tendao else I_MAX

    # ---------------------------------------------------------- supervisório (nível 4)
    def freq_permitida(self, T):
        if T >= T_STOP:
            return 0.0
        if T <= T_DERATE:
            return self.f_ajuste
        return max(1.0, self.f_ajuste * (T_STOP - T) / (T_STOP - T_DERATE))

    def liberado(self):
        T = self.temperatura()
        self.fan.value(1 if T > 35 else 0)
        if self.hx.pronto():
            self.forca = self.hx.ler_newton()
        if self.emg.value() == 0:
            return False, 'emergência'
        if self.pac.value() == 0:
            return False, 'parada do paciente'
        if self.pedal.value() == 1:
            return False, 'pedal solto'
        if not (F_MIN <= self.forca <= F_MAX):
            return False, 'sem contato'
        if self.s1.value() == 1:
            return False, 'projétil fora do repouso'
        if self.vbus() < V_MIN_DISPARO:
            return False, 'barramento baixo'
        if self.freq_permitida(T) <= 0:
            return False, 'temperatura'
        if self.n >= self.n_max:
            return False, 'fim da sessão'
        return True, ''

    # ---------------------------------------------------------- disparo (nível 2)
    def _corta(self):
        self.sd.value(1)               # modo 3: S1 e S2 abertos, -Vbus na bobina
        self.lin.value(0)
        self.ref.duty_u16(0)

    @micropython.native
    def disparo(self):
        i_set = self.i_set
        gc.collect()
        gc.disable()                                         # sem coleta de lixo durante o disparo
        self.ref.duty_u16(int(i_set / A_POR_DUTY * 65535))
        time.sleep_us(300)                                   # filtro RC da referência
        t_lim = int(1.5 * interp(i_set, calib.I_SET, calib.T_PARTIDA))
        t0 = time.ticks_us()
        self.lin.value(1)
        self.sd.value(0)                                     # modos 1 e 2: o LM311 regula a corrente
        while self.s1.value() == 0:                          # espera sair do sensor traseiro
            if time.ticks_diff(time.ticks_us(), t0) > t_lim:
                self._corta(); gc.enable()
                return None, 'projétil não partiu'
        t1 = time.ticks_us()
        dt_partida = time.ticks_diff(t1, t0)
        # atraso até s_cut: tabela de calibração, escalada pela partida medida
        esc = dt_partida / interp(i_set, calib.I_SET, calib.T_PARTIDA) if ESCALA_PARTIDA else 1.0
        t_corte = time.ticks_add(t1, int(esc * interp(i_set, calib.I_SET, calib.T_ATRASO)))
        while time.ticks_diff(t_corte, time.ticks_us()) > 0:
            pass
        self.sd.value(1)                                     # corte: desmagnetiza
        tc = time.ticks_us()
        while self.s2.value() == 1:                          # espera a frente do projétil
            if time.ticks_diff(time.ticks_us(), tc) > T_MAX_VOO:
                self._corta(); gc.enable()
                return None, 'impacto não detectado'
        t2 = time.ticks_us()
        while self.s2.value() == 0:
            pass
        t3 = time.ticks_us()
        self._corta()
        gc.enable()
        v = L_EFF / (time.ticks_diff(t3, t2) * 1e-6)         # velocidade na janela do sensor
        v = max(0.0, v * v - 2 * A_MOLA * D_S2) ** 0.5       # extrapolada até o impacto
        self.ultimo = (t0, t1, tc, t2, t3, esc)
        return v, ''

    def espera_retorno(self):
        t = time.ticks_ms()
        while self.s1.value() == 1:
            if time.ticks_diff(time.ticks_ms(), t) > T_MAX_RETORNO:
                return False
            time.sleep_us(200)
        return True

    # ---------------------------------------------------------- laço principal
    def passo(self):
        """Uma iteração do laço principal. Retorna o tempo de espera até a próxima (ms)."""
        if self.estado == FALHA:
            return 100
        ok, motivo = self.liberado()
        if not ok:
            self.estado, self.motivo = PAUSA, motivo
            return 20
        if self.i_set is None:
            self.i_set = self.i_inicial()
        T = self.temperatura()
        periodo_ms = 1000.0 / self.freq_permitida(T)
        t_ini = time.ticks_ms()
        self.estado, self.motivo = DISPARO, ''
        v, erro = self.disparo()
        if v is None:
            self.estado, self.motivo = FALHA, erro
            return 100
        self.n += 1
        efd = 0.5 * M_PROJ * v * v * ETA_REV / (3.14159 * (self.diam_mm / 2) ** 2) * 1e3
        self.log.append((time.ticks_ms(), self.n, self.i_set, v, efd, T, self.vbus()))
        self.corrige(v)
        self.estado = RETORNO
        if not self.espera_retorno():
            self.estado, self.motivo = FALHA, 'projétil não voltou'
            return 100
        self.estado = PRONTO
        resto = periodo_ms - time.ticks_diff(time.ticks_ms(), t_ini)
        return max(0, int(resto))


def main():
    c = Console()
    while True:
        time.sleep_ms(c.passo())
