# Layout em placa de trilhas verticais (colunas = trilhas). Coordenadas (col, lin), 1 = canto superior esquerdo.
NC, NR = 34, 60
# componentes: nome, tipo, [(col,lin,net,pino)], rótulo
C = []
def add(name, kind, pins, label=""):
    C.append(dict(name=name, kind=kind, pins=pins, label=label))

# ---------- potência (esquerda) ----------
for i, r in enumerate((8, 17, 26, 35)):
    add(f"C{i+1}", "ecap_big", [(2, r, "GND", "−"), (5, r, "VBUS", "+")], "4700 µF 35 V")
add("R2", "res_stand", [(2, 40, "GND", ""), (5, 40, "VBUS", "")], "2,2 kΩ 3 W")
add("Q1", "to220", [(4, 43, "G1", "G"), (5, 43, "VBUS", "D"), (6, 43, "A", "S")], "IRL1404 (S1)")
add("D1", "to220d", [(6, 47, "A", "K"), (8, 47, "GND", "A")], "MUR860 (D1)")
add("D2", "to220d", [(5, 51, "VBUS", "K"), (7, 51, "B", "A")], "MUR860 (D2)")
add("Q2", "to220", [(6, 55, "G2", "G"), (7, 55, "B", "D"), (8, 55, "GND", "S")], "IRL1404 (S2)")
add("R3", "res_stand", [(6, 49, "A", ""), (8, 49, "GND", "")], "10 kΩ")
# ---------- driver ----------
# IRS2110: pinos 14..8 na linha 44 (cols 10..16), pinos 1..7 na linha 47
top = {14: "NC14", 13: "GND", 12: "IN", 11: "SD", 10: "IN", 9: "5V", 8: "NC8"}
bot = {1: "LO", 2: "GND", 3: "12VD", 4: "NC4", 5: "A", 6: "VB", 7: "HO"}
pins = [(10 + (14 - p), 44, n, str(p)) for p, n in top.items()] + [(10 + (p - 1), 47, n, str(p)) for p, n in bot.items()]
add("U1", "dip14", pins, "IRS2110")
add("C5", "ecap_small", [(15, 50, "VB", "+"), (14, 50, "A", "−")], "1 µF")
add("D3", "diode", [(12, 52, "12VD", "A"), (15, 52, "VB", "K")], "1N4148")
add("R4", "res", [(9, 53, "G1", ""), (16, 53, "HO", "")], "10 Ω")
add("R5", "res", [(6, 57, "G2", ""), (10, 57, "LO", "")], "10 Ω")
# ---------- regulador ----------
add("U2", "to220", [(18, 52, "VBUS", "E"), (19, 52, "GND", "G"), (20, 52, "12VR", "S")], "LM7812")
add("C6", "ecap_small", [(18, 55, "VBUS", "+"), (19, 55, "GND", "−")], "1 µF")
add("C7", "ecap_small", [(20, 57, "12VR", "+"), (19, 57, "GND", "−")], "1 µF")
# ---------- sinais (topo, cols 11..27) ----------
hdr = [(11, "GND"), (12, "IN"), (13, "SD"), (14, "IN"), (15, "5V"), (16, "SA"), (17, "SB"), (18, "BTN"), (19, "A0"), (20, "ABUS"), (21, "PZA"), (22, "A12")]
add("J6", "header", [(c, 3, n, l) for (c, n), l in zip(hdr, ["GND", "D9", "D8", "D9", "5V", "D2", "D3", "D4", "A0", "A1", "A2", "A3"])], "Arduino")
add("R6", "res_stand", [(13, 7, "SD", ""), (15, 7, "5V", "")], "10 kΩ")          # pull-up SD
add("R7", "res_stand", [(11, 9, "GND", ""), (12, 9, "IN", "")], "10 kΩ")   # pull-down D9
add("R8", "res_stand", [(15, 12, "5V", ""), (16, 12, "SA", "")], "10 kΩ")
add("R9", "res_stand", [(15, 15, "5V", ""), (17, 15, "SB", "")], "10 kΩ")
add("R10", "res", [(20, 9, "ABUS", ""), (24, 9, "GND", "")], "10 kΩ")
add("R11", "res", [(20, 12, "ABUS", ""), (25, 12, "VBUS", "")], "47 kΩ")
add("R12", "res_stand", [(22, 18, "A12", ""), (24, 18, "GND", "")], "10 kΩ")
add("R13", "res", [(22, 21, "A12", ""), (26, 21, "12VD", "")], "47 kΩ")
add("R14", "res", [(24, 27, "GND", ""), (27, 27, "PZ", "")], "1 MΩ")
add("R15", "res", [(21, 30, "PZA", ""), (27, 30, "PZ", "")], "10 kΩ")
add("D4", "diode_stand", [(21, 33, "PZA", "A"), (23, 33, "5V", "K")], "1N4148")
add("D5", "diode", [(24, 36, "GND", "A"), (21, 36, "PZA", "K")], "1N4148")

# fios na face dos componentes: (c1,l1,c2,l2,tipo)  tipo: 'w' fino isolado, 'W' grosso 1,5 mm²
L = [
 (12, 5, 14, 5, "w"),          # D9 nas duas entradas HIN/LIN
 (11, 4, 24, 4, "w"),          # GND para a coluna 24
 (15, 6, 23, 6, "w"),          # 5V para a coluna 23
 (5, 38, 25, 38, "w"),         # VBUS para o divisor (col 25)
 (12, 58, 26, 40, "w"),        # 12V_drv para o divisor (col 26)
 (5, 41, 18, 49, "w"),         # VBUS para o LM7812
 (11, 50, 19, 50, "w"),        # GND para o LM7812
 (9, 42, 4, 42, "w"),          # gate S1
 (14, 49, 6, 48, "w"),         # VS -> nó A
 (8, 58, 2, 58, "W"),          # GND de potência
 (11, 56, 8, 57, "w"),         # GND do driver no GND de potência
]
# trilhas reforçadas com fio de cobre nu soldado por baixo: (col, lin_ini, lin_fim)
REF = [(2, 3, 58), (5, 3, 51), (6, 43, 47), (7, 51, 55), (8, 47, 58)]
CUT = [(4, 41), (4, 45), (6, 41), (6, 50), (7, 49), (7, 57), (8, 45), (9, 40), (9, 54)]
for c in (10, 12, 13, 14, 15, 16): CUT.append((c, 45))
CUT += [(c, 41) for c in (16, 17, 18, 19, 20, 21, 22, 23, 24, 25, 26, 27)]
CUT += [(10, 59), (12, 59), (14, 53), (15, 53), (16, 55), (18, 59), (19, 59), (20, 59)]
# pontos de fio para fora da placa: (col, lin, rótulo, net, grosso?)
EXT = [
 (2, 3, "0 V da fonte", "GND", True), (5, 3, "+24 V (depois do 33 Ω)", "VBUS", True),
 (6, 45, "Bobina A (Mike 1)", "A", True), (7, 53, "Bobina B (Mike 2)", "B", True),
 (20, 58, "Emergência NF (entrada)", "12VR", False), (12, 57, "Emergência NF (saída)", "12VD", False),
 (23, 24, "Cabo: 5 V", "5V", False), (24, 24, "Cabo: GND + malha", "GND", False), (16, 24, "Cabo: sensor A", "SA", False),
 (17, 24, "Cabo: sensor B", "SB", False), (18, 24, "Cabo: botão", "BTN", False), (27, 24, "Cabo: piezo", "PZ", False),
 (23, 39, "Pot: ponta 5 V", "5V", False), (19, 39, "Pot: cursor", "A0", False), (24, 39, "Pot: ponta GND", "GND", False),
]
