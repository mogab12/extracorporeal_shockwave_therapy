import trimesh, numpy as np, zipfile, os, cadquery as cq
from parts import sleeve
from parts2 import *
os.makedirs("stl", exist_ok=True); os.makedirs("out", exist_ok=True)
def tm(w, n):
    cq.exporters.export(w, f"stl/{n}.stl", tolerance=0.02, angularTolerance=0.1); return trimesh.load(f"stl/{n}.stl")
Rb = np.array([[0,1,0,0],[0,0,1,0],[1,0,0,0],[0,0,0,1.]])
Rf = np.array([[0,-1,0,0],[0,0,1,0],[-1,0,0,0],[0,0,0,1.]])
Rs = np.array([[-1,0,0,0],[0,0,1,0],[0,1,0,0],[0,0,0,1.]])    # deitada de lado, +Y para cima
def prep(m, R=None):
    m = m.copy()
    if R is not None: m.apply_transform(R)
    m.apply_translation(-m.bounds[0]); return m
c = prep(tm(rear_cap(), "1"), Rf)
g = prep(tm(grip(), "2"), Rs)
a = prep(tm(bobbin_a(), "3"), Rb); b = prep(tm(bobbin_b(), "4"), Rb)
s1 = prep(tm(sensor_support(60), "5a"), Rb); s2 = prep(tm(sensor_support(80), "5b"), Rb)
f = prep(tm(front_cap(), "6"), Rb)
tb = prep(tm(printed_tube(), "7"), Rb)
sl = {L: prep(tm(sleeve(L), f"8_{L}")) for L in (7, 10, 8)}
parts = [("1 Tampa traseira", c), ("2 Empunhadura", g), ("3 Carretel flange A + nucleo", a), ("4 Carretel flange B", b),
         ("5 Suporte sensores 60 mm", s1), ("5 Suporte sensores 80 mm", s2), ("6 Tampa dianteira", f), ("7 Tubo com janelas", tb)]
for n, m in parts: print(n, m.extents.round(1), m.is_watertight)
pos = {"1 Tampa traseira": (72, 0), "2 Empunhadura": (0, 0), "3 Carretel flange A + nucleo": (72, 72),
       "4 Carretel flange B": (72, 134), "5 Suporte sensores 60 mm": (144, 0), "5 Suporte sensores 80 mm": (192, 0),
       "6 Tampa dianteira": (144, 66), "7 Tubo com janelas": (218, 66)}
items = [(n, m, *pos[n]) for n, m in parts]
k = 0
for L in (7, 10, 8):
    for j in range(2):
        items.append((f"8 Espacador M4 {L} mm", sl[L], 144 + k * 12, 145)); k += 1
mn = np.min([[x, y] for _, m, x, y in items], 0); mx = np.max([[x + m.extents[0], y + m.extents[1]] for _, m, x, y in items], 0)
off = 128 - (mn + mx) / 2; print("placa:", (mx - mn).round(0))
objs, build = [], []
for i, (n, m, x, y) in enumerate(items, 1):
    v = "".join(f'<vertex x="{p[0]:.4f}" y="{p[1]:.4f}" z="{p[2]:.4f}"/>' for p in m.vertices)
    t = "".join(f'<triangle v1="{p[0]}" v2="{p[1]}" v3="{p[2]}"/>' for p in m.faces)
    objs.append(f'<object id="{i}" name="{n}" type="model"><mesh><vertices>{v}</vertices><triangles>{t}</triangles></mesh></object>')
    build.append(f'<item objectid="{i}" transform="1 0 0 0 1 0 0 0 1 {x+off[0]:.3f} {y+off[1]:.3f} 0" printable="1"/>')
model = ('<?xml version="1.0" encoding="UTF-8"?>\n<model unit="millimeter" xml:lang="pt-BR" xmlns="http://schemas.microsoft.com/3dmanufacturing/core/2015/02">'
         '<metadata name="Title">ESWT_peca_de_mao</metadata><resources>' + "".join(objs) + '</resources><build>' + "".join(build) + '</build></model>')
with zipfile.ZipFile("out/ESWT_peca_de_mao.3mf", "w", zipfile.ZIP_DEFLATED) as z:
    z.writestr("[Content_Types].xml", '<?xml version="1.0" encoding="UTF-8"?>\n<Types xmlns="http://schemas.openxmlformats.org/package/2006/content-types"><Default Extension="rels" ContentType="application/vnd.openxmlformats-package.relationships+xml"/><Default Extension="model" ContentType="application/vnd.ms-package.3dmanufacturing-3dmodel+xml"/></Types>')
    z.writestr("_rels/.rels", '<?xml version="1.0" encoding="UTF-8"?>\n<Relationships xmlns="http://schemas.openxmlformats.org/package/2006/relationships"><Relationship Target="/3D/3dmodel.model" Id="rel0" Type="http://schemas.microsoft.com/3dmanufacturing/2013/01/3dmodel"/></Relationships>')
    z.writestr("3D/3dmodel.model", model)
sc = trimesh.load("out/ESWT_peca_de_mao.3mf"); print(len(sc.geometry), sc.bounds.round(1).tolist())
