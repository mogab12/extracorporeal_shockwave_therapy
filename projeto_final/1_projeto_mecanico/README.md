# 1. Projeto mecânico (projeto final)

O projeto final ainda **não tem modelo CAD 3D**: existe o corte longitudinal cotado, gerado de forma paramétrica com as mesmas variáveis da simulação (`3_software/simulacao_v6`). Modelar a peça de mão em 3D a partir dele é o primeiro passo da parte mecânica. O CAD do protótipo (`../prototipo/1_projeto_mecanico`) serve de ponto de partida para o corpo em PETG.

## Figuras

| Arquivo | Conteúdo |
|---|---|
| `figuras/fig02_corte_longitudinal_peca_de_mao.png` | Corte cotado: bobina, carcaça, tubo-guia, projétil, mola, transmissor, ponteira, sensores, respiros |
| `figuras/fig03_diagramas_corpo_livre.png` | Diagramas de corpo livre nas 4 fases: aceleração, voo livre, impacto, retorno |
| `figuras/fig04_estudo_do_movimento.png` | Corrente, força, posição e velocidade num ciclo |
| `figuras/fig05_rigidez_da_mola.png` | Frequência máxima e energia por disparo em função de k |
| `figuras/fig06_modelo_do_impacto.png` | Impacto projétil–transmissor e transmissão ao tecido |
| `figuras/fig07_EFD_x_profundidade.png` | Queda da densidade de energia com a profundidade, por ponteira |
| `figuras/fig19_ensaio_Lx.png` | Montagem do ensaio 1 (medir L(x) com LCR) |

## Componentes da peça de mão

| Componente | Material e dimensões | Massa estimada |
|---|---|---|
| Bobina | 200 espiras AWG 18 (15,1 m), Ø13/Ø35 × 30 mm | ≈ 110 g |
| Carcaça e polos | Aço 1020 usinado (casco e flanges), ≈ 28 cm³ | ≈ 220 g |
| Corpo | PETG impresso, casca com empunhadura | ≈ 80 g |
| Projétil | Aço temperado, Ø12 × 8 mm | 7 g |
| Tubo-guia, transmissor e ponteira | Latão e aço; transmissor Ø12 × 30 mm; ponteiras Ø6 a Ø25 mm | ≈ 50 g |
| Ventilador, NTC, sensor óptico, conector | Itens de prateleira | ≈ 25 g |
| **Total (sem cabo)** | | **≈ 0,5 kg** |

## Parâmetros principais

- Tubo-guia: diâmetro interno 12 mm; curso do projétil 60 mm (centro de −25 a +35 mm, x = 0 no centro da bobina).
- Mola de tração: k = 6 N/m, pré-carga 0,1 N, **não magnética** (inox austenítico ou bronze), presa na tampa traseira. Retorno em 46 ms.
- Respiros nos dois lados do tubo, para evitar colchão de ar à frente e vácuo atrás do projétil.
- Comprimento total ~200 mm, diâmetro externo ~58 mm.

Detalhes, equações e esforços máximos: Entrega 2, seções 3 e 4.
