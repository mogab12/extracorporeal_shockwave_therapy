# 2. Projeto eletrônico (projeto final)

Não há PCB desenhada: o circuito está nos esquemas abaixo e no documento de circuitos equivalentes. O layout de placa de trilhas do protótipo (`../prototipo/2_projeto_eletronico`) usa a mesma topologia de potência e pode servir de base para a PCB.

| Arquivo | Conteúdo |
|---|---|
| `Circuitos_Equivalentes_v4.pdf` | Circuitos equivalentes do console, modos da meia-ponte, domínios elétrico/magnético/mecânico |
| `figuras/fig01_balanco_de_energia.png` | Para onde vai a energia de um disparo |
| `figuras/fig08_circuito_magnetico.png` | Sem carcaça (ΔL/L₀ ≈ 1) × com carcaça (ΔL/L₀ ≈ 3) |
| `figuras/fig09_eficiencia_x_fechamento.png` | Eficiência e energia por disparo × fechamento do circuito magnético |
| `figuras/fig10_esquema_de_potencia.png` | Esquema: fonte, banco, meia-ponte assimétrica, shunt, LM311, IR2110, Pico |
| `figuras/fig11_modos_da_meia_ponte.png` | Magnetização, roda livre e desmagnetização |
| `figuras/fig12_varredura_tensao.png` | Energia e dose × tensão do barramento |
| `figuras/fig13_energia_ideal_x_real.png` | Efeito dos valores reais de componentes |
| `figuras/fig15_laco_de_corrente.png` | Laço analógico de corrente (nível 1) |

## Circuito em resumo

- **Fonte:** CA/CC médica 24 V, 2 × MOPP (MPM-30-24). Banco 2 × 4700 µF / 35 V; resistor de descarga e relé K1.
- **Potência:** meia-ponte assimétrica com S1 e S2 (MOSFETs) e D1, D2 (MUR860). Liga as duas chaves para magnetizar, só uma para roda livre, nenhuma para desmagnetizar (a corrente volta ao banco).
- **Laço de corrente (hardware):** shunt de 25 mΩ (4 × 0,10 Ω / 5 W em paralelo) → amplificador → comparador LM311 com histerese (±0,5 A) → IR2110 → S1. Comuta a cada 100–300 µs, rápido demais para software.
- **Referência:** o Pico gera I_set (DAC/PWM filtrado) e lê os sensores.

## Sensores

| Sensor | Grandeza | Uso |
|---|---|---|
| Shunt 25 mΩ | Corrente na bobina (0–20 A) | Laço de corrente, sobrecorrente |
| TCRT5000 (×2) | Passagem do projétil | Instante de corte, velocidade de impacto, falha de retorno |
| NTC 10 kΩ no enrolamento | Temperatura da bobina | Redução de frequência e bloqueio |
| Divisor no barramento | V_bus | Interlock de carga |
| Célula de carga + HX711 | Força de contato | Só dispara com a ponteira apoiada |

Detalhes, dimensionamento e escolha de componentes: Entrega 2, seções 5 e 6.
