# 4. Lições e próximos passos (projeto final)

## Hipóteses que ainda precisam ser medidas

O projeto final depende de valores que vieram do modelo, não de medida:

| Hipótese | Valor usado | Ensaio que confirma |
|---|---|---|
| Forma e amplitude de L(x) | Sino, L₀ = 0,455 mH, ΔL/L₀ = 3 com carcaça | 1 |
| Sem correntes de Foucault nem saturação no aço | Núcleo linear | 3 |
| Fração da energia que chega ao tecido | η_rev ≈ 0,35 | 5 e 6 |
| Resistência térmica da peça de mão | 1,7 K/W com ventilador | 8 |
| Rigidez real da mola | k = 6 N/m, F₀ = 0,1 N | 7 |
| Orçamento | 59% ainda estimado (usinagem, fio, mola) | Cotação na oficina da Poli |

A classificação na ANVISA e a aplicação das normas (IEC 60601-1, -1-2, -2-36) ao acionamento eletromagnético também continuam pendentes.

## Plano de ensaios de bancada

| Nº | Ensaio | Como fazer | Valida |
|---|---|---|---|
| 1 | L(x) com e sem carcaça | LCR a 1 e 10 kHz, projétil em passos de 2–5 mm numa haste não magnética | ΔL/L₀, eficiência, centro magnético |
| 2 | Perdas no driver | Projétil travado, meia-ponte em histerese; comparar potência de entrada com R·I² | Perdas de condução e comutação |
| 3 | Foucault e saturação | L e R de 100 Hz a 20 kHz; pulsos crescentes | Núcleo linear |
| 4 | Velocidade e força × corrente | Duas barreiras ópticas; célula de carga com projétil travado | v × I_set e F × i² |
| 5 | Pulso e tensão no aço | Extensômetro no transmissor, amplificador de 1 MHz | τ e σ |
| 6 | Dose por ponteira | Hidrofone em tanque de água desgaseificada (IEC 63045) | η_rev, EFD × I_set |
| 7 | Mola | Massas conhecidas; câmera rápida no retorno | t_ret e f_max |
| 8 | Térmico | Sessões seguidas com termopares, com e sem ventilador | R_th e limite de frequência |
| 9 | Fadiga do contato | Centenas de milhares de disparos; inspeção a cada 10⁵ | Vida do projétil |
| 10 | Corrente e corte | Osciloscópio em i(t), v_AB e posição; varrer s_cut | Regra de corte |
| 11 | Atrito e colchão de ar | Queda livre no tubo vertical, respiros abertos e fechados | F_at e F_ar |
| 12 | Rajada a 17 Hz | V_bus, recarga e temperatura por 60 s | Banco e fonte |
| 13 | Repetibilidade | 1.000 disparos iguais; média e desvio da velocidade | IEC 60601-2-36 |
| 14 | Segurança elétrica | Descarga do barramento, interlock, corrente de fuga | IEC 60601-1 |
| 15 | Pré-conformidade de EMC | Sonda de campo próximo durante disparos | IEC 60601-1-2 |

O protótipo de bancada (`../prototipo`) já permite começar os ensaios 4 (velocidade × pulso), 7 (com uma mola) e 11.

## Próximos passos

1. **Modelo CAD 3D da peça de mão** a partir do corte cotado (`1_projeto_mecanico/figuras/fig02_corte_longitudinal_peca_de_mao.png`).
2. **Cotar a usinagem** da carcaça na oficina da Poli e a mola sob encomenda (inox ou bronze).
3. **Ensaios 1 a 3** com a bobina e a carcaça; atualizar o modelo (`3_software/simulacao_v6`) com os valores medidos.
4. **Ensaios 4, 7 e 10**; validar a faixa de força de contato com o Dr. Clécio.
5. **PCB** do console no KiCad, a partir de `2_projeto_eletronico`.
6. **Interface e registro** no firmware do Pico.

## Lições do semestre

As lições práticas sobre compras, reembolso, impressão e montagem estão em `../prototipo/4_licoes_e_ideias/README.md`.
