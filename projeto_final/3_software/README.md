# 3. Software (projeto final)

Repositório: **https://github.com/A_DEFINIR/eswt-pmr3540** (trocar pelo link definitivo)

| Pasta / arquivo | O que é | Linguagem |
|---|---|---|
| [`firmware_pico/`](firmware_pico/README.md) | Firmware do console para o Raspberry Pi Pico e a simulação que roda esse firmware sem hardware | MicroPython + Python |
| [`simulacao_v6/`](simulacao_v6/README.md) | Modelo acoplado do disparo, configurações, orçamento e figuras da Entrega 2 | Python |
| [`circuitos_v4/`](circuitos_v4/README.md) | Esquemas e simulações de circuito | Python + schemdraw |
| `Modelo_Equacoes_Parametros_Simulacao_v3.pdf` | Equações, parâmetros e hipóteses do modelo | — |
| `ESWT_radial_microcontrolador_cabeamento_e_firmware.pdf` | Pinagem do Pico, cabeamento do console e estrutura do firmware | — |
| `figuras/fig14_arquitetura_de_controle.png` | Arquitetura hierárquica em 4 níveis | — |
| `figuras/fig16_EFD_x_corrente.png` | Dose na face da ponteira × corrente de referência | — |

## Controle em 4 níveis

| Nível | Onde roda | Escala | Função |
|---|---|---|---|
| 1 · Corrente | Hardware (LM311 + IR2110) | µs | Mantém a corrente em I_set ± 0,5 A |
| 2 · Sequência do disparo | Pico | ms | Magnetiza, regula, corta na posição s_cut, desmagnetiza, espera o retorno |
| 3 · Dose | Pico | a cada disparo | Converte a dose em I_set pela tabela da ponteira; corrige pela velocidade medida |
| 4 · Supervisório | Pico | ~10 Hz | Interlocks, limite térmico, contador de pulsos, registro, interface |

**Um disparo só acontece com tudo verdadeiro:** pedal pressionado; força de contato na faixa; emergência e botão do paciente liberados; V_bus acima do mínimo; bobina abaixo do limite de temperatura; projétil detectado em repouso; contador da sessão abaixo do limite.

## O que falta

- Interface (tela TFT e encoder) e registro pela UART no firmware.
- Trocar as tabelas de `firmware/calib.py`, hoje geradas pelo modelo, pelas medidas dos ensaios 4 e 10.
