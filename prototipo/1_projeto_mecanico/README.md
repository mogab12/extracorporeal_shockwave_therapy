# 1. Projeto mecânico (protótipo)

| Arquivo / pasta | Conteúdo |
|---|---|
| `desenhos_mecanicos.pdf` | Uma folha por peça: vistas de frente, superior e lateral, dimensões externas, material e quantidade |
| `DXF/` | As mesmas vistas em DXF 1:1 (mm), camadas VISIVEL, OCULTA e TEXTO. Abre no AutoCAD, LibreCAD e DraftSight; para salvar como .dwg, abrir no AutoCAD (ou ODA File Converter) e "Salvar como" |
| `CAD_STEP/` | Sólidos exatos de cada peça e a montagem da peça de mão (`M00`), para SolidWorks, Fusion, Inventor ou FreeCAD |
| `STL/` | Malhas das peças, para fatiar avulsas |
| `impressao_3MF/` | Mesas prontas para a Bambu Lab: 1 peça de mão (14 objetos), 2 base da caixa, 3 tampa da caixa |
| `roteiro_montagem_eswt.pdf` | Passo a passo com imagens, checklist de impressão e testes mecânicos |

## Peças

| Código | Peça | Fabricação | Qtd |
|---|---|---|---|
| M01 | Tampa traseira (ímã, porcas M4, respiro) | PETG | 1 |
| M02 | Empunhadura (botão, passagem dos cabos) | PETG | 1 |
| M03, M04 | Carretel: flange A + núcleo, flange B | PETG 100% | 1 + 1 |
| M05, M06 | Suportes dos sensores (x = 60 e 80 mm) | PETG | 1 + 1 |
| M07 | Tampa dianteira (transmissor, piezo, porcas M4) | PETG | 1 |
| M08 | Tubo-guia Ø15,9 / Ø10,4 × 115 mm com janelas | PETG, brim | 1 |
| M09–M11 | Espaçadores das barras M4 (7, 10 e 8 mm) | PETG | 2 de cada |
| M12 | Projétil Ø10 × 25 mm, chanfro 0,5 mm | Aço 1020/1045 | 2 |
| M13 | Transmissor: corpo Ø10 × 20 + nariz Ø7,5 × 15, canal do O-ring 1,5 × 0,7 mm a 5,2 mm do degrau | Aço 1045 | 1 |
| M14, M15 | Caixa de comando: base e tampa (227 × 187 × 60 mm) | PETG | 1 + 1 |

Comprados: barra roscada M4 (2 × 132 mm), 4 porcas M4, 2 parafusos M3 × 16, ímã 5 × 1,5 mm, O-ring, ponteira de borracha, bobina de 200 espiras AWG 18.

**Impressão:** PETG, bico 0,4 mm, 4 perímetros, 40% de preenchimento (carretel 100%), sem suportes. Peça de mão ~465 g / 14–16 h; base ~10 h; tampa ~5 h.

As medidas detalhadas (furos, encaixes) estão nos arquivos STEP e nos scripts de `3_software/cad_parametrico`, que geram todas as peças.
