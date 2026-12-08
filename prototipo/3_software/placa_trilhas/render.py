import matplotlib; matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import Rectangle, Circle, FancyBboxPatch, Polygon
from matplotlib.backends.backend_pdf import PdfPages
from layout import *
plt.rcParams["font.family"] = "DejaVu Sans"
NETCOL = {"VBUS": "#C0392B", "GND": "#2C3E50", "A": "#D35400", "B": "#8E44AD", "5V": "#E67E22", "12VD": "#16A085", "12VR": "#16A085"}
def X(c): return c
def Y(r): return -r
def draw_board(ax):
    ax.add_patch(FancyBboxPatch((0.2, -NR - 0.8), NC + 0.6, NR + 0.6, boxstyle="round,pad=0.02,rounding_size=0.6", fc="#E9C79A", ec="#8A6A3A", lw=1.5, zorder=0))
    cuts = set(CUT)
    for c in range(1, NC + 1):
        ax.add_patch(Rectangle((c - 0.38, -NR - 0.45), 0.76, NR - 0.1, fc="#D9A55F", ec="none", alpha=0.45, zorder=1))
        for r in range(1, NR + 1):
            ax.add_patch(Circle((c, -r), 0.13, fc="#5A4630", ec="none", zorder=2))
    for c, a, b in REF:
        ax.plot([c, c], [-a, -b], color="#E07B00", lw=4.5, alpha=0.55, solid_capstyle="round", zorder=1.5)
    for c, r in CUT:
        ax.add_patch(Rectangle((c - 0.42, -r - 0.32), 0.84, 0.64, fc="#E9C79A", ec="none", zorder=2.5))
        ax.plot([c - 0.33, c + 0.33], [-r - 0.33, -r + 0.33], color="#D0021B", lw=2.2, zorder=6)
        ax.plot([c - 0.33, c + 0.33], [-r + 0.33, -r - 0.33], color="#D0021B", lw=2.2, zorder=6)
    for c in range(1, NC + 1):
        if c % 2 == 1 or c in (2,):
            ax.text(c, 0.15, str(c), ha="center", va="bottom", fontsize=6.5, color="#333")
    for r in range(1, NR + 1):
        if r % 5 == 0 or r == 1:
            ax.text(-0.2, -r, str(r), ha="right", va="center", fontsize=6.5, color="#333")
def lead(ax, c, r): ax.add_patch(Circle((c, -r), 0.2, fc="#BFC5CA", ec="#333", lw=0.8, zorder=8))
def draw_comp(ax, comp):
    k, P = comp["kind"], comp["pins"]
    xs = [p[0] for p in P]; ys = [-p[1] for p in P]
    if k == "ecap_big":
        (c1, r1, *_), (c2, r2, *_) = P
        ax.add_patch(Circle(((c1 + c2) / 2, -r1), 4.2, fc="#1F4E79", ec="#0D2B45", lw=1.2, alpha=0.88, zorder=4))
        ax.add_patch(Rectangle(((c1 + c2) / 2 - 4.2, -r1 - 4.2), 1.3, 8.4, fc="#9FB7CC", alpha=0.0))
        ax.text((c1 + c2) / 2, -r1 + 1.6, comp["name"], color="white", ha="center", fontsize=8, weight="bold", zorder=9)
        ax.text((c1 + c2) / 2, -r1 - 1.8, "4700 µF", color="white", ha="center", fontsize=6.5, zorder=9)
        ax.text(c2 + 0.55, -r2 + 0.45, "+", color="#FFD34D", fontsize=10, weight="bold", zorder=9)
        ax.text(c1 - 0.95, -r1 + 0.45, "−", color="white", fontsize=10, weight="bold", zorder=9)
    elif k in ("to220", "to220d"):
        x0, x1 = min(xs) - 0.6, max(xs) + 0.6; y = ys[0]
        if k == "to220d": x0, x1 = min(xs) - 1.0, max(xs) + 1.0
        ax.add_patch(Rectangle((x0, y + 0.35), x1 - x0, 0.75, fc="#222", ec="#000", zorder=5))
        ax.add_patch(Rectangle((x0, y + 1.1), x1 - x0, 0.25, fc="#A9A9A9", ec="#555", zorder=5))
        ax.text((x0 + x1) / 2, y + 0.72, comp["name"], color="white", ha="center", va="center", fontsize=6.5, weight="bold", zorder=9)
        for c, r, n, p in P: ax.text(c, -r - 0.62, p, ha="center", va="top", fontsize=6, color="#000", weight="bold", zorder=9)
        ax.text(x1 + 0.3, y + 0.72, comp["label"], ha="left", va="center", fontsize=6.5, zorder=9, bbox=dict(fc="white", ec="none", alpha=0.8, pad=0.5))
    elif k == "dip14":
        x0, x1 = min(xs) - 0.5, max(xs) + 0.5
        ax.add_patch(Rectangle((x0, -47 + 0.35), x1 - x0, 2.3, fc="#222", ec="#000", zorder=5))
        ax.add_patch(Circle((x0, -45.5), 0.35, fc="#E9C79A", ec="#000", zorder=6))
        ax.text((x0 + x1) / 2, -45.5, "IRS2110", color="white", ha="center", va="center", fontsize=8, weight="bold", zorder=9)
        for c, r, n, p in P:
            ax.text(c, -r + (0.5 if r == 44 else -0.62), p, ha="center", va="bottom" if r == 44 else "top", fontsize=5.5, zorder=9)
    elif k in ("res", "res_stand"):
        (c1, r1, *_), (c2, r2, *_) = P
        if k == "res":
            ax.plot([c1, c2], [-r1, -r2], color="#666", lw=1.2, zorder=6)
            m = (c1 + c2) / 2; w = min(2.2, abs(c2 - c1) - 0.8)
            ax.add_patch(FancyBboxPatch((m - w / 2, -r1 - 0.3), w, 0.6, boxstyle="round,pad=0.02,rounding_size=0.25", fc="#E8D9A8" if "Ω" in comp["label"] else "#ccc", ec="#7A6A3A", zorder=7))
            ax.text(m, -r1 + 0.42, f'{comp["name"]} {comp["label"]}', ha="center", va="bottom", fontsize=5.8, zorder=9, bbox=dict(fc="white", ec="none", alpha=0.75, pad=0.3))
        else:
            ax.plot([c1, c2], [-r1, -r2], color="#666", lw=1.2, zorder=6)
            fc = "#7A8B99" if "3 W" in comp["label"] else "#E8D9A8"
            ax.add_patch(Circle((c1, -r1), 0.42, fc=fc, ec="#7A6A3A", zorder=7))
            ax.text((c1 + c2) / 2, -r1 + 0.5, f'{comp["name"]} {comp["label"]}', ha="center", va="bottom", fontsize=5.8, zorder=9, bbox=dict(fc="white", ec="none", alpha=0.75, pad=0.3))
    elif k in ("diode", "diode_stand"):
        a = [p for p in P if p[3] == "A"][0]; kk = [p for p in P if p[3] == "K"][0]
        ax.plot([a[0], kk[0]], [-a[1], -kk[1]], color="#666", lw=1.2, zorder=6)
        m = (a[0] + kk[0]) / 2; d = 1 if kk[0] > a[0] else -1
        ax.add_patch(Rectangle((m - 0.75, -a[1] - 0.25), 1.5, 0.5, fc="#F2C14E", ec="#8a6a00", zorder=7))
        ax.add_patch(Rectangle((m + d * 0.5 - 0.12, -a[1] - 0.25), 0.24, 0.5, fc="#111", zorder=7.5))
        ax.text(m, -a[1] + 0.4, f'{comp["name"]} 1N4148', ha="center", va="bottom", fontsize=5.8, zorder=9, bbox=dict(fc="white", ec="none", alpha=0.75, pad=0.3))
    elif k == "ecap_small":
        pp = [p for p in P if p[3] == "+"][0]; mm = [p for p in P if p[3] != "+"][0]
        mx = (pp[0] + mm[0]) / 2
        ax.add_patch(Circle((mx, -pp[1]), 0.85, fc="#2E6DA4", ec="#123", zorder=7))
        ax.text(mx, -pp[1], comp["name"], color="white", ha="center", va="center", fontsize=5.5, weight="bold", zorder=9)
        ax.text(pp[0] + (0.75 if pp[0] > mm[0] else -0.75), -pp[1] + 0.55, "+", color="#C0392B", fontsize=8, weight="bold", ha="center", zorder=9)
    elif k == "header":
        for c, r, n, p in P:
            ax.add_patch(Rectangle((c - 0.45, -r - 0.45), 0.9, 0.9, fc="#111", ec="#000", zorder=5))
            ax.text(c, -r + 0.7, p, ha="center", va="bottom", fontsize=6, weight="bold", rotation=90, zorder=9)
        ax.text(min(xs) - 0.8, -3, "J6 → Arduino", ha="right", va="center", fontsize=7, weight="bold", zorder=9)
    for c, r, n, p in P: lead(ax, c, r)
def draw_links(ax):
    for c1, l1, c2, l2, t in L:
        col = "#E07B00" if t == "W" else "#1565C0"
        lw = 4 if t == "W" else 1.8
        ax.plot([c1, c2], [-l1, -l2], color=col, lw=lw, zorder=10, solid_capstyle="round", alpha=0.95)
        for c, l in ((c1, l1), (c2, l2)): ax.add_patch(Circle((c, -l), 0.22, fc=col, ec="white", lw=0.6, zorder=11))
def draw_ext(ax):
    for i, (c, r, lab, n, th) in enumerate(EXT, 1):
        ax.add_patch(Circle((c, -r), 0.36, fc="#C2185B" if not th else "#E07B00", ec="white", lw=1, zorder=12))
        ax.text(c, -r, f"E{i}", color="white", ha="center", va="center", fontsize=5, weight="bold", zorder=13)
fig = plt.figure(figsize=(16.5, 23.4))
ax = fig.add_axes([0.02, 0.06, 0.66, 0.88])
draw_board(ax)
for comp in C: draw_comp(ax, comp)
draw_links(ax); draw_ext(ax)
ax.set_xlim(-1.2, NC + 1.2); ax.set_ylim(-NR - 1.2, 2.2); ax.set_aspect("equal"); ax.axis("off")
# zonas
for x, y, t in ((4.5, -0.9, "POTÊNCIA"), (19.5, -0.9, "SINAIS / ARDUINO"), (14, -61.4, "DRIVER + REGULADOR")):
    pass
fig.text(0.04, 0.985, "Placa de trilhas: posição dos componentes e ligações", fontsize=20, weight="bold", va="top")
fig.text(0.04, 0.968, "Vista pelo lado dos componentes; as trilhas de cobre ficam por baixo, na vertical.\nColuna 1 = primeira trilha da esquerda; linha 1 = primeiro furo de cima.", fontsize=10.5, va="top", color="#333")
# legenda / tabelas à direita
tx = fig.add_axes([0.69, 0.06, 0.30, 0.88]); tx.axis("off")
y = 1.0
def H(t):
    global y; tx.text(0, y, t, fontsize=12, weight="bold", va="top"); y -= 0.022
def T(t, **kw):
    global y; tx.text(0, y, t, fontsize=8.6, va="top", **kw); y -= 0.0165
H("Legenda")
leg = [("#D0021B", "X vermelho: cortar a trilha nesse furo (broca 3–4 mm girando à mão)"),
       ("#1565C0", "linha azul: fio fino encapado, na face dos componentes"),
       ("#E07B00", "faixa laranja: fio de cobre nu 1,5 mm² soldado POR BAIXO ao longo da trilha (corrente alta)"),
       ("#C2185B", "E1…E15: ponto onde sai um fio para fora da placa (tabela abaixo)")]
for c, t in leg:
    tx.add_patch(Rectangle((0, y - 0.012), 0.04, 0.01, fc=c, transform=tx.transAxes)); tx.text(0.06, y, t, fontsize=8.4, va="top", wrap=True); y -= 0.024
y -= 0.008
H("Fios para fora da placa")
for i, (c, r, lab, n, th) in enumerate(EXT, 1):
    T(f"E{i:<2}  col {c:>2}, lin {r:>2}   {lab}" + ("   (fio 1,5 mm²)" if th else ""), family="DejaVu Sans Mono")
y -= 0.008
H("Arduino (J6, linha 3)")
T("Cada pino do J6 vai por jumper ao pino de mesmo nome do Arduino.")
T("Os dois pinos 'D9' (col 12 e 14) já estão ligados entre si: use um só.")
y -= 0.008
H("Fios grossos (1,5 mm²)")
T("• 0 V da fonte (E1) e +24 V depois do resistor de 33 Ω (E2).")
T("• Bobina: E3 (nó A) e E4 (nó B) até o conector Mike.")
T("• Reforço por baixo: coluna 2 (lin 3–58), coluna 5 (lin 3–51),")
T("  coluna 6 (lin 43–47), coluna 7 (lin 51–55), coluna 8 (lin 47–58).")
T("• Ponte por cima: col 8 lin 58 → col 2 lin 58 (GND de potência).")
y -= 0.008
H("Fora da placa")
T("• Resistor de 33 Ω 10 W: preso na caixa, entre o + da fonte e E2.")
T("• Botão de emergência (contato NF): entre E5 e E6.")
T("• 100 Ω dos LEDs dos TCRT5000: na peça de mão, junto do sensor.")
y -= 0.008
H("Ordem de montagem")
for t in ["1. Conferir com multímetro: furos da mesma coluna ligados,",
          "   colunas vizinhas isoladas.",
          "2. Fazer todos os cortes (X) e conferir de novo com o multímetro.",
          "3. Soldar os fios de cobre nu por baixo (faixas laranja).",
          "4. Soldar jumpers azuis, depois resistores, diodos, soquete do",
          "   CI (não o CI), capacitores pequenos, TO-220, grandes por último.",
          "5. Sem o IRS2110 e sem fonte: medir 0 Ω entre GND (col 2 e 11)",
          "   e circuito aberto entre VBUS (col 5) e GND.",
          "6. Encaixar o CI e seguir os testes da página do protótipo."]:
    T(t)
pp = PdfPages("placa_trilhas_eswt.pdf"); pp.savefig(fig); pp.close()
fig.savefig("placa_trilhas_eswt.png", dpi=110)
print("ok")
