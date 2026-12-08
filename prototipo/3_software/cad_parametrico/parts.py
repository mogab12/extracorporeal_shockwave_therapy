import cadquery as cq, math
PW, PH, PR = 40.0, 60.0, 6.0
ROD_Z, ROD_D = 23.0, 4.5
TUBE_D = 16.4
def cylX(x0, x1, d, y=0.0, z=0.0):
    return cq.Workplane("YZ", origin=(x0, 0, 0)).center(y, z).circle(d / 2).extrude(x1 - x0)
def tearX(x0, x1, d, z=0.0):
    # furo ao longo de X com ponta de 45° para +Y (peça impressa deitada de lado)
    r = d / 2; a = r / math.sqrt(2)
    c = cylX(x0, x1, d, 0, z)
    t = cq.Workplane("YZ", origin=(x0, 0, 0)).polyline([(a, z + a), (a, z - a), (r * math.sqrt(2), z)]).close().extrude(x1 - x0)
    return c.union(t)
def boxX(x0, x1, y0, y1, z0, z1):
    return cq.Workplane("XY").box(x1 - x0, y1 - y0, z1 - z0, centered=False).translate((x0, y0, z0))
def plate(x0, x1, w=PW, h=PH):
    p = cq.Workplane("YZ", origin=(x0, 0, 0)).rect(w, h).extrude(x1 - x0).edges("|X").fillet(PR)
    for z in (ROD_Z, -ROD_Z):
        p = p.cut(cylX(x0 - 1, x1 + 1, ROD_D, 0, z))
    return p
def prismXZ(pts, half, spline=None):
    return cq.Workplane("XZ").polyline(pts).close().extrude(half, both=True)

# 1) Tampa traseira + empunhadura com apoio curvo para a mão (impressa deitada de lado)
GW = 15.0     # meia largura (Y)
RAKE = 20.0   # recuo do pé da empunhadura em 98 mm de altura
def gx(xtop, z):  # borda inclinada da empunhadura
    return xtop - RAKE * (-30 - z) / 98.0
def rear_grip():
    w = cq.Workplane("XZ")
    front = [(12, -26), (14.5, -36), (gx(21.5, -48), -48), (gx(23.5, -78), -78), (gx(22, -108), -108), (gx(24.5, -122), -122), (gx(21, -128), -128)]
    back = [(gx(-16, -124), -124), (gx(-13.5, -100), -100), (gx(-13, -72), -72), (gx(-15, -54), -54), (-21, -38), (-27, -26),
            (-36, -16), (-45, -9), (-47.5, 0), (-41, 8.5), (-28, 13), (-16, 17), (-12, 22)]
    body = (w.moveTo(-12, 30).lineTo(12, 30).lineTo(12, -18).spline(front, includeCurrent=True)
            .lineTo(gx(-12, -128), -128).spline(back, includeCurrent=True).close().extrude(GW, both=True))
    for r in (6, 4, 3):
        try:
            body = body.edges("|Y").fillet(r); break
        except Exception as e:
            print("fillet |Y", r, "falhou")
    for r in (4.5, 3.5, 2.5):
        try:
            body = body.faces(">Y or <Y").edges().fillet(r); print("borda", r); break
        except Exception as e:
            print("fillet faces", r, "falhou")
    p = body
    p = p.cut(tearX(0, 13, TUBE_D))                        # soquete do tubo, 12 mm
    p = p.cut(boxX(-2.6, -0.9, -2.65, GW + 1, -2.65, 2.65).union(cylX(-2.6, -0.9, 5.3)))  # ímã entra por cima, parede de 1 mm
    p = p.cut(cylX(-8, 1, 2.0, 0, 4.8)).cut(cq.Workplane("XZ").center(-7, 4.8).circle(1.0).extrude(-(GW + 1)))  # respiro
    for z in (ROD_Z, -ROD_Z):
        p = p.cut(tearX(-13 if z > 0 else -10, 13, ROD_D, z))
        p = p.cut(boxX(-9.6, -6.2, -4.3, GW + 1, z - 3.7, z + 3.7))   # porca M4 presa, entra por cima
    ch = (cq.Workplane("XZ").polyline([(gx(18, -34), -34), (gx(2, -34), -34), (gx(2, -140), -140), (gx(18, -140), -140)])
          .close().extrude(7, both=True))
    p = p.cut(ch)                                          # canal dos cabos, sai por baixo
    p = p.cut(tearX(10, 26, 10.0, -38))                    # entrada dos fios
    p = p.cut(tearX(8, 26, 12.3, -60))                     # botão PBS-33B
    return p

def bobbin_a():
    p = plate(12, 15).union(cylX(15, 48, 18.8))
    p = p.cut(cylX(11, 49, TUBE_D)).cut(cylX(11, 16, 2.0, 10.6, 0))
    return p
def bobbin_b():
    return plate(45, 48).cut(cylX(44, 49, 19.1)).cut(cylX(44, 49, 2.0, 17.6, 0))
def sensor_support(xc):
    x0, x1 = xc - 5, xc + 5
    p = plate(x0, x1).cut(cylX(x0 - 1, x1 + 1, TUBE_D))
    for s in (1, -1):
        y0, y1 = (9.4, 21) if s > 0 else (-21, -9.4)
        p = p.cut(boxX(xc - 3.0, xc + 3.0, y0, y1, -5.2, 5.2))
        ys0, ys1 = (0, 9.5) if s > 0 else (-9.5, 0)
        p = p.cut(boxX(xc - 0.75, xc + 0.75, ys0, ys1, -5.2, 5.2))
    return p
def front_cap():
    p = plate(103, 120)
    p = p.union(boxX(91, 120, -17, 17, 29, 33).edges("|Z and <X").fillet(3))
    p = p.cut(cylX(102, 115, TUBE_D)).cut(cylX(114, 121, 8.4))
    p = p.cut(cq.Workplane("XY", origin=(0, 0, 32.4)).center(105.5, 0).circle(13.8).extrude(1))
    p = p.cut(boxX(96, 100, -2, 2, 28, 34))
    return p
def sleeve(L):
    return cq.Workplane("XY").circle(4.0).circle(ROD_D / 2 + 0.05).extrude(L)
