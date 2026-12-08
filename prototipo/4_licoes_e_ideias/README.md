# 4. Lições e ideias (protótipo)

## Planejamento

- **Comece o protótipo físico cedo.** Projeto e simulação andaram bem; compras, impressão e montagem levaram mais tempo que o previsto. Reserve pelo menos 4 semanas entre a primeira compra e a apresentação.
- **Separe desde o início o que é "projeto final" e o que é "protótipo".** O protótipo de bancada não precisa ter a energia nem a cadência clínica; precisa mostrar o princípio com segurança. Isso simplifica muito a eletrônica.
- **Converse com o médico logo no começo** (no nosso caso, Dr. Clécio): faixa de força de contato, regiões de aplicação e o que importa no uso real.

## Compras e reembolso

- O reembolso exige **nota fiscal no CPF do professor**. Escolha lojas que emitem NF para pessoa física (Mult Comercial, Baú da Eletrônica, Lutec, Cisel); pagar por PIX também gera NF. Se a NF não vier no e-mail, peça à loja pelo número do pedido.
- Se o professor já tem cadastro na loja com o CPF dele, o aluno não consegue cadastrar o mesmo CPF: mande a lista de links (planilha) para o professor comprar.
- **Tenha um substituto pino a pino** para cada componente crítico. Faltaram IR2110 e IRF3205: usamos IRS2110 (mesma pinagem) e IRL1404 (nível lógico, 40 V).
- Frete de peças pequenas e volumosas pode custar mais que a peça (tubo de acrílico: frete de R$ 60). Imprimir o tubo em PETG com janelas resolveu, e as janelas ainda deixam ver o projétil e passar o feixe dos sensores.
- Resistores "comuns" do laboratório são de 1/4 W. Confira a potência de cada resistor (o de descarga do banco precisa de ≥ 1 W; o de carga, 10 W).
- Use barra de aço **Ø10 mm** padrão para projétil e transmissor: é mais fácil de achar e tornear do que medidas quebradas.

## Impressão 3D

- Mesa da Bambu Lab: 256 × 256 mm. A caixa de comando para uma placa de 10 × 20 cm ocupa uma mesa inteira (base) e outra (tampa).
- PETG total ~850 g (peça de mão ~465 g + caixa ~380 g): **um rolo de 1 kg é justo**. Tempo total ~30 h.
- Teste os encaixes em PLA antes. Furo do tubo: passe broca de 10,5 mm à mão e lixe; furos de barras M4: broca de 4,5 mm.
- Meça a placa de trilhas **antes** de desenhar a caixa (confundimos 10 × 20 com 40 × 20 cm).

## Eletrônica

- **Placa de trilhas, não protoboard:** a bobina puxa ~20 A por alguns milissegundos. Reforce as trilhas de potência com fio de cobre nu de 1,5 mm².
- Teste o driver **sem os 24 V**, só com 12 V e osciloscópio nos gates. Um driver mal ligado queima os MOSFETs no primeiro disparo.
- O botão de emergência corta o 12 V do driver (não a potência): o driver para, mas o banco continua carregado. Antes de mexer na placa, desligue a fonte e espere ~3 min (o resistor de 2,2 kΩ descarrega o banco).
- Pulso máximo de 6,5 ms: acima disso a corrente continua depois do centro da bobina e **freia** o projétil.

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
