"""Planta física para a co-simulação do firmware: barramento, meia-ponte, comparador com histerese,
bobina L(x), projétil, mola, impacto, sensores ópticos, HX711, NTC e térmica da bobina.
Mesmo modelo elétrico-magnético-mecânico do sim6 (valores práticos, 24 V)."""
import math

MU0 = 4e-7 * math.pi


class Planta:
    def __init__(self, friccao=0.0, T_amb=25.0, Rth=1.7, Cth=80.0):
        # bobina (200 esp. AWG 18, Ø13/Ø35 x 30 mm, carcaça ΔL/L0 = 3)
        self.R_bob, self.R_ext = 0.3152, 0.09
        self.L0, self.dL, self.w = 0.4548e-3, 1.3644e-3, 0.010
        # mecânica
        self.m, self.k, self.F0 = 0.007, 6.0, 0.10
        self.x_rep, self.x_imp = -0.025, 0.035
        self.friccao = friccao
        # barramento
        self.C, self.V0, self.I_fonte = 9.4e-3, 24.0, 1.29
        # sensores
        self.x_s1, self.x_s2, self.meio = -0.024, 0.028, 0.004
        # estado
        self.t = 0.0; self.lam = 0.0; self.x = self.x_rep; self.v = 0.0; self.Vc = 24.0
        self.hin = 0; self.iref_f = 0.0; self.T = T_amb; self.T_amb = T_amb; self.Rth = Rth; self.Cth = Cth
        self.EJ = 0.0
        self.fan, self.fan_quebrado = 0, False
        # entradas vindas do firmware
        self.sd, self.lin, self.duty = 1, 0, 0
        # cenário (humano)
        self.pedal, self.emg, self.pac, self.forca = 1, 1, 1, 0.0
        # registro
        self.rec = None
        self.impactos = []
        self.cortes = []
        self.zeros = []

    # ------------------------------------------------------------------ auxiliares
    def L(self, x):
        return self.L0 + self.dL * math.exp(-x * x / (2 * self.w * self.w))

    def dLdx(self, x):
        return -self.dL * x / (self.w * self.w) * math.exp(-x * x / (2 * self.w * self.w))

    def i(self):
        return max(self.lam / self.L(self.x), 0.0)

    def s1(self):
        return 0 if abs(self.x - self.x_s1) <= self.meio else 1

    def s2(self):
        return 0 if abs(self.x - self.x_s2) <= self.meio else 1

    # ------------------------------------------------------------------ integração
    def avanca(self, dt_total):
        t_fim = self.t + dt_total
        while self.t < t_fim - 1e-12:
            ativo = self.lam > 1e-9 or self.sd == 0
            movendo = abs(self.v) > 1e-6 or self.x > self.x_rep + 1e-6
            dt = 1e-6 if ativo else (1e-5 if movendo else 1e-4)
            dt = min(dt, t_fim - self.t)
            self.passo(dt)

    def passo(self, dt):
        x, v = self.x, self.v
        L = self.L(x); i = max(self.lam / L, 0.0)
        # referência filtrada (RC de 50 us)
        iref = 21.12 * self.duty / 65535.0
        self.iref_f += (iref - self.iref_f) * min(1.0, dt / 50e-6)
        # comparador LM311 com histerese de ±0,5 A
        if i > self.iref_f + 0.5:
            self.hin = 0
        elif i < self.iref_f - 0.5:
            self.hin = 1
        # meia-ponte assimétrica
        if self.sd == 1 or self.lin == 0 or self.emg == 0:      # emergência corta SD por hardware
            vab = -self.Vc if i > 1e-4 else 0.0           # diodos devolvem a energia
        else:
            vab = self.Vc if self.hin else 0.0             # modo 1 ou roda livre
        R = self.R_bob + self.R_ext
        lam_ant = self.lam
        self.lam += (vab - i * R) * dt
        if self.lam < 0:
            self.lam = 0.0
        if lam_ant > 0 and self.lam == 0.0:
            self.zeros.append((self.t, self.x))
        p_bus = vab * i
        self.Vc = math.sqrt(max(self.Vc * self.Vc - 2 * p_bus * dt / self.C, 1.0))
        if self.Vc < self.V0:
            self.Vc = min(self.V0, self.Vc + self.I_fonte * dt / self.C)
        # térmica
        pj = i * i * self.R_bob
        self.EJ += pj * dt
        rth = 1.7 if (self.fan and not self.fan_quebrado) else 6.7
        self.T += (pj - (self.T - self.T_amb) / rth) / self.Cth * dt
        # mecânica
        F = 0.5 * i * i * self.dLdx(x) - (self.F0 + self.k * (x - self.x_rep))
        if abs(v) > 1e-6:
            F -= math.copysign(self.friccao, v)
        elif F > 0:
            F = max(0.0, F - self.friccao)
        else:
            F = 0.0 if x <= self.x_rep + 1e-9 else min(0.0, F + self.friccao)
        v += F / self.m * dt
        x += v * dt
        if x >= self.x_imp and v > 0:
            self.impactos.append((self.t, v))
            x, v = self.x_imp, 0.0                       # impedâncias iguais: o projétil para
        if x <= self.x_rep and v < 0:
            x, v = self.x_rep, 0.0                       # batente
        self.x, self.v = x, v
        self.t += dt
        if self.rec is not None:
            self.rec.append((self.t, i, x, v, self.Vc, self.sd, self.lin, self.hin, self.s1(), self.s2(), self.iref_f))
