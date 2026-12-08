"""Gera a pasta 1_projeto_mecanico: STEP, STL, DXF (3 vistas por peça) e PDF de desenhos."""
import sys, os, shutil, math
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
import cadquery as cq
from parts import sleeve, cylX, boxX
from parts2 import rear_cap, grip, bobbin_a, bobbin_b, sensor_support, front_cap, printed_tube
import box2
import ezdxf
from OCP.HLRBRep import HLRBRep_Algo, HLRBRep_HLRToShape
from OCP.HLRAlgo import HLRAlgo_Projector
from OCP.gp import gp_Ax2, gp_Pnt, gp_Dir
from OCP.TopExp import TopExp_Explorer
from OCP.TopAbs import TopAbs_EDGE
from OCP.TopoDS import TopoDS
from OCP.BRepAdaptor import BRepAdaptor_Curve
from OCP.GCPnts import GCPnts_QuasiUniformDeflection
import matplotlib; matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.backends.backend_pdf import PdfPages

OUT = os.path.join(HERE, "..", "..", "1_projeto_mecanico")

def projetil():   # aço 1020/1045, Ø10 x 25
    return cylX(30, 55, 10.0).faces("<X or >X").edges().chamfer(0.5)
def transmissor():  # aço, corpo Ø10 x 20 + nariz Ø7,5 x 15, canal do O-ring
    t = cylX(95, 115, 10.0).union(cylX(115, 130, 7.5))
    t = t.cut(cylX(120.2, 121.7, 7.6).cut(cylX(120.1, 121.8, 6.1)))
    return t.faces("<X or >X").edges().chamfer(0.5)

PARTS = [  # código, nome, função, processo/material, quantidade
    ("M01", "Tampa traseira", rear_cap, "PETG impresso", 1),
    ("M02", "Empunhadura", grip, "PETG impresso", 1),
    ("M03", "Carretel flange A + núcleo", bobbin_a, "PETG impresso, 100% preench.", 1),
    ("M04", "Carretel flange B", bobbin_b, "PETG impresso, 100% preench.", 1),
    ("M05", "Suporte dos sensores (x = 60)", lambda: sensor_support(60), "PETG impresso", 1),
    ("M06", "Suporte dos sensores (x = 80)", lambda: sensor_support(80), "PETG impresso", 1),
    ("M07", "Tampa dianteira", front_cap, "PETG impresso", 1),
    ("M08", "Tubo-guia com janelas", printed_tube, "PETG impresso, brim", 1),
    ("M09", "Espaçador M4 7 mm", lambda: sleeve(7), "PETG impresso", 2),
    ("M10", "Espaçador M4 10 mm", lambda: sleeve(10), "PETG impresso", 2),
    ("M11", "Espaçador M4 8 mm", lambda: sleeve(8), "PETG impresso", 2),
    ("M12", "Projétil Ø10 × 25", projetil, "Aço 1020/1045 torneado", 2),
    ("M13", "Transmissor Ø10 / Ø7,5", transmissor, "Aço 1045 torneado", 1),
    ("M14", "Caixa de comando: base", box2.box_base, "PETG impresso", 1),
    ("M15", "Caixa de comando: tampa", box2.box_lid, "PETG impresso", 1),
]

FN = {"M01": "M01_tampa_traseira", "M02": "M02_empunhadura", "M03": "M03_carretel_flangeA_nucleo", "M04": "M04_carretel_flangeB",
      "M05": "M05_suporte_sensores_x60", "M06": "M06_suporte_sensores_x80", "M07": "M07_tampa_dianteira", "M08": "M08_tubo_guia",
      "M09": "M09_espacador_7mm", "M10": "M10_espacador_10mm", "M11": "M11_espacador_8mm", "M12": "M12_projetil_D10x25",
      "M13": "M13_transmissor_D10_D7.5", "M14": "M14_caixa_base", "M15": "M15_caixa_tampa"}

def hlr_edges(shape, d, up):
    algo = HLRBRep_Algo(); algo.Add(shape)
    algo.Projector(HLRAlgo_Projector(gp_Ax2(gp_Pnt(0, 0, 0), gp_Dir(*d), gp_Dir(*up))))
    algo.Update(); algo.Hide()
    h = HLRBRep_HLRToShape(algo)
    lines = {"vis": [], "hid": []}
    for key, comps in (("vis", (h.VCompound(), h.OutLineVCompound(), h.Rg1LineVCompound())),
                       ("hid", (h.HCompound(), h.OutLineHCompound()))):
        for c in comps:
            if c is None or c.IsNull(): continue
            ex = TopExp_Explorer(c, TopAbs_EDGE)
            while ex.More():
                e = TopoDS.Edge_s(ex.Current())
                try:
                    cu = BRepAdaptor_Curve(e); dsc = GCPnts_QuasiUniformDeflection(cu, 0.05)
                    pts = [cu.Value(dsc.Parameter(i)) for i in range(1, dsc.NbPoints() + 1)]
                    lines[key].append([(p.X(), p.Y()) for p in pts])
                except Exception: pass
                ex.Next()
    return lines

def bbox(ls):
    xs = [x for l in ls for x, _ in l]; ys = [y for l in ls for _, y in l]
    return min(xs), max(xs), min(ys), max(ys)

# vistas: frente (olhando -Y), cima (olhando -Z), lado (olhando +X)
VIEWS = [("FRENTE", (0, -1, 0), (1, 0, 0)), ("SUPERIOR", (0, 0, 1), (1, 0, 0)), ("LATERAL", (1, 0, 0), (0, 1, 0))]

def main():
    for sub in ("CAD_STEP", "STL", "DXF", "impressao_3MF"):
        os.makedirs(f"{OUT}/{sub}", exist_ok=True)
    pdf = PdfPages(f"{OUT}/desenhos_mecanicos.pdf")
    asm = []
    for code, name, fn, proc, qty in PARTS:
        w = fn(); s = w.val()
        fname = FN[code]
        cq.exporters.export(w, f"{OUT}/CAD_STEP/{fname}.step")
        cq.exporters.export(w, f"{OUT}/STL/{fname}.stl", tolerance=0.03, angularTolerance=0.1)
        if code not in ("M14", "M15"): asm.append(s)
        bb = s.BoundingBox()
        views = [(t, hlr_edges(s.wrapped, d, u)) for t, d, u in VIEWS]
        # layout: frente em cima-esq, superior embaixo, lateral à direita
        doc = ezdxf.new("R2010", setup=True); doc.units = ezdxf.units.MM
        doc.layers.add("VISIVEL", color=7, lineweight=35); doc.layers.add("OCULTA", color=8, linetype="DASHED", lineweight=18)
        doc.layers.add("TEXTO", color=2)
        msp = doc.modelspace()
        gap = max(30, 0.18 * max(bb.xlen, bb.ylen, bb.zlen))
        b = [bbox(v["vis"]) for _, v in views]
        wF, hF = b[0][1] - b[0][0], b[0][3] - b[0][2]
        wT, hT = b[1][1] - b[1][0], b[1][3] - b[1][2]
        offs = [(-b[0][0], -b[0][2] + hT + gap), (-b[1][0], -b[1][2]), (-b[2][0] + wF + gap, -b[2][2] + hT + gap)]
        fig = plt.figure(figsize=(11.69, 8.27)); ax = fig.add_axes([0.04, 0.16, 0.92, 0.76]); ax.set_aspect("equal"); ax.axis("off")
        for (title, v), (ox, oy), bv in zip(views, offs, b):
            for l in v["hid"]:
                msp.add_lwpolyline([(x + ox, y + oy) for x, y in l], dxfattribs={"layer": "OCULTA"})
                ax.plot([x + ox for x, _ in l], [y + oy for _, y in l], color="#9aa3ab", lw=0.5, ls=(0, (4, 2)))
            for l in v["vis"]:
                msp.add_lwpolyline([(x + ox, y + oy) for x, y in l], dxfattribs={"layer": "VISIVEL"})
                ax.plot([x + ox for x, _ in l], [y + oy for _, y in l], color="#17222E", lw=0.9)
            x0, x1, y0, y1 = bv[0] + ox, bv[1] + ox, bv[2] + oy, bv[3] + oy
            dw, dh = x1 - x0, y1 - y0
            msp.add_linear_dim(base=(x0, y0 - 8), p1=(x0, y0), p2=(x1, y0), dimstyle="EZDXF", override={"dimtxt": 2.5, "dimasz": 1.8}).render()
            msp.add_linear_dim(base=(x1 + 8, y0), p1=(x1, y0), p2=(x1, y1), angle=90, dimstyle="EZDXF", override={"dimtxt": 2.5, "dimasz": 1.8}).render()
            ax.annotate("", (x0, y0 - 6), (x1, y0 - 6), arrowprops=dict(arrowstyle="<->", color="#1F5F99", lw=0.7))
            ax.text((x0 + x1) / 2, y0 - 7, f"{dw:.1f}", ha="center", va="top", fontsize=7, color="#1F5F99")
            ax.annotate("", (x1 + 6, y0), (x1 + 6, y1), arrowprops=dict(arrowstyle="<->", color="#1F5F99", lw=0.7))
            ax.text(x1 + 7, (y0 + y1) / 2, f"{dh:.1f}", ha="left", va="center", fontsize=7, color="#1F5F99", rotation=90)
            tx, ty = bv[0] + ox, bv[3] + oy + 4
            msp.add_text(title, height=3.5, dxfattribs={"layer": "TEXTO"}).set_placement((tx, ty))
            ax.text(tx, ty, title, fontsize=8, color="#5B6773")
        dims = f"{bb.xlen:.1f} × {bb.ylen:.1f} × {bb.zlen:.1f} mm"
        tb = [f"PMR3540 · ESWT protótipo de bancada · {code}", f"{name}  ·  qtd {qty}", f"{proc}  ·  envelope {dims}",
              "Unidades: mm · 1:1 no DXF · cotas completas no arquivo STEP"]
        for i, t in enumerate(tb):
            msp.add_text(t, height=3.0 if i else 4.0, dxfattribs={"layer": "TEXTO"}).set_placement((0, -15 - 6 * i))
        doc.saveas(f"{OUT}/DXF/{fname}.dxf")
        fig.text(0.04, 0.95, f"{code}  {name}", fontsize=15, weight="bold", color="#17222E")
        fig.text(0.04, 0.92, f"{proc} · quantidade {qty} · envelope {dims}", fontsize=10, color="#5B6773")
        fig.text(0.04, 0.05, "PMR3540 Robótica Médica · EPUSP · ESWT protótipo de bancada · vistas: frente, superior e lateral (projeção 1º diedro aproximada) · unidades mm\n"
                 "Linhas tracejadas = arestas ocultas. Geometria exata e cotas: arquivo STEP / script CadQuery em 3_software/cad_parametrico.",
                 fontsize=7.5, color="#5B6773")
        pdf.savefig(fig); plt.close(fig)
        print(code, name, dims, s.isValid())
    pdf.close()
    # montagem da peça de mão (posição real)
    cq.exporters.export(cq.Workplane().add(cq.Compound.makeCompound([cq.Shape.cast(x.wrapped) for x in asm])),
                        f"{OUT}/CAD_STEP/M00_montagem_peca_de_mao.step")
    # os .3mf vêm de make3mf.py (mesa 1) e box2.py (mesas 2 e 3), gravados em ./out

if __name__ == "__main__":
    main()
