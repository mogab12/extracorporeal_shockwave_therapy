import matplotlib; matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch, Rectangle
INK="#16202B"; MUTED="#5B6672"; B="#0A7BA8"; O="#C8680A"; P="#6A4C93"; G="#2E7D5B"; RED="#A8323E"; GR="#9AA4AE"
plt.rcParams.update({"font.family":"DejaVu Sans","font.size":11,"savefig.dpi":200})
L = ['GP0','GP1','GND','GP2','GP3','GP4','GP5','GND','GP6','GP7','GP8','GP9','GND','GP10','GP11','GP12','GP13','GND','GP14','GP15']
R = ['VBUS','VSYS','GND','3V3_EN','3V3','ADC_VREF','GP28','AGND','GP27','GP26','RUN','GP22','GND','GP21','GP20','GP19','GP18','GND','GP17','GP16']
USO = {'GP0':('UART TX: registro para o PC',MUTED),'GP1':('UART RX',MUTED),
 'GP2':('SD do IR2110 (1 = desliga S1 e S2)',P),'GP3':('LIN do IR2110 → S2',P),
 'GP4':('HX711 DOUT (célula de carga)',G),'GP5':('HX711 SCK',G),'GP6':('buzzer (alerta sonoro)',MUTED),
 'GP7':('relé K1 (barramento ligado)',RED),'GP8':('ventilador (via MOSFET)',MUTED),'GP9':('botão do encoder',MUTED),
 'GP10':('sensor óptico traseiro S1',B),'GP11':('sensor óptico dianteiro S2',B),'GP12':('pedal de disparo',O),
 'GP13':('estado da emergência',RED),'GP14':('parada do paciente',O),'GP15':('PWM → referência I_set do LM311',P),
 'VSYS':('5 V do conversor buck',RED),'GP28':('ADC2: corrente no shunt',B),'GP27':('ADC1: NTC da bobina',B),'GP26':('ADC0: tensão do barramento',B),
 'GP22':('encoder B',MUTED),'GP21':('encoder A',MUTED),'GP20':('TFT RST',MUTED),'GP19':('SPI0 MOSI → TFT',MUTED),'GP18':('SPI0 SCK → TFT',MUTED),
 'GP17':('TFT CS',MUTED),'GP16':('TFT DC',MUTED)}
f,a=plt.subplots(figsize=(15,9.2)); a.axis('off'); a.set_xlim(-11,11); a.set_ylim(-0.8,21.2)
a.add_patch(FancyBboxPatch((-2.2,0),4.4,20.6,boxstyle="round,pad=0,rounding_size=0.4",fc="#2E7D5B",ec=INK,lw=1.5))
a.add_patch(Rectangle((-0.9,8.6),1.8,1.8,fc="#1E2A38",ec=INK)); a.text(0,9.5,"RP2040",color="white",ha="center",va="center",fontsize=10,weight="bold")
a.add_patch(Rectangle((-0.6,20.0),1.2,0.9,fc="#C9CED3",ec=INK)); a.text(0,20.45,"USB",ha="center",va="center",fontsize=8)
a.text(0,1.0,"Raspberry\nPi Pico",color="white",ha="center",va="center",fontsize=11,weight="bold")
for k,(l,r) in enumerate(zip(L,R)):
    y=19.6-k*0.98
    for side,name,x in (('L',l,-2.2),('R',r,2.2)):
        col = "#C9A227" if name not in ('GND','AGND') else "#55606B"
        a.add_patch(Rectangle((x-0.18,y-0.18),0.36,0.36,fc=col,ec=INK,lw=0.6))
        num = k+1 if side=='L' else 40-k
        a.text(x+(0.45 if side=='L' else -0.45),y,f"{name}",ha='left' if side=='L' else 'right',va='center',fontsize=8.5,color="white")
        a.text(x+(-0.35 if side=='L' else 0.35),y,str(num),ha='right' if side=='L' else 'left',va='center',fontsize=7.5,color=MUTED)
        if name in USO:
            txt,c=USO[name]
            x2 = -3.4 if side=='L' else 3.4
            a.plot([x+(-0.75 if side=='L' else 0.75),x2],[y,y],color=c,lw=1.6)
            a.text(x2+(-0.15 if side=='L' else 0.15),y,txt,ha='right' if side=='L' else 'left',va='center',fontsize=10.5,color=c)
from matplotlib.lines import Line2D
leg=[Line2D([0],[0],color=c,lw=3,label=l) for l,c in (("potência e acionamento",P),("sensores da peça de mão",B),("comandos humanos",O),("segurança",RED),("célula de carga",G),("interface e serviço",MUTED))]
a.legend(handles=leg,loc="lower center",ncol=6,frameon=False,bbox_to_anchor=(0.5,-0.04),fontsize=10.5)
f.savefig('/home/claude/mcu/figs/pinout.png',facecolor='white',bbox_inches='tight',pad_inches=0.1)
