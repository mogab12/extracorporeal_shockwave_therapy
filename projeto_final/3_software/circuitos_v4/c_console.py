import schemdraw, schemdraw.elements as elm
from schemdraw import flow
schemdraw.config(fontsize=11, lw=1.3)
TEAL='#1C7293'
# =============== (a) alimentação e armazenamento ===============
d=schemdraw.Drawing(show=False)
Y=4
src=d.add(elm.SourceSin().at((0,0)).up(Y).label('Rede\n127/220 V~',loc='left',ofst=(0,0.4)))
d.add(elm.FuseIEC().at((0,Y)).right(1.6).label('F1'))
emi=d.add(flow.Box(w=1.7,h=Y+0.8).anchor('NW').at((1.6,Y+0.4)).label('Filtro\nEMI'))
d.add(elm.Line().at((0,0)).right(1.6))
d.add(elm.Line().at((3.3,Y)).right(0.8))
d.add(elm.Line().at((3.3,0)).right(0.8)); d.add(elm.Line().at((3.3,0)).up(0.1).color('white'))
rec=d.add(flow.Box(w=1.9,h=Y+0.8).anchor('NW').at((4.1,Y+0.4)).label('Ponte\nretificadora'))
d.add(elm.Line().at((6.0,Y)).right(1.2)); d.add(elm.Dot())
cin=d.add(elm.Capacitor(polar=True).at((7.2,Y)).down(Y).label('$C_{in}$',loc='bottom'))
d.add(elm.Line().at((0,0)).right(0.01))
d.add(elm.Line().at((6.0,0)).right(4.2))
d.add(elm.Line().at((7.2,Y)).right(1.0))
chg=d.add(flow.Box(w=3.2,h=2.4).anchor('W').at((8.2,Y-0.8)).label('Carregador CC-CC\nmodo corrente\n$I_{carga}$ + enable'))
d.add(elm.Line().at((9.8,Y-2.0)).down(Y-2.0))
d.add(elm.Line().at((11.4,Y)).right(0.6))
db=d.add(elm.Diode().at((12.0,Y)).right(1.6).label('$D_b$ (bloqueio)'))
d.add(elm.Line().at((13.6,Y)).right(8.0)); d.add(elm.Dot(open=True).at((21.6,Y)).label('+$V_{bus}$ → meia-ponte',loc='right'))
d.add(elm.Line().at((9.8,0)).right(11.8)); d.add(elm.Dot(open=True).at((21.6,0)).label('0 V → meia-ponte',loc='right'))
d.add(elm.Ground().at((13.2,0)))
x=14.6
d.add(elm.Dot().at((x,Y))); d.add(elm.Capacitor(polar=True).at((x,Y)).down(Y).label('$C_{bus}$',loc='bottom')); d.add(elm.Dot().at((x,0)))
x=16.4
d.add(elm.Dot().at((x,Y))); d.add(elm.Resistor().at((x,Y)).down(Y).label('$R_{bleed}$',loc='bottom')); d.add(elm.Dot().at((x,0)))
x=18.2
d.add(elm.Dot().at((x,Y))); d.add(elm.Switch().at((x,Y)).down(Y/2).label('K1',loc='bottom'))
d.add(elm.Resistor().at((x,Y/2)).down(Y/2).label('$R_{desc}$',loc='bottom')); d.add(elm.Dot().at((x,0)))
x=20.0
d.add(elm.Dot().at((x,Y))); d.add(elm.Resistor().at((x,Y)).down(Y/2).label('$R_{d1}$',loc='bottom'))
d.add(elm.Dot().at((x,Y/2))); d.add(elm.Resistor().at((x,Y/2)).down(Y/2).label('$R_{d2}$',loc='bottom')); d.add(elm.Dot().at((x,0)))
d.add(elm.Line().at((x,Y/2)).right(0.9).label('$v_{bus}$→ADC',loc='right'))
d.save('fig/c01a_alimentacao.png',dpi=170)

# =============== (b) meia-ponte assimétrica + bobina ===============
def half_bridge(d, show_labels=True):
    T=8.0
    d.add(elm.Dot(open=True).at((0,T)).label('+$V_{bus}$',loc='left'))
    d.add(elm.Line().at((0,T)).right(10))
    d.add(elm.Dot(open=True).at((0,0)).label('0 V',loc='left'))
    d.add(elm.Line().at((0,0)).right(10)); d.add(elm.Ground().at((5,0)))
    s1=d.add(elm.IgbtN().theta(0).anchor('collector').at((3,T)).label('$S_1$',loc='left'))
    d.add(elm.Line().at(s1.emitter).toy(5.0)); d.add(elm.Dot().at((3,5.0)).label('A',loc='left'))
    d.add(elm.Diode().at((3,0)).up(5.0)); d.add(elm.Label().at((2.45,2.4)).label('$D_2$'))
    d.add(elm.Diode().at((9,5.0)).up(T-5.0)); d.add(elm.Label().at((9.55,6.8)).label('$D_1$'))
    d.add(elm.Dot().at((9,5.0)).label('B',loc='right'))
    s2=d.add(elm.IgbtN().theta(0).anchor('collector').at((9,5.0)).label('$S_2$',loc='left'))
    d.add(elm.Line().at(s2.emitter).down(0.2))
    rsh=d.add(elm.Resistor().down(s2.emitter[1]-0.2)); d.add(elm.Label().at((9.6,1.7)).label('$R_{sh}$'))
    d.add(elm.Dot().at((s2.emitter[0],s2.emitter[1]-0.2))); d.add(elm.Line().at((s2.emitter[0],s2.emitter[1]-0.2)).right(1.6).label('$v_{sh}\\propto i$ → ADC',loc='right'))
    # bobina
    d.add(elm.Line().at((3,5.0)).right(0.4))
    rb=d.add(elm.Resistor().right(1.3).label('$R_{bob}$'))
    lx=d.add(elm.Inductor2(loops=3).right(1.5).label('$L(x)$'))
    em=d.add(elm.SourceControlledV().right(1.2).reverse().label('$e_{mov}$'))
    d.add(elm.Line().to((9,5.0)))
    d.add(elm.EncircleBox([rb,lx,em],padx=0.3,pady=0.7).linestyle('--').linewidth(1).color(TEAL))
    d.add(elm.Label().at((6.0,3.95)).label('peça de mão (cabo)',color=TEAL,fontsize=10))
    d.add(elm.Label().at((6.0,7.05)).label('$e_{mov}=i\\,\\dfrac{dL}{dx}\\,\\dot{x}$',fontsize=10.5))
    d.add(elm.Label().at((3.25,5.45)).label('$i\\rightarrow$',fontsize=10))
    return s1,s2
d=schemdraw.Drawing(show=False); half_bridge(d); d.save('fig/c01b_meiaponte.png',dpi=170)
print('ok')
