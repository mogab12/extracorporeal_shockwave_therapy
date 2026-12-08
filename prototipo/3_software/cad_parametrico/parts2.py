# v3: visual inspirado no render do pôster — tampas e flanges redondas, empunhadura separada
import cadquery as cq, math
from parts import cylX, tearX, boxX, gx, GW, ROD_Z, ROD_D, TUBE_D, sleeve
RC = 33.0          # raio das tampas
def rods(p, x0, x1):
    for z in (ROD_Z, -ROD_Z): p = p.cut(cylX(x0 - 1, x1 + 1, ROD_D, 0, z))
    return p

# 1) Tampa traseira redonda (impressa com a face da frente na mesa)
def rear_cap():
    p = cylX(-12, 12, 2 * RC)
    p = p.faces("<X").edges().fillet(7).faces(">X").edges().chamfer(1)
    p = rods(p, -12, 12)
    p = p.cut(cylX(0, 13, TUBE_D))                       # soquete do tubo
    p = p.cut(cylX(-13, -1, 5.3))                        # ímã por trás, parede de 1 mm
    p = p.cut(cylX(-13, 1, 2.0, 0, 4.0))                 # respiro (dentro do furo de 10,4 do tubo)
    for z in (ROD_Z, -ROD_Z): p = p.cut(cylX(-13, -8.5, 9.2, 0, z))   # porcas embutidas
    for y in (9, -9): p = p.cut(cylX(-13, 1, 2.8, y, -17))            # M3 da empunhadura
    return p

# 2) Empunhadura com apoio curvo (impressa deitada de lado)
def grip():
    w = cq.Workplane("XZ")
    front = [(16, -31), (gx(21.5, -48), -48), (gx(23.5, -78), -78), (gx(22, -108), -108), (gx(24.5, -122), -122), (gx(21, -128), -128)]
    back = [(gx(-16, -124), -124), (gx(-13.5, -100), -100), (gx(-13, -72), -72), (gx(-15, -54), -54), (-21, -42), (-29, -35),
            (-38, -31), (-45, -27), (-46, -20), (-40, -14), (-30, -11), (-22, -6.5)]
    b = (w.moveTo(12, -27).spline(front, includeCurrent=True).lineTo(gx(-12, -128), -128)
         .spline(back, includeCurrent=True).lineTo(-12, -6).close().extrude(GW, both=True))
    for r in (6, 4, 3):
        try: b = b.edges("|Y").fillet(r); break
        except Exception: print("fillet |Y", r, "falhou")
    for r in (4.5, 3.5, 2.5):
        try: b = b.faces(">Y or <Y").edges().fillet(r); break
        except Exception: print("fillet faces", r, "falhou")
    b = b.cut(cylX(-12.01, 12.5, 2 * RC + 0.4))           # berço que abraça a tampa
    ch = (cq.Workplane("XZ").polyline([(gx(18, -37), -37), (gx(2, -37), -37), (gx(2, -140), -140), (gx(18, -140), -140)])
          .close().extrude(7, both=True))
    b = b.cut(ch)
    b = b.cut(tearX(10, 26, 9.0, -42))                    # entrada dos fios
    b = b.cut(tearX(8, 26, 12.3, -62))                    # botão PBS-33B
    for y in (9, -9):                                     # 2 parafusos M3 x 16 até a tampa
        b = b.cut(cq.Workplane("YZ", origin=(-40, 0, 0)).center(y, -17).circle(1.7).extrude(30))
        b = b.cut(cq.Workplane("YZ", origin=(-50, 0, 0)).center(y, -17).circle(3.1).extrude(50 - 16))
    return b

# 3) Carretel com flanges redondas
def bobbin_a():
    p = cylX(12, 15, 56).union(cylX(15, 48, 18.8))
    p = rods(p, 12, 15).cut(cylX(11, 49, TUBE_D)).cut(cylX(11, 16, 2.0, 10.6, 0))
    return p
def bobbin_b():
    return rods(cylX(45, 48, 56), 45, 48).cut(cylX(44, 49, 19.1)).cut(cylX(44, 49, 2.0, 17.6, 0))

# 4) Suporte dos sensores: travessa das barras + dois blocos laterais
def sensor_support(xc):
    x0, x1 = xc - 5, xc + 5
    bar = cq.Workplane("YZ", origin=(x0, 0, 0)).slot2D(2 * ROD_Z + 13, 13, angle=90).extrude(10)
    blk = cq.Workplane("YZ", origin=(x0, 0, 0)).rect(42, 18).extrude(10).edges("|X").fillet(3)
    p = bar.union(blk).union(cylX(x0, x1, 24)).edges("|X").fillet(1.5)
    p = rods(p, x0, x1).cut(cylX(x0 - 1, x1 + 1, TUBE_D))
    for s in (1, -1):
        y0, y1 = (9.4, 22) if s > 0 else (-22, -9.4)
        p = p.cut(boxX(xc - 3.0, xc + 3.0, y0, y1, -5.2, 5.2))
        p = p.cut(boxX(xc - 0.75, xc + 0.75, 0 if s > 0 else -9.5, 9.5 if s > 0 else 0, -5.2, 5.2))
    return p

# 5) Tampa dianteira redonda com berço do piezo (impressa com a face de trás na mesa)
def front_cap():
    p = cylX(93, 120, 2 * RC)
    p = p.faces(">X").edges().fillet(7).faces("<X").edges().chamfer(1)
    pad = boxX(93, 120, -15.5, 15.5, 24, 36.5).edges("|Z and >X").fillet(4).edges("|X").fillet(3)
    p = p.union(pad)
    p = rods(p, 93, 120)
    for z in (ROD_Z, -ROD_Z): p = p.cut(cylX(115.5, 121, 9.2, 0, z))   # porcas embutidas na frente
    p = p.cut(cylX(92, 115, TUBE_D)).cut(cylX(114, 121, 8.0))
    p = p.cut(cq.Workplane("XY", origin=(0, 0, 35.9)).center(106.5, 0).circle(13.8).extrude(1))
    p = p.cut(cq.Workplane("XY", origin=(0, 0, 0)).center(97, 0).rect(3, 6).extrude(40).translate((0, 0, 14)))  # fios do piezo
    return p

# 7) Tubo impresso (substitui o acrílico): janelas laterais para ver o projétil e deixar passar o feixe dos sensores
def printed_tube():
    t = cylX(0, 115, 15.9).cut(cylX(-1, 116, 10.4))
    for s in (1, -1):
        y0, y1 = (3, 9) if s > 0 else (-9, -3)
        t = t.cut(boxX(50, 92, y0, y1, -3.5, 3.5).edges("|Y").fillet(3.4))   # janela 42 x 7 mm, alinhada com os sensores
    t = t.cut(boxX(-1, 3, -0.75, 0.75, 7, 9))                                  # marca de alinhamento: fica para cima
    return t
