"""Caixa de comando v2: placa de trilhas ~200 x 100 mm + Arduino Uno.
Coordenadas internas: X 0..LI (comprimento), Y 0..WI (Y=0 frente), Z=0 topo do fundo."""
import cadquery as cq, trimesh, numpy as np, zipfile, os

T, TF = 2.4, 2.4               # parede, fundo
LI, WI, HI = 222.0, 182.0, 55.0
R_OUT = 6.0

def box(x0, x1, y0, y1, z0, z1):
    return cq.Workplane("XY").box(x1 - x0, y1 - y0, z1 - z0, centered=False).translate((x0, y0, z0))
def cylZ(x, y, z0, z1, d):
    return cq.Workplane("XY").circle(d / 2).extrude(z1 - z0).translate((x, y, z0))
def cylY(x, z, y0, y1, d):   # furo atravessando parede frente/fundo
    return cq.Workplane("XZ").circle(d / 2).extrude(-(y1 - y0)).translate((x, y0, z))

TOW = [(4.5, 4.5), (LI - 4.5, 4.5), (4.5, WI - 4.5), (LI - 4.5, WI - 4.5)]
# Arduino Uno: borda do USB virada para trás. local (lx ao longo do Uno a partir da borda do USB, ly)
AX0, AYE = 160.0, WI - 6.5          # x do lado ly=0, y da borda do USB
UNO_H = [(13.97, 2.54), (15.24, 50.8), (66.04, 7.62), (66.04, 35.56)]
def uno(lx, ly): return (AX0 + ly, AYE - lx)
STAND = 6.0
BOARD = (10.0, 3.0)                  # canto frontal-esquerdo previsto da placa 200 x 100
RAILS_Y = (18.0, 86.0)

def box_base():
    LO, WO = LI + 2 * T, WI + 2 * T
    b = box(-T, LI + T, -T, WI + T, -TF, HI).edges("|Z").fillet(R_OUT)
    b = b.cut(box(0, LI, 0, WI, 0, HI + 1).edges("|Z").fillet(R_OUT - T))
    # torres dos parafusos da tampa (M3 x 10 auto-atarraxante)
    for x, y in TOW:
        b = b.union(cylZ(x, y, 0, HI, 9).union(box(x - 4.5 if x < LI / 2 else x, x if x < LI / 2 else x + 4.5, y - 4.5, y + 4.5, 0, HI)))
        b = b.cut(cylZ(x, y, HI - 14, HI + 1, 2.6))
    # trilhos da placa de trilhas (cola quente ou parafuso M3 auto-atarraxante em qualquer ponto)
    for y in RAILS_Y:
        b = b.union(box(12, 212, y - 4, y + 4, 0, STAND))
    # torres do Arduino
    for lx, ly in UNO_H:
        x, y = uno(lx, ly)
        b = b.union(cylZ(x, y, 0, STAND, 6.5)).cut(cylZ(x, y, 0.8, STAND + 1, 2.6))
    # base do resistor de 33 R 10 W (abraçadeira): duas pontes
    for x in (40, 80):
        b = b.union(box(x - 3, x + 3, 128, 131, 0, 8)).union(box(x - 3, x + 3, 141, 144, 0, 8)).union(box(x - 3, x + 3, 128, 144, 6, 8))
    # frente: Mike 16 mm e cabo manga 6,5 mm
    b = b.cut(cylY(40, 32, -T - 1, 1, 16.2)).cut(cylY(72, 32, -T - 1, 1, 6.5))
    # trás: fonte 11 mm e USB do Arduino
    b = b.cut(cylY(40, 32, WI - 1, WI + T + 1, 11))
    ux = AX0 + 38.1
    b = b.cut(box(ux - 7.5, ux + 7.5, WI - 1, WI + T + 1, STAND - 1, STAND + 14).edges("|Y").fillet(1.5))
    # ventilação nas laterais
    for xs, x0 in ((0, -T - 1), (1, LI - 1)):
        for k in range(7):
            y = 40 + k * 16
            b = b.cut(box(x0, x0 + T + 2, y - 1.6, y + 1.6, 14, 44).edges("|X").fillet(1.5))
    return b

def box_lid():
    TL, LIP = 3.0, 5.0
    l = box(-T, LI + T, -T, WI + T, 0, TL).edges("|Z").fillet(R_OUT).edges(">Z").fillet(1.2)
    c = 0.35
    lip = box(c, LI - c, c, WI - c, -LIP, 0).edges("|Z").fillet(R_OUT - T - c)
    lip = lip.cut(box(c + 1.6, LI - c - 1.6, c + 1.6, WI - c - 1.6, -LIP - 1, 1))
    for x, y in TOW:   # recorte do lábio nas torres
        lip = lip.cut(box(x - 6.5, x + 6.5, y - 6.5, y + 6.5, -LIP - 1, 0.5))
    l = l.union(lip)
    for x, y in TOW:
        l = l.cut(cylZ(x, y, -1, TL + 1, 3.4)).cut(cylZ(x, y, TL - 1.6, TL + 1, 6.4))
    l = l.cut(cylZ(50, 150, -LIP - 1, TL + 1, 22.5))       # botão de emergência
    l = l.cut(cylZ(110, 150, -LIP - 1, TL + 1, 7.2))       # potenciômetro
    l = l.cut(box(115.5, 117.5, 148.5, 151.5, -1, 1.2))    # trava antigiro do potenciômetro
    for k in range(9):                                     # ventilação sobre o driver
        x = 30 + k * 12
        l = l.cut(box(x - 1.6, x + 1.6, 40, 80, -1, TL + 1).edges("|Z").fillet(1.5))
    return l

if __name__ == "__main__":
    os.makedirs("out", exist_ok=True); os.makedirs("stl", exist_ok=True)
    B, L = box_base(), box_lid()
    for n, w in (("caixa_base", B), ("caixa_tampa", L)):
        s = w.val(); bb = s.BoundingBox()
        print(n, s.isValid(), f"{s.Volume()/1000:.0f} cm3", round(bb.xlen, 1), round(bb.ylen, 1), round(bb.zlen, 1))
        cq.exporters.export(w, f"stl/{n}.stl", tolerance=0.03, angularTolerance=0.1)
    def write3mf(fn, items):
        objs, build = [], []
        for i, (n, m) in enumerate(items, 1):
            v = "".join(f'<vertex x="{p[0]:.4f}" y="{p[1]:.4f}" z="{p[2]:.4f}"/>' for p in m.vertices)
            t = "".join(f'<triangle v1="{p[0]}" v2="{p[1]}" v3="{p[2]}"/>' for p in m.faces)
            objs.append(f'<object id="{i}" name="{n}" type="model"><mesh><vertices>{v}</vertices><triangles>{t}</triangles></mesh></object>')
            off = 128 - m.extents[:2] / 2
            build.append(f'<item objectid="{i}" transform="1 0 0 0 1 0 0 0 1 {off[0]:.3f} {off[1]:.3f} 0" printable="1"/>')
        model = ('<?xml version="1.0" encoding="UTF-8"?>\n<model unit="millimeter" xml:lang="pt-BR" xmlns="http://schemas.microsoft.com/3dmanufacturing/core/2015/02">'
                 '<resources>' + "".join(objs) + '</resources><build>' + "".join(build) + '</build></model>')
        with zipfile.ZipFile(fn, "w", zipfile.ZIP_DEFLATED) as z:
            z.writestr("[Content_Types].xml", '<?xml version="1.0" encoding="UTF-8"?>\n<Types xmlns="http://schemas.openxmlformats.org/package/2006/content-types"><Default Extension="rels" ContentType="application/vnd.openxmlformats-package.relationships+xml"/><Default Extension="model" ContentType="application/vnd.ms-package.3dmanufacturing-3dmodel+xml"/></Types>')
            z.writestr("_rels/.rels", '<?xml version="1.0" encoding="UTF-8"?>\n<Relationships xmlns="http://schemas.openxmlformats.org/package/2006/relationships"><Relationship Target="/3D/3dmodel.model" Id="rel0" Type="http://schemas.microsoft.com/3dmanufacturing/2013/01/3dmodel"/></Relationships>')
            z.writestr("3D/3dmodel.model", model)
    mb = trimesh.load("stl/caixa_base.stl"); mb.apply_translation(-mb.bounds[0])
    ml = trimesh.load("stl/caixa_tampa.stl")
    ml.apply_transform(np.diag([1, -1, -1, 1.]))   # tampa de cabeça para baixo (face de cima na mesa)
    ml.apply_translation(-ml.bounds[0])
    print("watertight", mb.is_watertight, ml.is_watertight)
    write3mf("out/ESWT_caixa_base.3mf", [("Caixa base", mb)])
    write3mf("out/ESWT_caixa_tampa.3mf", [("Caixa tampa", ml)])
