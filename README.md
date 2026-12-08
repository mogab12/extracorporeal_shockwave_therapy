# ESWT radial eletromagnética: documentação do projeto

PMR3540 Robótica Médica, EPUSP, 2026. Equipe: Carine Guzzi Santos, Gabriel Cordeiro Caram, Heitor Massaru Hirano, Henrique Zenga Carrenho, Larissa de Souza Fontes. Professores: Arturo Forner Cordero e Oswaldo Horikawa.

Repositório: **https://github.com/mogab12/extracorporeal_shockwave_therapy**

Aparelho de terapia por ondas de pressão radiais em que uma bobina acelera um projétil de aço contra um transmissor, no lugar do compressor dos aparelhos pneumáticos.

## Pastas

| Pasta | O que é |
|---|---|
| [`projeto_final/`](projeto_final/README.md) | O aparelho projetado (Entrega 2): carcaça magnética de aço, controle de corrente por histerese, mola de retorno, 15 Hz, Raspberry Pi Pico. Modelo, simulações, circuitos, firmware simulado, orçamento e plano de ensaios |
| [`prototipo/`](prototipo/README.md) | O protótipo de bancada construído: peça de mão em PETG, bobina aberta, pulso de tempo fixo, Arduino. Tudo para fabricar e montar |

As duas pastas seguem a mesma organização:

| Subpasta | Conteúdo |
|---|---|
| `1_projeto_mecanico` | Desenhos, CAD e montagem |
| `2_projeto_eletronico` | Esquemas, placa e lista de materiais |
| `3_software` | Firmware e código de simulação, documentados |
| `4_licoes_e_ideias` | O que aprendemos e o que falta fazer |
| `5_adicionais` | Relatórios, apresentações, pôster, referências, vídeos |

## Projeto final × protótipo

| | Projeto final | Protótipo |
|---|---|---|
| Atuador | Bobina com carcaça de aço 1020 (~18% de eficiência) | Bobina aberta em carretel impresso (~7%) |
| Controle | Corrente regulada por histerese (~18 A), corte pela posição; Raspberry Pi Pico | Pulso de tempo fixo (2 a 6,5 ms) pelo potenciômetro; Arduino |
| Retorno | Mola de tração, até 15 Hz | Gravidade e ímã, 1 disparo a cada 3 s |
| Impacto | ~7 m/s (simulado) | até ~4 m/s |
| Projétil | Aço temperado Ø12 × 8 mm | Aço Ø10 × 25 mm |
| Sensores | Corrente, posição, força de contato, temperatura | 2 ópticos de velocidade, piezo, tensão do banco |
| Situação | Projetado e simulado; CAD 3D e ensaios pendentes | Fabricado e em montagem |
