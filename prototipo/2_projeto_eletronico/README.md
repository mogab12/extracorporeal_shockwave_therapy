# 2. Projeto eletrônico (protótipo)

| Arquivo | Conteúdo |
|---|---|
| `circuito_eletronica_prototipo.pdf` | Esquemas: potência (banco + meia-ponte assimétrica), comando (Arduino + IRS2110 + emergência), sensores da peça de mão |
| `placa_trilhas_eswt.pdf` / `.png` | Posição de cada componente na placa de trilhas (34 × 60 furos usados), cortes, jumpers, reforços e fios para fora (E1–E15). |
| `lista_materiais.pdf` | Lista de materiais da eletrônica e da mecânica comprada |
| `lista_compras_mult.xlsx` | Links usados na compra (Mult Comercial) |

Não foi feita PCB de fábrica: o protótipo usa placa de trilhas (veroboard) de ~10 × 20 cm. O esquema e a netlist do layout (`3_software/placa_trilhas/layout.py`) servem de ponto de partida para uma PCB no KiCad.

## Circuito em resumo

- **Potência:** fonte 24 V → resistor 33 Ω 10 W → banco 4 × 4700 µF/35 V (R2 2,2 kΩ de descarga). Meia-ponte assimétrica: S1 (IRL1404) liga o nó A ao +24 V, S2 (IRL1404) liga o nó B ao GND, bobina entre A e B. No desligamento, D1 e D2 (MUR860) devolvem a energia da bobina ao banco.
- **Comando:** Arduino D9 nas entradas HIN e LIN do IRS2110 (as duas chaves ligam juntas), D8 no SD (pull-up: driver desligado por padrão). Bootstrap C5 1 µF + D3. 12 V do driver vem de um LM7812 e passa pelo botão de emergência NF: apertar corta o driver.
- **Medidas:** divisores 47k/10k leem V_bus (A1) e o 12 V do driver (A3); potenciômetro em A0 define o pulso (2 a 6,5 ms); TCRT5000 em D2/D3 medem velocidade; piezo em A2 (1 MΩ, 10 kΩ em série e grampo com 1N4148).

## Cuidados

- Aba metálica dos TO-220: dreno (IRL1404), catodo (MUR860), GND (LM7812). Abas não podem se encostar; não usar dissipador comum.
- Primeiro teste sempre sem os 24 V: só 12 V e Arduino, osciloscópio nos gates.
- Malha do cabo manga ligada só no GND da placa.
