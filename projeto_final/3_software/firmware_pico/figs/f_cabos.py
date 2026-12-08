import matplotlib; matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch
INK="#16202B"; MUTED="#5B6672"; B="#0A7BA8"; O="#C8680A"; P="#6A4C93"; G="#2E7D5B"; RED="#A8323E"
C24="#C0392B"; C12="#D68910"; C5="#9A7D0A"
plt.rcParams.update({"font.family":"DejaVu Sans","font.size":11,"savefig.dpi":200})

def setup(w,h,xl,yl):
    f,a=plt.subplots(figsize=(w,h)); a.axis('off'); a.set_xlim(0,xl); a.set_ylim(0,yl); return f,a
def box(a,x,y,w,h,t,sub='',fc="#EEF3F7",ec=INK,fs=12):
    a.add_patch(FancyBboxPatch((x,y),w,h,boxstyle="round,pad=0,rounding_size=1.0",fc=fc,ec=ec,lw=1.4,zorder=3))
    if sub:
        a.text(x+w/2,y+h-2.2,t,ha='center',va='top',fontsize=fs,weight='bold',color=INK,zorder=4)
        a.text(x+w/2,y+h-5.6,sub,ha='center',va='top',fontsize=fs-2,color=MUTED,zorder=4,linespacing=1.3)
    else:
        a.text(x+w/2,y+h/2,t,ha='center',va='center',fontsize=fs,weight='bold',color=INK,zorder=4)
def wire(a,pts,c,lab=None,pos=None,ha='center',lw=2.2,ls='-',va='bottom'):
    a.plot([p[0] for p in pts],[p[1] for p in pts],color=c,lw=lw,ls=ls,zorder=2,solid_capstyle='round')
    if lab: a.text(pos[0],pos[1],lab,fontsize=10,color=c,ha=ha,va=va,zorder=5,bbox=dict(fc='white',ec='none',pad=0.6))

# =============================== ligações de sinal
f,a=setup(16,9.4,170,94)
box(a,62,18,30,56,'Raspberry Pi Pico','RP2040 · 3,3 V',fc="#E3F0E8",fs=13)
# esquerda: humanos e interface
L=[(66,'Emergência','2º contato do cogumelo',RED,'GP13'),(53,'Pedal de disparo','NA, pull-up interno',O,'GP12'),
   (40,'Botão do paciente','cabo de 2 m',O,'GP14'),(25,'TFT 1,8" + encoder','SPI0 + 3 entradas',MUTED,'GP16–22 · GP9'),(10,'PC (serviço)','registro da sessão',MUTED,'GP0/GP1 UART')]
for y,t,s,c,g in L:
    box(a,4,y,28,10,t,s)
    yy=y+5 if y>=18 else y+5
    if y>=18: wire(a,[(32,yy),(62,yy)],c,g,(47,yy+0.5))
    else: wire(a,[(32,yy),(77,yy),(77,18)],c,g,(50,yy+0.5))
# direita: cadeia de acionamento
box(a,108,64,42,11,'LM311 + filtro RC','ref. = 0,16 × PWM; histerese ±0,5 A')
box(a,108,46,42,11,'IR2110','SD, LIN do Pico; HIN do LM311')
box(a,108,30,42,10,'Relé K1','energizado = barramento ligado')
box(a,108,14,42,11,'Divisores ADC','V_bus 120k/15k · NTC 10k · shunt')
wire(a,[(92,69.5),(108,69.5)],P,'GP15 PWM',(100,70))
wire(a,[(92,53),(108,53)],P,'GP2 SD',(100,53.5)); wire(a,[(92,49),(108,49)],P,'GP3 LIN',(100,49.5))
wire(a,[(129,64),(129,57)],P,'HIN',(130.5,60.5),ha='left',va='center')
wire(a,[(92,35),(108,35)],RED,'GP7',(100,35.5))
wire(a,[(92,22),(108,22)],B,'GP26/27/28 ADC',(100,22.5))
# conector de sinais da peça de mão
box(a,108,0.5,42,10,'Conector GX16 8 vias','→ peça de mão')
wire(a,[(85,18),(85,5.5),(108,5.5)],B,'S1, S2, HX711',(96,6))
box(a,108,80,42,11,'Meia-ponte S1/S2','→ bobina')
wire(a,[(150,51.5),(156,51.5),(156,85.5),(150,85.5)],P,'gates',(157,68),ha='left',va='center')
f.savefig('/home/claude/mcu/figs/ligacoes.png',facecolor='white',bbox_inches='tight',pad_inches=0.1)

# =============================== alimentação
f,a=setup(16,7.2,160,72)
box(a,2,50,22,12,'Tomada','127/220 V~')
box(a,32,50,24,12,'Entrada CA','chave + fusível')
box(a,64,50,26,12,'Fonte médica','MPM-30-24 · 2×MOPP')
box(a,100,50,26,12,'Barramento 24 V','C_bus 2 × 4700 µF')
box(a,134,50,24,12,'Meia-ponte','→ bobina (Mike 4 vias)')
box(a,64,26,26,12,'Buck 24 → 5 V','MP1584 (≈ 3 A)')
box(a,100,26,26,12,'LM7812','24 → 12 V')
box(a,64,2,26,12,'Pico (VSYS)','3V3: sensores, HX711')
box(a,100,2,26,12,'Relé K1','bobina 5 V')
box(a,134,26,24,12,'IR2110 VCC','12 V')
box(a,134,2,24,12,'Ventilador','12 V, via MOSFET')
box(a,2,14,40,16,'Emergência (cogumelo)','contato NF em série com\n12 V do driver e bobina de K1;\n2º contato → GP13',fc="#F8E9EA",ec=RED)
wire(a,[(24,56),(32,56)],C24); wire(a,[(56,56),(64,56)],C24); wire(a,[(90,56),(100,56)],C24,'24 V',(95,56.5)); wire(a,[(126,56),(134,56)],C24)
wire(a,[(113,50),(113,44),(77,44),(77,38)],C24); wire(a,[(113,44),(113,38)],C24)
wire(a,[(77,26),(77,14)],C5,'5 V',(78,20),ha='left',va='center'); wire(a,[(77,20),(108,20),(108,14)],C5)
wire(a,[(126,32),(134,32)],C12); wire(a,[(126,29),(130,29),(130,8),(134,8)],C12)
for (x,y) in ((131.5,32),(108,17)):
    a.plot([x-1.2,x+1.2],[y-1.2,y+1.2],color=RED,lw=2.5,zorder=6); a.plot([x-1.2,x+1.2],[y+1.2,y-1.2],color=RED,lw=2.5,zorder=6)
    a.text(x,y+1.8,'NF emerg.',fontsize=9,color=RED,ha='center',va='bottom',zorder=6,bbox=dict(fc='white',ec='none',pad=0.5))
f.savefig('/home/claude/mcu/figs/alimentacao.png',facecolor='white',bbox_inches='tight',pad_inches=0.1)
print('ok')
