import schemdraw, schemdraw.elements as elm
schemdraw.config(fontsize=11, lw=1.3)
TEAL='#1C7293'; RED='#B23A48'

# ===== Circuito magnético =====
d=schemdraw.Drawing(show=False)
H=5
d.add(elm.SourceV().at((0,0)).up(H))
d.add(elm.Label().at((-1.3,H/2)).label('$\\mathcal{F}=N\\,i$',fontsize=12))
d.add(elm.Line().at((0,H)).right(2)); d.add(elm.Dot().at((2,H)))
d.add(elm.ResistorIEC().at((2,H)).down(H)); d.add(elm.Label().at((2.75,H/2)).label('$\\mathcal{R}_\\sigma$',fontsize=12))
d.add(elm.Dot().at((2,0)))
d.add(elm.Line().at((2,H)).right(0.6))
d.add(elm.ResistorVarIEC().right(2.4).label('$\\mathcal{R}_{g1}(x)$',ofst=0.35))
d.add(elm.ResistorVarIEC().right(2.4).label('$\\mathcal{R}_{p}(\\phi)$',ofst=0.35))
d.add(elm.ResistorVarIEC().right(2.4).label('$\\mathcal{R}_{g2}(x)$',ofst=0.35))
d.add(elm.Line().right(0.6))
d.add(elm.ResistorIEC().down(H)); d.add(elm.Label().at((11.15,H/2)).label('$\\mathcal{R}_{y}$',fontsize=12))
d.add(elm.Line().left(10.4))
d.add(elm.Label().at((10.9,H-0.9)).label('$\\phi_m\\downarrow$',fontsize=12))
d.add(elm.Label().at((1.4,H-0.9)).label('$\\phi_\\sigma\\downarrow$',fontsize=12))
d.add(elm.Label().at((6.8,H-2.2)).label('$\\mathcal{R}_{eq}(x)=\\mathcal{R}_\\sigma\\,\\|\\,(\\mathcal{R}_{g1}+\\mathcal{R}_p+\\mathcal{R}_{g2}+\\mathcal{R}_y)$',fontsize=12))
d.add(elm.Label().at((6.8,H-3.3)).label('$L(x)=N^2/\\mathcal{R}_{eq}(x)$',fontsize=12))
d.save('fig/c03_magnetico.png',dpi=170)

# ===== Equivalente elétrico da bobina =====
d=schemdraw.Drawing(show=False)
d.add(elm.Dot(open=True).at((0,2)).label('A',loc='left'))
d.add(elm.Resistor().at((0,2)).right(2.2).label('$R_{bob}$'))
d.add(elm.Inductor2(loops=2).right(2.2).label('$L_\\sigma$'))
d.add(elm.Dot()); n1=d.here
d.add(elm.Line().at(n1).up(1.1)); d.add(elm.Inductor2(loops=3).right(2.6).label('$L_m(x)$')); d.add(elm.Line().down(1.1))
d.add(elm.Line().at(n1).down(1.1)); d.add(elm.Resistor().right(2.6).label('$R_{Fe}$ (Foucault)',loc='bottom')); d.add(elm.Line().up(1.1))
d.add(elm.Dot()); 
d.add(elm.SourceControlledV().right(1.6).reverse().label('$e_{mov}$'))
d.add(elm.Dot(open=True).label('B',loc='right'))
d.add(elm.Label().at((6.1,4.1)).label('$L(x)=L_\\sigma+L_m(x)$,   $e_{mov}=i\\,\\frac{dL}{dx}\\,\\dot x$',fontsize=11))
d.save('fig/c04_bobina_equiv.png',dpi=170)

# ===== Mecânico, analogia de mobilidade: (a) aceleração =====
d=schemdraw.Drawing(show=False)
d.add(elm.Line().at((0,0)).right(12))
d.add(elm.Ground().at((6,0)))
d.add(elm.SourceControlledI().at((0,0)).up(4).label('$F_{mag}=\\frac{1}{2}i^2\\frac{dL}{dx}$',loc='left'))
d.add(elm.Line().at((0,4)).right(12)); d.add(elm.Dot().at((6,4)).label('$v=\\dot x$',loc='top'))
d.add(elm.Dot().at((3,4))); d.add(elm.Capacitor().at((3,4)).down(4).label('$m$',loc='bottom')); d.add(elm.Dot().at((3,0)))
d.add(elm.Dot().at((6,4))); d.add(elm.Resistor().at((6,4)).down(4).label('$1/c_{ar}$\n(respiros)',loc='bottom'))
d.add(elm.Dot().at((9,4))); d.add(elm.SourceI().at((9,4)).down(4).label('$F_{at}\\,\\mathrm{sgn}(v)$',loc='bottom'))
d.add(elm.SourceI().at((12,4)).down(4).label('$mg\\sin\\theta$',loc='bottom'))
d.save('fig/c05a_mec_aceleracao.png',dpi=170)

# ===== (b) regime A: linhas de transmissão =====
d=schemdraw.Drawing(show=False)
Y=4
d.add(elm.Dot(open=True).at((0,Y)))
d.add(elm.Label().at((-0.9,Y+0.55)).label('aberto\n($F=0$)',fontsize=10))
cp=d.add(elm.Coax(length=4,radius=0.35).at((0,Y)).right())
d.add(elm.Label().at((2.0,Y+1.0)).label('projétil: $1/\\mathcal{Z}_p$, atraso $L_p/c$',fontsize=10))
d.add(elm.Line().at(cp.shieldstart).down(0.9)); d.add(elm.Ground())
d.add(elm.Label().at((2.9,Y-1.7)).label('condição inicial: tensão $v$\n(velocidade de impacto)',fontsize=10,color=RED))
d.add(elm.Diode().at(cp.end).right(2.0))
d.add(elm.Label().at((cp.end[0]+1.0,Y+0.8)).label('contato unilateral',fontsize=10))
d.add(elm.Dot()); nr=d.here
d.add(elm.Line().right(1.2))
ct=d.add(elm.Coax(length=5,radius=0.35).right())
d.add(elm.Label().at((ct.center[0],Y+1.0)).label('transmissor: $1/\\mathcal{Z}_t$, atraso $L_t/c$',fontsize=10))
d.add(elm.Line().at(ct.shieldstart).down(0.9)); d.add(elm.Ground())
# fixação
d.add(elm.Line().at(nr).down(1.2)); fx=d.here
d.add(elm.Line().at(fx).left(0.8)); d.add(elm.Inductor2(loops=2).down(1.8)); d.add(elm.Ground())
d.add(elm.Label().at((fx[0]-1.6,fx[1]-0.9)).label('$1/k_{fix}$',fontsize=10))
d.add(elm.Line().at(fx).right(0.8)); d.add(elm.Resistor().down(1.8)); d.add(elm.Ground())
d.add(elm.Label().at((fx[0]+1.55,fx[1]-0.9)).label('$1/c_{fix}$',fontsize=10))
# face e tecido
d.add(elm.Line().at(ct.end).right(0.8)); face=d.here; d.add(elm.Dot())
d.add(elm.Label().at((face[0],Y+0.6)).label('face',fontsize=10))
d.add(elm.Line().at(face).right(1.2)); t1=d.here
d.add(elm.Resistor().at(t1).down(3.2))
d.add(elm.Label().at((t1[0]+1.1,t1[1]-1.6)).label('$\\dfrac{1}{Z_2A}$',fontsize=12))
d.add(elm.Line().at(t1).right(2.6)); t2=d.here
d.add(elm.Resistor().at(t2).down(3.2))
d.add(elm.Label().at((t2[0]+1.0,t2[1]-1.6)).label('$\\dfrac{1}{R_{rad}}$',fontsize=12))
d.add(elm.Line().at(t2).right(1.9)); t3=d.here
d.add(elm.Capacitor().at(t3).down(3.2))
d.add(elm.Label().at((t3[0]+0.95,t3[1]-1.6)).label('$m_{rad}$',fontsize=11))
d.add(elm.Line().at((t1[0],t1[1]-3.2)).to((t3[0],t3[1]-3.2))); d.add(elm.Ground().at((t2[0]+1.0,t2[1]-3.2)))
d.add(elm.Label().at((t1[0]+0.5,Y+1.0)).label('(a) onda plana',fontsize=10,color=TEAL))
d.add(elm.Label().at((t2[0]+1.0,Y+1.0)).label('(b) pistão, $ka\\ll1$',fontsize=10,color=TEAL))
d.save('fig/c05b_mec_regimeA.png',dpi=170)

# ===== (c) regime B =====
d=schemdraw.Drawing(show=False)
d.add(elm.Line().at((0,0)).right(13)); d.add(elm.Ground().at((4,0)))
d.add(elm.Capacitor().at((0,3)).down(3).label('$m$\n$v(0)=v$',loc='left'))
d.add(elm.Line().at((0,3)).right(0.6))
d.add(elm.Diode().right(1.6).label('contato',loc='top'))
d.add(elm.Inductor2(loops=3).right(2.6).label('$1/k$ (tampão)',ofst=0.45))
d.add(elm.Dot()); n=d.here
d.add(elm.Line().right(8.6))
x=n[0]
d.add(elm.Capacitor().at((x,3)).down(3).label('$M_t$',loc='bottom')); d.add(elm.Dot().at((x,0)))
d.add(elm.Dot().at((x+2.4,3))); d.add(elm.Inductor2(loops=2).at((x+2.4,3)).down(3).label('$1/k_{fix}$',loc='bottom')); d.add(elm.Dot().at((x+2.4,0)))
d.add(elm.Dot().at((x+4.8,3))); d.add(elm.Resistor().at((x+4.8,3)).down(3).label('$1/c_{fix}$',loc='bottom')); d.add(elm.Dot().at((x+4.8,0)))
d.add(elm.Resistor().at((x+7.2,3)).down(3).label('$1/R_{rad}$\n$\\approx$ aberto ($ka\\ll1$)',loc='bottom'))
d.add(elm.Label().at((x+0.9,3.6)).label('$V_t=\\dot x_t$',fontsize=11))
d.save('fig/c05c_mec_regimeB.png',dpi=170)

# ===== (d) retorno =====
d=schemdraw.Drawing(show=False)
d.add(elm.Line().at((0,0)).right(9)); d.add(elm.Ground().at((4.5,0)))
d.add(elm.SourceControlledI().at((0,4)).down(4).label('$F_{ret}$',loc='left'))
d.add(elm.Line().at((0,4)).right(9)); d.add(elm.Dot().at((4.5,4)).label('$v=\\dot x$',loc='top'))
d.add(elm.Dot().at((3,4))); d.add(elm.Capacitor().at((3,4)).down(4).label('$m$',loc='bottom')); d.add(elm.Dot().at((3,0)))
d.add(elm.Dot().at((6,4))); d.add(elm.SourceI().at((6,4)).down(4).label('$F_{at}\\,\\mathrm{sgn}(v)$',loc='bottom')); d.add(elm.Dot().at((6,0)))
d.add(elm.SourceI().at((9,4)).down(4).label('$mg\\sin\\theta$',loc='bottom'))
d.save('fig/c05d_mec_retorno.png',dpi=170)

# ===== Térmico (Cauer) =====
d=schemdraw.Drawing(show=False)
d.add(elm.Line().at((0,0)).right(13)); d.add(elm.Ground().at((6,0))); d.add(elm.Label().at((6,-1.0)).label('referência: $T_{amb}$',fontsize=10))
d.add(elm.SourceI().at((0,0)).up(4).label('$P_{bob}(t)$',loc='left'))
d.add(elm.Line().at((0,4)).right(2.5)); d.add(elm.Dot().label('$T_{bob}$ (NTC)',loc='top'))
d.add(elm.Capacitor().at((2.5,4)).down(4).label('$C_{th,bob}$',loc='bottom')); d.add(elm.Dot().at((2.5,0)))
d.add(elm.Resistor().at((2.5,4)).right(3.2).label('$R_{bob\\to carc}$'))
d.add(elm.Dot().label('$T_{carc}$',loc='top')); n=d.here
d.add(elm.Capacitor().at(n).down(4).label('$C_{th,carc}$',loc='bottom')); d.add(elm.Dot().at((n[0],0)))
d.add(elm.Line().at(n).right(2.5)); d.add(elm.Dot()); r=d.here
d.add(elm.Resistor().at(r).down(4).label('$R_{conv}$',loc='bottom'))
d.add(elm.Line().at(r).right(2.5))
d.add(elm.Switch().down(1.8)); d.add(elm.Label().at((11.9,3.1)).label('ventilador',fontsize=10))
d.add(elm.Resistor().down(2.2)); d.add(elm.Label().at((11.5,1.1)).label('$R_{forç}$',fontsize=11))
d.save('fig/c06_termico.png',dpi=170)
print('ok')
