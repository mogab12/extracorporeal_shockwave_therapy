import json, matplotlib
matplotlib.use("Agg"); import matplotlib.pyplot as plt
INK="#16202B"; MUTED="#5B6672"; GRID="#E4E1DA"; B="#0A7BA8"; O="#C8680A"; RED="#A8323E"
plt.rcParams.update({"font.family":"DejaVu Sans","font.size":12,"axes.edgecolor":MUTED,"axes.labelcolor":INK,"xtick.color":MUTED,"ytick.color":MUTED,
 "axes.spines.top":False,"axes.spines.right":False,"axes.grid":True,"grid.color":GRID,"axes.axisbelow":True,"savefig.dpi":200})
S='/home/claude/mcu/sim/'
f,(a,b)=plt.subplots(1,2,figsize=(13,4.8))
for k,c,lab in ((0,B,'ventilador funcionando'),(1,RED,'ventilador quebrado')):
    r=json.load(open(S+f'term_{k}.json'))['reg']
    t=[x[0] for x in r]; T=[x[1] for x in r]; fq=[x[3] for x in r]; n=[x[2] for x in r]
    a.plot(t,T,color=c,lw=2,label=lab); b.plot(t,fq,color=c,lw=2,label=lab)
    print(k,'T final',T[-1],'max',max(T),'f final',fq[-1],'n',n[-1])
a.axhline(55,color=O,ls='--',lw=1.2); a.text(5,55.6,'início da limitação, 55 °C',fontsize=10,color=O)
a.axhline(65,color=RED,ls=':',lw=1.2); a.text(5,65.6,'parada, 65 °C',fontsize=10,color=RED)
a.set_title('(a) temperatura do enrolamento (NTC)',loc='left',fontsize=12,color=INK); a.set_xlabel('tempo de sessão (s)'); a.set_ylabel('°C'); a.set_ylim(20,70)
b.set_title('(b) frequência liberada pelo firmware',loc='left',fontsize=12,color=INK); b.set_xlabel('tempo de sessão (s)'); b.set_ylabel('Hz'); b.set_ylim(0,18)
b.legend(frameon=False,loc='lower left',fontsize=10.5)
f.tight_layout(w_pad=3); f.savefig('/home/claude/mcu/figs/resE.png',facecolor='white')
