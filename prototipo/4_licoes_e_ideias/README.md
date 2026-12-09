# 4. Lições e ideias (protótipo)

## Ideias para continuar

| Ideia | Ganho esperado | Referência |
|---|---|---|
| Controle de corrente por histerese (shunt + LM311) e corte pela posição | Dose repetível; mesma energia com o banco mais descarregado | `projeto_final`, Entrega 2, seção 5.2 e ensaio 10 |
| Carcaça magnética de aço 1020 (ou eletroduto + arruelas) | Eficiência de ~7% para ~18% (ΔL/L₀ ≥ 3) | `projeto_final`, Entrega 2, seção 5.1 e ensaio 1 |
| Mola de retorno de tração | Até 15 Hz, sem depender da gravidade | `projeto_final`, Entrega 2, ensaio 7 |
| Medir L(x) da bobina com LCR | Validar o modelo antes de mudar o atuador | Ensaio 1 |
| Sensor de força de contato (célula de carga) | Só dispara com a ponteira apoiada | `projeto_final`, Entrega 2, seção 6.2 |
| Extensômetro no transmissor e hidrofone | Medir a onda de pressão (τ, EFD), não só a velocidade | Ensaios 5 e 6 |
| PCB no KiCad a partir do esquema | Montagem mais rápida e menos erros que placa de trilhas | `2_projeto_eletronico` |
| Raspberry Pi Pico no lugar do Arduino | ADC e temporização melhores; firmware já simulado | `../projeto_final/3_software/firmware_pico` |
| Monitorar temperatura da bobina | Sessões longas sem superaquecer | Ensaio 8 |
