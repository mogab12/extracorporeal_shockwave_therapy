# DOSSIÊ PARA REUNIÃO COM DR. CLÉCIO SEIJI YUHARA
### Roteiro de entrevista + explicação técnica da solução radial eletromagnética

> **Contexto da mudança de escopo:** a entrevista preliminar revelou um dado crítico que reorienta o projeto — o Dr. Clécio hoje usa um equipamento **focado** (coerente com sua prática em osso), mas para as aplicações de **dor** ele topa e até prefere um **radial**. Isso é uma ótima notícia de engenharia: valida o Conceito A (radial) como suficiente para uma fatia real da demanda dele, sem precisarmos resolver o problema mais caro e regulatoriamente mais pesado do focado. A reunião de amanhã deve **confirmar o tamanho dessa fatia** e testar os limites dela.

---

## PARTE 1 — ROTEIRO DE ENTREVISTA (com desdobramentos)

Formato: cada bloco tem a pergunta-mãe, por que perguntar, desdobramentos condicionais (se resposta A → pergunta B) e a implicação direta no projeto.

### Bloco A — Mapeamento da demanda por dor (o núcleo da validação)

| # | Pergunta | Por que perguntar | Se a resposta for... | Implicação de projeto |
|---|---|---|---|---|
| A1 | "Quais as 3–5 condições de dor que o sr. mais trataria com ondas de choque, se tivesse um radial disponível no HU?" | Define o escopo clínico real, não hipotético | **Fasceíte plantar, epicondilite, tendinopatias superficiais, síndrome miofascial/trigger points** → radial já resolve, evidência 1+ | Confirma Conceito A como suficiente |
| | | | **Tendinite calcificante do ombro, necrose óssea, pseudartrose** → exige focado ou radial insuficiente | Reabre discussão sobre módulo focado (Conceito B) |
| A2 | "Dessas condições, o sr. já usa o equipamento focado hoje só porque é o que está disponível, ou porque acha que o resultado é melhor com foco?" | Distingue "uso por disponibilidade" de "uso por necessidade clínica real" | "Uso porque é o que tem" | Forte sinal de que o radial substitui sem perda — prioridade máxima ao Conceito A |
| | | | "Acho o foco melhor mesmo para dor superficial" | Pedir que ele detalhe **por quê** (dose insuficiente do radial? profundidade? tempo de sessão?) — pode ser resolvido com EFD mais alta no radial, não necessariamente com foco |
| A3 | "Existe alguma condição óssea (retardo de consolidação, necrose, pseudartrose) que o sr. gostaria de tratar no HU e hoje não consegue por falta de equipamento?" | Mede a demanda represada de indicações que **só** o focado atende | Sim, com volume relevante | Sinaliza que uma segunda fase do projeto (Conceito B, focado) tem valor real — não descartar de vez |
| | | | Não, ou volume baixo | Reforça que a prioridade de recursos deve ir 100% para o radial agora |
| A4 | "Quantos pacientes por semana o sr. estima que se beneficiariam de um radial no HU?" | Dimensiona a demanda para justificar o investimento e definir requisitos de durabilidade/ciclo de uso | Número baixo (ex.: <10/semana) | Prototipagem simples, sem exigência de alto MTBF (mean time between failures) |
| | | | Número alto (ex.: uso diário intenso) | Exige projeto mais robusto de consumíveis (projétil/tubo-guia) e talvez fila de espera para múltiplos handpieces |

### Bloco B — Uso atual do equipamento focado (para calibrar parâmetros)

| # | Pergunta | Por que perguntar | Desdobramento | Implicação |
|---|---|---|---|---|
| B1 | "Qual a tecnologia do equipamento focado que o sr. usa hoje (eletro-hidráulico, eletromagnético ou piezoelétrico)? Qual o fabricante/modelo?" | Referência de mercado real e ponto de comparação direto | Se souber o modelo | Permite puxar ficha técnica do fabricante para benchmarking direto (energia, protocolo) |
| B2 | "Quais parâmetros (EFD, nº de pulsos, frequência) o sr. costuma usar para as indicações de dor (não as ósseas)?" | Esses valores viram diretamente os requisitos de faixa de operação do nosso radial | Valores baixos de EFD (ex. 0,06–0,1 mJ/mm²) | Confirma que a faixa baixa de energia do radial (ver Parte 3) já cobre o uso real dele |
| | | | Valores mais altos (>0,3 mJ/mm²) mesmo para dor | Verificar se isso é por protocolo pessoal ou por limitação do equipamento — pode exigir faixa de EFD radial mais ampla |
| B3 | "O sr. usa localização por imagem (ultrassom/raio-X) para posicionar o aplicador, ou guia por palpação?" | Define se precisamos de qualquer auxílio de posicionamento (ligado à discussão de robótica) | Palpação | Reforça que **não** precisamos de robótica de posicionamento fino — suporte passivo com sensor de força já basta |
| | | | Imagem | Avaliar se é só para as indicações ósseas (foco) ou também para dor (raro, mas perguntar) |

### Bloco C — Expectativas sobre o novo dispositivo radial

| # | Pergunta | Por que perguntar | Desdobramento | Implicação |
|---|---|---|---|---|
| C1 | "Que regiões anatômicas o sr. mais trataria: pé/calcanhar, cotovelo, ombro, joelho, coluna/paravertebral?" | Define geometria dos aplicadores (plano/côncavo/convexo) e ergonomia do handpiece | Regiões variadas | Confirma necessidade dos 3 aplicadores intercambiáveis já previstos |
| C2 | "O sr. tem preferência por sessões mais curtas e de alta energia, ou mais longas e de baixa energia (protocolo tipo Rompe: 1000 pulsos a 0,06 mJ/mm², 3x/semana)?" | Define UX do software (presets de protocolo) | Prefere protocolos padronizados | Software com "presets por indicação" (ex.: botão "Fasceíte plantar" já carrega parâmetros validados) |
| | | | Quer liberdade total de ajuste | Interface mais avançada, mas com limites de segurança por trás (não deixar EFD/pulsos fora da faixa seguramente documentada) |
| C3 | "Seria aceitável um dispositivo silencioso e sem compressor de ar (radial eletromagnético), ou o sr. já está acostumado com o som/vibração do compressor pneumático?" | **Pergunta-chave da nossa escolha tecnológica** — valida a escolha de radial *eletromagnético* em vez de pneumático | Prefere/indiferente ao silêncio | Reforça decisão por EM (sem compressor, mais portátil, menos manutenção) |
| | | | Já é super acostumado com pneumático e não vê problema | Ainda podemos seguir com EM (vantagens de manutenção/portabilidade seguem valendo), mas vale mencionar que a curva de pressão entre as duas variantes radiais é semelhante — não muda a indicação clínica |
| C4 | "Ele participaria de uma validação clínica comparativa (mesmo que informal) entre nosso protótipo e o equipamento focado, para condições em que ambos poderiam ser usados?" | Essencial para o plano de validação do TCC/projeto de disciplina | Sim | Planejar protocolo de comparação (mesma indicação, mesmo paciente ao longo do tempo ou grupos pareados) — dado valioso para a Parte 5 do Estudo Técnico (validação) |
| | | | Não / logística difícil | Buscar validação apenas em bancada (fantom de tecido, hidrofone) nesta fase |

### Bloco D — Operação, ambiente e institucional

| # | Pergunta | Por que perguntar | Implicação |
|---|---|---|---|
| D1 | "Quem vai operar o equipamento no dia a dia — o sr. mesmo, residentes, fisioterapeutas?" | Define nível de treinamento assumido na interface e nos limites de segurança do software | Se for equipe variada/menos experiente → interface com presets travados e limites rígidos de EFD por indicação |
| D2 | "O HU tem infraestrutura de engenharia clínica para apoiar registro/homologação interna do protótipo?" | Mapeia caminho regulatório institucional (uso experimental interno vs. produto para mercado) | Se sim → acelera testes-piloto no próprio HU; se não → protótipo fica restrito a bancada/estudo pré-clínico |
| D3 | "Existe verba ou processo de aquisição já aberto no HU para este tipo de equipamento, que serviria de referência de orçamento-teto?" | Dá um número real de "quanto vale a pena" investir no projeto | Um teto de orçamento concreto ajuda a decidir entre COTS caros com melhor qualidade vs. peças mais baratas |

---

## PARTE 2 — TABELA-RESUMO: RADIAL × FOCAL POR CONDIÇÃO (para levar impressa)

| Condição | Radial resolve? | Focal necessário? | Evidência (nível) | Fonte |
|---|:---:|:---:|:---:|---|
| Fasceíte plantar | ✅ Sim | Opcional (ambos funcionam) | **1+** | [6] |
| Epicondilite lateral (cotovelo de tenista) | ✅ Sim | Opcional | 1+ (resultados divergentes entre estudos) | [6],[5] |
| Síndrome da dor trocantérica (quadril) | ✅ Sim | Opcional | **1+** | [6] |
| Síndrome miofascial / trigger points | ✅ Sim (indicação clássica do radial) | Só para pontos-gatilho pontuais e profundos | 1− | [6],[3] |
| Tendinopatia patelar / Aquiles | ✅ Sim, parcialmente | Melhor para porção profunda | 1− | [6] |
| Túnel do carpo | ✅ Sim (radial teve resultado melhor que focal em uma revisão) | Não essencial | 1− | [6] |
| Dor lombar (miofascial) | ✅ Sim | Não | 1− | [6] |
| **Tendinite calcificante do ombro (profunda)** | ⚠️ Parcial (há evidência mista) | ✅ Recomendado, especialmente alta energia | 1+ | [6],[3] |
| **Retardo de consolidação / pseudartrose óssea** | ❌ Não (energia não penetra) | ✅ Obrigatório, alta energia | 1+ | [6],[5] |
| **Necrose avascular da cabeça femoral** | ❌ Não | ✅ Obrigatório, alta energia | 1− | [6],[5] |
| **Osteocondrite dissecante / osteonecrose (outros locais)** | ❌ Não | ✅ Obrigatório | 3 (série de casos) | [5] |

**Leitura direta para a reunião:** das indicações de **maior nível de evidência (1+)**, três das cinco (fasceíte plantar, síndrome trocantérica, epicondilite) já são plenamente atendidas pelo radial. As outras duas (tendinite calcificante do ombro e retardo de consolidação óssea) **exigem** o focado — que é exatamente o equipamento que o HU já possui e que o Dr. Clécio já usa hoje para osso. **A divisão de tarefas entre os dois equipamentos, portanto, parece naturalmente coerente com a prática dele.**

---

## PARTE 3 — A SOLUÇÃO PROPOSTA: RADIAL ELETROMAGNÉTICO

### 3.1 Explicação para o médico (linguagem clínica)

**Como funciona, em uma frase:** um pequeno projétil metálico é lançado dentro de um tubo por um pulso magnético (como um "martelo eletrônico"), sem precisar de ar comprimido; ele bate na ponta do aplicador, e esse impacto gera uma onda de pressão que se espalha a partir da pele, tratando os primeiros 1 a 2 cm de tecido — exatamente a profundidade das indicações de dor e tecidos moles (fáscia, tendão superficial, ponto-gatilho muscular).

**Por que "eletromagnético" e não "pneumático" (o radial mais comum no mercado nacional hoje):**

| | Radial pneumático (mercado nacional hoje) | Radial eletromagnético (nossa proposta) |
|---|---|---|
| Fonte de força | Compressor de ar | Bobina/solenoide elétrico |
| Ruído | Compressor gera ruído constante | Silencioso, dispara só no pulso |
| Manutenção | Filtro de ar, óleo do compressor, mangueiras | Sem compressor — menos peças de desgaste |
| Portabilidade | Console maior (carrega compressor) | Console mais compacto |
| Consistência do pulso | Depende da pressão de ar regulada | Controle elétrico direto, potencialmente mais reprodutível |
| Maturidade de mercado no Brasil | Já estabelecido (CECBRA, BioChoque) | Menos comum — oportunidade de diferenciação |

**O que ele NÃO faz (limite físico, não é "defeito" do protótipo):** não trata estruturas profundas como osso, cápsula articular profunda ou calcificação intratendínea — para isso, o equipamento focado que ele já usa continua sendo necessário. As duas tecnologias são complementares, não concorrentes.

### 3.2 Especificações — versão clínica (para apresentar ao médico)

| O que é | Valor/faixa | O que significa na prática |
|---|---|---|
| Intensidade de tratamento (EFD) | 0,06 a 0,3 mJ/mm² | Cobre desde protocolos suaves (fasceíte plantar) até intensidade mais robusta usada em tendinopatias |
| Ritmo de disparo | 1 a 15 pulsos por segundo | Ajustável conforme tolerância do paciente e protocolo |
| Pulsos por sessão | 1.000 a 4.000 | Alinhado aos protocolos publicados por indicação |
| Profundidade de ação | Até ~1,5–2 cm | Adequado para pele, fáscia, tendão superficial e músculo — não para osso profundo |
| Aplicadores | Plano, côncavo e convexo, intercambiáveis | Cobre calcanhar, cotovelo, ombro superficial, panturrilha, região paravertebral |
| Duração típica de sessão | 5–10 minutos por área | Compatível com fluxo ambulatorial do HU |
| Necessidade de anestesia | Nenhuma | Assim como no radial convencional |
| Nível de desconforto esperado | Baixo a moderado | Menor que o focado em alta energia |

### 3.3 Especificações — versão técnica/engenharia (formato "manual/licitação")

| Parâmetro | Especificação-alvo | Tolerância | Método de verificação | Norma de referência |
|---|---|---|---|---|
| Princípio de geração | Radial, atuação eletromagnética (solenoide + projétil) | — | Inspeção de projeto | — |
| Massa do projétil | 5–10 g | ± 0,2 g | Balança de precisão | [2] |
| Comprimento do tubo-guia | 50–100 cm | ± 2 mm | Paquímetro/relatório dimensional | [2] |
| Pressão de pico no aplicador (p+) | até 15 MPa | a caracterizar em bancada | Sensor de pressão piezoelétrico / hidrofone | IEC 63045:2020 |
| Tempo de subida (tr) | 1–25 µs | a caracterizar | Osciloscópio + sensor de pressão | IEC 63045:2020 |
| Densidade de fluxo de energia (EFD) | 0,06–0,30 mJ/mm² (ajustável) | ± 10% do nominal | Calibração periódica em bancada | IEC 63045:2020 |
| Frequência de disparo | 1–15 Hz | ± 1 Hz | Contador de firmware + verificação com osciloscópio | — |
| Nº de pulsos por sessão | 1.000–4.000 (programável) | — | Contador de firmware | — |
| Tensão de alimentação do solenoide | A dimensionar (projeto de driver) — tipicamente dezenas de V, corrente de pico de dezenas de A | — | Ensaio de bancada do driver | IEC 60601-1 (segurança elétrica) |
| Alimentação geral do equipamento | 127/220 V AC, 50/60 Hz | — | — | IEC 60601-1 / IEC 60601-1-2 (EMC) |
| Peso do console | Alvo: < 10 kg (referência: radial pneumático nacional pesa 9,45 kg) | — | Pesagem | [W2] |
| Sensor de força de contato do aplicador | A especificar — recomenda-se célula de carga de baixo custo (0–50 N) | ± 5% | Calibração com pesos-padrão | — |
| Interlock de segurança | Parada de emergência física, independente de firmware | Obrigatório | Ensaio funcional | Gerenciamento de risco (ISO 14971, a confirmar) |
| Vida útil do consumível (projétil/tubo) | A determinar em ensaio de fadiga/ciclos | — | Ensaio acelerado de ciclos | — |
| Classe de risco ANVISA | **Não confirmada — verificar antes de protocolo de testes em paciente** | — | Consulta formal à ANVISA | — |

> **Nota de engenharia:** os valores de pressão/EFD/tempo de subida acima são **metas de projeto baseadas na literatura de dispositivos radiais em geral** [2],[4],[6], não medições do nosso protótipo — precisam ser validados em bancada assim que o primeiro prototipo estiver montado (ver Parte 5).

---

## PARTE 4 — O QUE MUDAR NO PROJETO SE ELE QUISER "ALGO A MAIS"

| Se o médico pedir... | Diagnóstico | O que muda no projeto | Custo/complexidade adicional |
|---|---|---|---|
| "Quero tratar também tendinite calcificante/osso com o mesmo aparelho" | Precisa de energia focada, não só radial | Migrar para **Conceito B** (eletromagnética focada) ou vender como **sistema modular** (radial + módulo focado plugável) | Alto — eletrônica de alta tensão, refletor/lente de precisão, nova certificação |
| "Quero mais profundidade que 1,5–2 cm, mas ainda sem foco" | Fisicamente limitado pela própria natureza da onda radial | Não há solução puramente radial — qualquer ganho de profundidade real exige onda de choque focada | Equivale ao item acima |
| "Quero posicionamento automático/guiado por imagem" | Ele está pedindo robótica de precisão, tipicamente associada a foco | Avaliar **Conceito C** (suporte motorizado ou tracking), mas justificar bem o ganho clínico antes de investir | Médio-alto — atuadores, controle, validação de segurança adicional |
| "Quero registrar os parâmetros entregues por sessão para prontuário/pesquisa" | Rastreabilidade de dose — nada a ver com potência do equipamento | Adicionar log de sessão em firmware (parâmetros, nº de pulsos, timestamp) | Baixo — é so software |
| "Quero um aparelho portátil para levar entre enfermarias" | Requisito de mobilidade | Já favorecido pela escolha eletromagnética (sem compressor); dimensionar bateria se for necessário uso sem tomada | Baixo-médio |
| "Preciso de mais de um handpiece simultâneo (2 pacientes ao mesmo tempo)" | Throughput / fluxo ambulatorial | Console com 2 saídas de driver, ou 2 unidades independentes | Médio (duplica parte da eletrônica) |

---

## PARTE 5 — OUTROS PONTOS RELEVANTES PARA A REUNIÃO

- **Peça exemplos concretos de pacientes/casos recentes** (sem identificação) para cada indicação de dor citada no Bloco A — isso vira dado qualitativo valioso para justificar o projeto perante a disciplina e eventual comitê de ética.
- **Pergunte se ele conhece a distinção terminológica radial "pressure wave" vs. "shock wave"** — isso ajuda a calibrar o nível de profundidade técnica da conversa e evita mal-entendido sobre o que o radial "promete" fisicamente.
- **Leve a tabela da Parte 2 impressa** — ela funciona como ferramenta de consenso rápido: ele pode simplesmente apontar quais linhas fazem parte do dia a dia dele.
- **Não prometa data/protótipo funcional na primeira reunião** — o objetivo de amanhã é escopo, não compromisso de entrega.
- **Pergunta indireta útil:** "o que mais incomoda no equipamento focado atual no dia a dia (fila, tamanho, manutenção, custo por sessão)?" — pode revelar requisitos não clínicos (logísticos) que também valem a pena resolver no radial.
- **Cheque o registro ANVISA e a exigência de operador certificado** — a literatura menciona que dispositivos balísticos radiais podem induzir cavitação com potencial de dano se mal operados [3]; mesmo em versão de pesquisa/protótipo, vale perguntar ao Dr. Clécio quem ele imagina como operador certificado responsável durante eventuais testes.

---

## REFERÊNCIAS (mesma numeração do Estudo Técnico)

[1] Dietz-Laursonn K. Basic physical principles. ISMST, 2016.
[2] Loske AM. Clarifying misconceptions in the medical use of shock waves and radial pressure waves. *Med Res Arch*, 2025;13(8).
[3] Auersperg V, Trieb K. Extracorporeal shock wave therapy: an update. *EFORT Open Rev*, 2020;5:584-592.
[4] Wang CJ. Extracorporeal shockwave therapy in musculoskeletal disorders. *J Orthop Surg Res*, 2012;7:11.
[5] Ryskalin L et al. Recent Advances in Shockwave Therapy. *Life*, 2025;15:1912.
[6] De la Corte-Rodríguez H et al. Extracorporeal Shock Wave Therapy for the Treatment of Musculoskeletal Pain: A Narrative Review. *Healthcare*, 2023;11:2830.
[W2] Casa da Estética — Aparelho de Ondas de Choque CECBRA 110V (ficha técnica de referência para peso/dimensões de radial nacional).
