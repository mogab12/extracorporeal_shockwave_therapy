# Projeto final

Aparelho projetado na Entrega 2 (`5_adicionais/relatorios/PMR3540_Entrega_2.pdf`). Nada desta pasta foi fabricado: os números vêm do modelo e precisam dos ensaios de bancada para ser confirmados.

## Arquitetura

- **Console:** fonte CA/CC médica 24 V (MPM-30-24, 2 × MOPP), banco 2 × 4700 µF, meia-ponte assimétrica (2 MOSFETs + 2 MUR860), comparador LM311 com histerese, driver IR2110, Raspberry Pi Pico, tela e encoder.
- **Peça de mão:** bobina de 200 espiras AWG 18 com carcaça e polos de aço 1020, tubo-guia Ø12, projétil de aço temperado Ø12 × 8 mm (7 g), mola de tração não magnética (k = 6 N/m), transmissor Ø12 × 30 mm, ponteiras de Ø6 a Ø25 mm, sensor óptico, NTC e ventilador. ~0,5 kg.
- **Suporte (opcional):** braço articulado passivo com célula de carga.

## Números da configuração adotada (simulação)

| Grandeza | Valor |
|---|---|
| Barramento | 24 V |
| Corrente de referência | 18,2 A (banda ±0,5 A) |
| Corte da corrente | 7 a 7,5 mm antes do centro da bobina |
| Velocidade de impacto | 6,95 m/s |
| Energia por disparo (barramento → projétil → tecido) | 1,29 J → 0,17 J → 0,06 J |
| Frequência máxima mecânica | 16,6 Hz (meta 15 Hz) |
| Pulso no tecido | ~3,2 µs, ~10 MPa |
| Orçamento da configuração recomendada | R$ 2.190 (59% ainda estimado) |

## Pastas

| Pasta | Conteúdo |
|---|---|
| [`1_projeto_mecanico`](1_projeto_mecanico/README.md) | Corte cotado da peça de mão, componentes e massas, estudo do movimento, mola, impacto |
| [`2_projeto_eletronico`](2_projeto_eletronico/README.md) | Circuito magnético, esquema de potência, modos da meia-ponte, laço de corrente, sensores, circuitos equivalentes |
| [`3_software`](3_software/README.md) | Simulação acoplada (v6), circuitos (v4), firmware MicroPython do Pico com simulação, modelo de equações |
| [`4_licoes_e_ideias`](4_licoes_e_ideias/README.md) | Hipóteses a medir, plano de ensaios, próximos passos |
| [`5_adicionais`](5_adicionais/README.md) | Entregas 1 e 2, apresentações, pôster, orçamento, referências, estudo técnico, entrevista |
