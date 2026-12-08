# Firmware e simulação do console ESWT (PMR3540)

## firmware/ (MicroPython, Raspberry Pi Pico)
- `eswt_fw.py`: firmware completo (disparo, medição de velocidade, malha de dose, interlocks, limitação térmica, HX711).
- `calib.py`: tabelas por corrente de referência (atraso de corte, velocidade, dose). Hoje vêm do modelo; trocar pelas medidas dos ensaios 4 e 10.
- `main.py`: inicia o laço principal.

Para gravar: instalar o MicroPython no Pico e copiar os três arquivos com o Thonny (ou `mpremote cp`).
Faltam a interface (TFT e encoder) e o registro pela UART.

## sim/ (Python 3 no computador)
- `planta.py`: modelo físico (LM311 com histerese, meia-ponte, capacitor, L(x), mola, impacto, sensores, HX711, NTC, térmica).
- `mocks.py`: substitutos de `machine`, `time` e `micropython`; carrega o firmware sem alterar nenhuma linha.
- `gen_calib.py`: gera `firmware/calib.py` com a regra de corte (corrente zera 1 mm antes do centro).
- `cen_abcd.py`: cenários A (um disparo), B (precisão do corte), C (malha de dose), D (interlocks). Saída em `abcd.json`.
- `cen_term.py 0|1`: sessão térmica de 600 s com ventilador funcionando (0) ou quebrado (1).

Requer numpy. Exemplo: `cd sim && python3 gen_calib.py && python3 cen_abcd.py`.

## figs/
Scripts das figuras da apresentação.
