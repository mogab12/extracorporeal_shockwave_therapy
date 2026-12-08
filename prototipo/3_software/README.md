# 3. Software (protótipo)

Repositório: **https://github.com/A_DEFINIR/eswt-pmr3540** (trocar pelo link definitivo)

| Pasta | O que é | Linguagem |
|---|---|---|
| `firmware_prototipo/eswt_proto` | Firmware do protótipo de bancada | Arduino (C++) |
| `cad_parametrico` | Peças da peça de mão e da caixa, geração de STEP/STL/DXF/3MF | Python + CadQuery |
| `placa_trilhas` | Layout da placa de trilhas, verificador de ligações e desenho | Python |

## Firmware do protótipo (`eswt_proto.ino`)

Arduino Uno ou Nano. Abrir na IDE do Arduino, placa "Arduino Uno", gravar pelo USB. Monitor Serial a 115200 baud.

**Pinos**

| Pino | Função |
|---|---|
| D2, D3 | Sensores TCRT5000 A (x = 60 mm) e B (x = 80 mm), por interrupção |
| D4 | Botão da peça de mão (ao GND, pull-up interno) |
| D8 | SD do IRS2110 (HIGH = driver desligado) |
| D9 | HIN + LIN do IRS2110 (pulso da bobina) |
| D13 | LED: aceso = pronto para disparar |
| A0 | Potenciômetro: duração do pulso, 2,0 a 6,5 ms em passos de 0,1 ms |
| A1 | V_bus (divisor 47k/10k) |
| A2 | Piezo |
| A3 | 12 V do driver depois da emergência (divisor 47k/10k) |

**Travas antes de cada disparo:** 12 V do driver ≥ 10,5 V (emergência solta), V_bus ≥ 22 V (banco carregado), 3 s desde o último disparo, e o botão precisa ser solto e apertado de novo.

**Um disparo:** SD em LOW → D9 em HIGH pelo tempo do potenciômetro → D9 em LOW (a corrente volta ao banco pelos diodos) → SD em HIGH. Depois o código mede a velocidade entre os sensores, a energia tirada do banco (½·C·(V₁² − V₂²)), o pico do piezo e imprime (formato da saída; os números são só ilustrativos):

```
Disparo #3 | pulso 4.5 ms | V_bus 24.1 -> 22.3 V | E_banco 0.79 J
   v 2.95 m/s | E_cin 67 mJ | eficiencia 8.5 %
   piezo pico 612 em 31.2 ms | v media no voo ~2.24 m/s
```

**Ajustes no início do arquivo:** `MODO_PLOTTER` (curva do piezo no Serial Plotter), `USAR_SENSORES`, `MODO_BARREIRA` (TCRT frente a frente), `PULSO_MAX_US` (não passar de 6500: acima disso a corrente continua depois do centro da bobina e freia o projétil), `MASSA_KG`, distâncias.

## CAD paramétrico

```
pip install cadquery ezdxf trimesh
python build_mech.py      # STEP, STL, DXF e PDF de desenhos em 1_projeto_mecanico
python make3mf.py         # mesa 1 (peça de mão) em .3mf
python box2.py            # caixa de comando (mesas 2 e 3)
```

As medidas principais estão no topo de `parts.py` (`TUBE_D`, `ROD_Z`, `ROD_D`), em `parts2.py` (uma função por peça) e em `box2.py` (`LI`, `WI`, `HI`: medidas internas da caixa). Coordenadas: X ao longo do eixo do tubo, origem na face da frente da tampa traseira.

## Placa de trilhas

`layout.py` descreve cada componente por (coluna, linha, net). `python check.py` confere se cada net está ligada e se não há curto entre nets; `python render.py` gera o PDF/PNG. Qualquer mudança no layout deve passar pelo `check.py`.

O código do projeto final (simulação, circuitos e firmware do Pico) está em `../../projeto_final/3_software`.
