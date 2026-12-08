import json, numpy as np, matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import Rectangle
INK="#16202B"; MUTED="#5B6672"; GRID="#E4E1DA"
C_REF="#6A4C93"; C_OTM="#0A7BA8"; C_ECO="#C8680A"
GOOD="#2E7D5B"; WARN="#B8660F"; BAD="#A8323E"
plt.rcParams.update({"font.family":"DejaVu Sans","font.size":15,"axes.edgecolor":MUTED,"axes.labelcolor":INK,
  "xtick.color":MUTED,"ytick.color":MUTED,"axes.spines.top":False,"axes.spines.right":False,"axes.grid":True,
  "grid.color":GRID,"grid.linewidth":1,"axes.axisbelow":True,"savefig.dpi":110})
def save(f,n): f.savefig(f"fig/{n}.png",facecolor="white",bbox_inches="tight",pad_inches=0.15); plt.close(f)

# F1 waterfall
st=json.load(open("waterfall.json"))
f,ax=plt.subplots(figsize=(10.5,5.2)); ax.grid(axis="x",visible=False)
prev=0
for i,(lab,v) in enumerate(st):
    if i==0: ax.bar(i,v,width=0.62,color="#9AA4AE"); y=v
    else:
        d=v-prev; ax.bar(i,d,bottom=prev,width=0.62,color=C_ECO if d>0 else GOOD)
    ax.text(i,v+0.03,f"{v:.2f} J",ha="center",fontsize=14,color=INK,weight="bold")
    if i>0: ax.text(i,prev+(v-prev)/2,f"+{(v-prev):.2f}",ha="center",va="center",fontsize=12,color="white",weight="bold") if (v-prev)>0.06 else None
    prev=v
ax.set_xticks(range(len(st))); ax.set_xticklabels(["modelo v5\n(ideal)","+ mola\nk = 6 N/m","+ fio\nAWG 18 real","+ cabo, MOSFET\ne shunt","+ barramento\n24 V"],fontsize=13)
ax.set_ylabel("energia do barramento por disparo (J)"); ax.set_ylim(0,1.5)
save(f,"waterfall")

# F2 V sweep (2 painéis)
vs=json.load(open("vsweep.json")); V=[r[0] for r in vs]
f,(a,b)=plt.subplots(1,2,figsize=(11,4.6))
a.plot(V,[r[1] for r in vs],color=C_OTM,lw=2,marker="o",ms=8); a.set_ylim(0,1.6)
a.set_title("energia por disparo na dose nominal",fontsize=15,color=INK,loc="left"); a.set_xlabel("tensão do barramento (V)"); a.set_ylabel("J")
b.plot(V,[r[4] for r in vs],color=C_OTM,lw=2,marker="o",ms=8); b.set_ylim(0,0.85)
b.axhline(0.30,color=MUTED,ls="--",lw=1.5); b.text(59,0.32,"máx. da literatura (0,30)",ha="right",fontsize=13,color=MUTED)
b.set_title("dose máxima (I_set = 20 A), face Ø12",fontsize=15,color=INK,loc="left"); b.set_xlabel("tensão do barramento (V)"); b.set_ylabel("EFD (mJ/mm²)")
for ax in (a,b):
    for x,l in ((24,"24 V"),(56,"56 V")): ax.axvline(x,color=GRID,lw=6,zorder=0)
b.annotate("24 V: 0,65",xy=(24,vs[1][4]),xytext=(28,0.5),fontsize=13,color=INK,arrowprops=dict(arrowstyle="-",color=MUTED))
b.annotate("56 V: 0,74",xy=(56,vs[6][4]),xytext=(44,0.56),fontsize=13,color=INK,arrowprops=dict(arrowstyle="-",color=MUTED))
a.annotate("1,29 J",xy=(24,vs[1][1]),xytext=(28,0.85),fontsize=13,color=INK,arrowprops=dict(arrowstyle="-",color=MUTED))
a.annotate("1,28 J",xy=(56,vs[6][1]),xytext=(46,0.85),fontsize=13,color=INK,arrowprops=dict(arrowstyle="-",color=MUTED))
f.tight_layout(w_pad=3); save(f,"vsweep")

# F3 custo por configuração
T=json.load(open("bom_totals.json")); cfgs=["REF","OTM","ECO"]; names=["Referência","Otimizada","Econômica"]
f,ax=plt.subplots(figsize=(8.6,4.6)); ax.grid(axis="y",visible=False)
parts=[("Console","#2B5F78"),("Peça de mão","#5E9AB4"),("Suporte","#A9CBDA")]
for i,c in enumerate(cfgs):
    left=0
    for p,col in parts:
        w=T[c][p]; ax.barh(i,w,left=left,color=col,height=0.56,edgecolor="white",linewidth=2); left+=w
    ax.text(left+30,i,f"R$ {T[c]['total']:,.0f}".replace(",","."),va="center",fontsize=15,weight="bold",color=INK)
ax.set_yticks(range(3)); ax.set_yticklabels(names,fontsize=15); ax.invert_yaxis(); ax.set_xlim(0,2900)
ax.set_xlabel("custo de material e usinagem (R$)")
for p,col in parts: ax.barh(0,0,color=col,label=p)
ax.legend(loc="lower right",frameon=False,fontsize=13)
save(f,"custos")

# F4 alavancas
L=[("Usinar na oficina da Poli",1091,GOOD,"sem perda; depende de acesso"),
   ("Carcaça: eletroduto + arruelas",357,WARN,"energia +23% (hipótese: medir L(x))"),
   ("Sem braço articulado",210,WARN,"perde o suporte passivo"),
   ("Uma ponteira (Ø15)",198,WARN,"perde a faixa de profundidade"),
   ("Barramento 24 V, fonte médica",162,GOOD,"dose máx. −12%; já 2×MOPP"),
   ("Gabinete impresso",109,GOOD,"sem perda"),
   ("Fonte genérica (no lugar da médica)",80,WARN,"perde 2×MOPP e confiabilidade"),
   ("Mola de kit (no lugar de bronze)",53,WARN,"k incerto: 14 a 21 Hz"),
   ("OLED no lugar de TFT",48,GOOD,"sem perda"),
   ("Sem ventilador",14,BAD,"contínuo cai para ~7 Hz"),
   ("Sem sensor de posição",4,BAD,"perde detecção de falha")]
f,ax=plt.subplots(figsize=(13,6.4)); ax.grid(axis="y",visible=False)
for i,(n,v,c,t) in enumerate(L):
    ax.barh(i,v,color=c,height=0.6)
    ax.text(v+15,i,f"R$ {v:,.0f}".replace(",",".")+f"  ·  {t}",va="center",fontsize=13,color=INK)
ax.set_yticks(range(len(L))); ax.set_yticklabels([l[0] for l in L],fontsize=14); ax.invert_yaxis()
ax.set_xlim(0,2050); ax.set_xlabel("economia em relação à referência (R$)")
from matplotlib.patches import Patch
ax.legend(handles=[Patch(color=GOOD,label="adotar"),Patch(color=WARN,label="avaliar / medir antes"),Patch(color=BAD,label="não vale")],loc="lower right",frameon=False,fontsize=13)
save(f,"alavancas")

# F5 mola: f e energia vs k (dois painéis)
K=json.load(open("ksweep.json")); k=[r[0] for r in K]
from scipy.interpolate import interp1d
fk=interp1d(k,[r[1] for r in K])
f,(a,b)=plt.subplots(1,2,figsize=(11,4.6))
a.plot(k,[r[1] for r in K],color=C_OTM,lw=2)
a.axhline(15,color=MUTED,ls="--",lw=1.5); a.text(25,15.35,"meta 15 Hz",ha="right",fontsize=13,color=MUTED)
for kk,lab,col in ((3.3,"mola mole\n14,1 Hz",C_ECO),(6,"bronze sob encomenda\n16,6 Hz",C_REF),(12,"2 molas do kit em série\n(estimado) 20,4 Hz",C_ECO)):
    y=float(fk(kk)); a.plot(kk,y,"o",ms=10,color=col,markeredgecolor="white",markeredgewidth=2,zorder=5)
    pos={3.3:(5.0,9.4),6:(9.5,12.6),12:(13.5,16.6)}[kk]
    a.annotate(lab,xy=(kk,y),xytext=pos,fontsize=12,color=INK,arrowprops=dict(arrowstyle="-",color=MUTED))
a.set_title("frequência máxima",fontsize=15,color=INK,loc="left"); a.set_xlabel("rigidez da mola k (N/m)"); a.set_ylabel("Hz"); a.set_ylim(8.5,28)
b.plot(k,[r[2] for r in K],color=C_OTM,lw=2); b.set_ylim(1.2,1.45)
b.set_title("energia por disparo",fontsize=15,color=INK,loc="left"); b.set_xlabel("rigidez da mola k (N/m)"); b.set_ylabel("J")
f.tight_layout(w_pad=3); save(f,"mola_k")
print("ok")
