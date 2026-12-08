import matplotlib; matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch
INK="#16202B"; MUTED="#5B6672"; B="#0A7BA8"; O="#C8680A"; P="#6A4C93"; G="#2E7D5B"; RED="#A8323E"
plt.rcParams.update({"font.family":"DejaVu Sans","font.size":11,"savefig.dpi":200})
def box(a,x,y,w,h,t,sub,c,fc="#FFFFFF",fs=12):
    a.add_patch(FancyBboxPatch((x,y),w,h,boxstyle="round,pad=0,rounding_size=1.0",fc=fc,ec=c,lw=1.8,zorder=3))
    a.text(x+1.4,y+h-1.6,t,ha='left',va='top',fontsize=fs,weight='bold',color=c,zorder=4)
    a.text(x+1.4,y+h-5.2,sub,ha='left',va='top',fontsize=fs-1.5,color=INK,zorder=4,linespacing=1.35)

# ===================== arquitetura RP2040 usada
f,a=plt.subplots(figsize=(15,8)); a.axis('off'); a.set_xlim(0,150); a.set_ylim(0,80)
a.add_patch(FancyBboxPatch((1,1),96,77,boxstyle="round,pad=0,rounding_size=2",fc="#EEF4F1",ec=G,lw=2))
a.text(3,75.5,'RP2040 (Raspberry Pi Pico)',fontsize=14,weight='bold',color=G,va='top')
box(a,4,52,28,18,'Núcleo 0','Cortex-M0+ 133 MHz\nlaço do firmware:\ndisparo, dose, supervisório',P)
box(a,35,52,28,18,'Núcleo 1','Cortex-M0+ 133 MHz\ninterface (TFT, encoder)\ne registro da sessão',MUTED)
box(a,66,52,28,18,'Memória','264 KB de SRAM\n2 MB de flash (MicroPython\n+ firmware + tabelas)',MUTED)
box(a,4,28,28,20,'GPIO (SIO)','SD, LIN → IR2110\nS1, S2 ← sensores ópticos\npedal, paciente, emergência\nK1, ventilador, buzzer',P)
box(a,35,28,28,20,'PWM (slice 7B)','GP15 a 200 kHz,\n16 bits → filtro RC\n→ referência I_set',P)
box(a,66,28,28,20,'ADC 12 bits','500 kamostras/s\nGP26 V_bus · GP27 NTC\nGP28 corrente no shunt',B)
box(a,4,4,28,20,'SPI0 · UART0','TFT 1,8" (SPI)\nregistro para o PC (UART)',MUTED)
box(a,35,4,28,20,'PIO (8 máquinas)','reserva: corte com\nlatência de ns, se o\nensaio 10 pedir',O)
box(a,66,4,28,20,'Timer de 64 bits','ticks_us() para medir\npartida, corte e a\nvelocidade no sensor S2',B)
# fora do chip
box(a,104,56,44,19,'Hardware analógico (nível 1)','LM311 com histerese mantém\na corrente em I_set ± 0,5 A;\nIR2110 aciona S1 e S2',P,fc="#F4F0F8")
box(a,104,30,44,19,'Peça de mão','S1, S2 (TCRT5000), NTC,\nHX711, ventilador',B,fc="#EEF4F8")
box(a,104,4,44,19,'Operador e paciente','pedal, encoder, TFT,\nbotão de parada, emergência',O,fc="#FDF3E8")
for y in (65,39,13):
    a.annotate('',xy=(104,y),xytext=(97,y),arrowprops=dict(arrowstyle='<->',color=INK,lw=1.5))
f.savefig('/home/claude/mcu/figs/arq_rp2040.png',facecolor='white',bbox_inches='tight',pad_inches=0.1); plt.close(f)

# ===================== máquina de estados
f,a=plt.subplots(figsize=(15,6.2)); a.axis('off'); a.set_xlim(0,150); a.set_ylim(0,62)
def st(x,y,t,sub,c):
    a.add_patch(FancyBboxPatch((x,y),26,14,boxstyle="round,pad=0,rounding_size=3",fc="#FFFFFF",ec=c,lw=2.2,zorder=3))
    a.text(x+13,y+9.5,t,ha='center',va='center',fontsize=13,weight='bold',color=c,zorder=4)
    a.text(x+13,y+4.2,sub,ha='center',va='center',fontsize=9.5,color=INK,zorder=4,linespacing=1.3)
st(6,40,'PRONTO','checa interlocks\n(V_bus, T, força, pedal)',G)
st(62,40,'DISPARO','PWM, SD = 0, corte após S1;\nmede v na janela de S2',P)
st(118,40,'RETORNO','corrige I_set; espera\no projétil voltar a S1',B)
st(34,4,'PAUSA','motivo na tela;\nvolta sozinho',O)
st(100,4,'FALHA','driver bloqueado;\nexige reconhecimento',RED)
def ar(p,q,t='',tx=None,ty=None,c=INK,rad=0.0):
    a.annotate('',xy=q,xytext=p,arrowprops=dict(arrowstyle='-|>',color=c,lw=1.6,connectionstyle=f'arc3,rad={rad}'))
    if t: a.text(tx,ty,t,fontsize=9.5,color=c,ha='center',va='center',bbox=dict(fc='white',ec='none',pad=0.5))
ar((32,47),(62,47),'tudo liberado',47,51)
ar((88,47),(118,47),'impacto medido',103,51)
ar((131,54),(19,54),'projétil de volta e período 1/f decorrido',75,58.5,G)
ar((14,40),(40,18),'interlock falhou',17,28,O)
ar((48,18),(24,40),'liberado de novo',44,29,O)
ar((75,40),(108,18),'não partiu ou\nsem impacto',96,31,RED)
ar((131,40),(122,18),'não voltou\nem 120 ms',138,28,RED)
f.savefig('/home/claude/mcu/figs/estados.png',facecolor='white',bbox_inches='tight',pad_inches=0.1); plt.close(f)

# ===================== como a simulação funciona
f,a=plt.subplots(figsize=(15,5.6)); a.axis('off'); a.set_xlim(0,150); a.set_ylim(0,56)
box(a,2,8,40,42,'Firmware (o mesmo código)','eswt_fw.py + calib.py\n\nfrom machine import Pin, PWM, ADC\nimport time\n\nConsole().passo()\n→ disparo(), corrige(),\n   liberado()',P,fc="#F4F0F8")
box(a,55,8,40,42,'Substitutos do hardware','mocks.py\n\nPin.value() → lê ou escreve\n  na planta\nPWM.duty_u16() → I_set\nADC.read_u16() → V_bus, NTC\ntime.ticks_us() → relógio\n  virtual (+1,5 a 4 µs/chamada)',O,fc="#FDF3E8")
box(a,108,8,40,42,'Planta física','planta.py (modelo do sim6)\n\nLM311 com histerese\nmeia-ponte e capacitor\nL(x), força, mola, impacto\nsensores ópticos, HX711\ntérmica da bobina\npasso de 1 µs',G,fc="#EEF6F1")
for x in (42,95):
    a.annotate('',xy=(x+13,29),xytext=(x,29),arrowprops=dict(arrowstyle='<->',color=INK,lw=1.8))
f.savefig('/home/claude/mcu/figs/cosim.png',facecolor='white',bbox_inches='tight',pad_inches=0.1); plt.close(f)
print('ok')
