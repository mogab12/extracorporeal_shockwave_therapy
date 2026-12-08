# Protótipo de bancada

Esta pasta reúne o que é preciso para **fabricar o protótipo de bancada**. O aparelho projetado está em [`../projeto_final`](../projeto_final/README.md).

## O que tem em cada pasta

| Pasta | Conteúdo | Para que serve |
|---|---|---|
| `1_projeto_mecanico` | `CAD_STEP` (15 peças + montagem), `STL`, `DXF` (3 vistas por peça), `impressao_3MF` (3 mesas Bambu Lab), `desenhos_mecanicos.pdf`, `roteiro_montagem_eswt.pdf` | Imprimir, tornear e montar a peça de mão e a caixa |
| `2_projeto_eletronico` | Esquemas (`circuito_eletronica_prototipo.pdf`), layout da placa de trilhas (`placa_trilhas_eswt.pdf`), lista de materiais | Soldar a placa e ligar a peça de mão |
| `3_software` | Firmware do protótipo (Arduino), scripts CAD paramétricos (CadQuery), código de simulação e firmware do projeto final | Gravar o Arduino, mudar medidas das peças, rodar o modelo |
| `4_licoes_e_ideias` | O que gostaríamos de ter sabido no início, e ideias para continuar | Não repetir nossos erros |
| `5_adicionais` | Terceira apresentação (testes de bancada), imagens, checklist, vídeos | Contexto e material de divulgação |

## Ordem para fabricar

1. **Comprar** o que falta da lista (`2_projeto_eletronico/lista_materiais.pdf`). Filamento: ~850 g de PETG para tudo.
2. **Imprimir** as 3 mesas de `1_projeto_mecanico/impressao_3MF` (PETG, 4 perímetros, 40% de preenchimento; flanges do carretel a 100%; brim no tubo). Tempo total: ~30 h.
3. **Tornear** o projétil (2×) e o transmissor em aço (`desenhos_mecanicos.pdf`, peças M12 e M13).
4. **Enrolar** a bobina: 200 espiras de AWG 18 (~0,3 Ω).
5. **Soldar** a placa de trilhas seguindo `placa_trilhas_eswt.pdf`, com os testes sem potência.
6. **Montar** a peça de mão e a caixa com `roteiro_montagem_eswt.pdf`.
7. **Gravar** `3_software/firmware_prototipo/eswt_proto/eswt_proto.ino` e fazer os testes da apresentação (driver sem potência primeiro, depois pulso de 2 ms).

## Protótipo × projeto final em uma linha

O protótipo mostra o princípio do aplicador (bobina acelerando um projétil de aço contra um transmissor) com impacto mais lento (até ~4 m/s, contra ~7 m/s no projeto final), pulso de tempo fixo, um disparo a cada 3 s e retorno por ímã. O projeto final (`../projeto_final`) tem carcaça magnética de aço, controle de corrente por histerese, mola de retorno e opera a 15 Hz.
