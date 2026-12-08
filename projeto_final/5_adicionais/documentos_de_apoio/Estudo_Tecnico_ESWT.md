# ESTUDO TÉCNICO — TERAPIA POR ONDAS DE CHOQUE (ESWT) PARA DESENVOLVIMENTO DE UM DISPOSITIVO MÉDICO DE BAIXO CUSTO

**Projeto de Robótica Médica — PMR3540 (EPUSP)**
**Demandante clínico:** Dr. Clécio Seiji Yuhara — Ortopedia, Hospital Universitário (HU-USP)
**Escopo:** Revisão técnico-científica de engenharia, delimitação do problema e proposta de arquiteturas de baixo custo para um equipamento de terapia por ondas de choque extracorpórea.

> **Nota metodológica:** este documento usa exclusivamente os artigos científicos fornecidos como base primária (identificados como [1]–[6]) e, quando indicado explicitamente, dados de mercado brasileiro e internacional obtidos por pesquisa complementar (identificados como [W1]–[W12], todos de fontes secundárias — sites de fabricantes/distribuidores). Nenhum preço, especificação ou dado não encontrado nas fontes foi inventado; onde a informação não estava disponível, isso é declarado como **"não informado"**.

---

## 1. INTRODUÇÃO À ESWT

### 1.1 O que é

A terapia por ondas de choque extracorpórea (*Extracorporeal Shock Wave Therapy* — ESWT, ou mais amplamente *Extracorporeal Pressure Wave Therapy* — EPWT) é um tratamento não invasivo em que pulsos mecânicos de alta pressão são aplicados externamente, através da pele, e se propagam pelo tecido do paciente até a região-alvo, produzindo efeitos mecânicos e biológicos terapêuticos "a terapia é definida fisicamente por uma mudança abrupta e quase descontínua de pressão, com velocidade de propagação superior à velocidade do som no meio, apresentando amplitude de pressão de até 150 MPa, onda de tração de até -25 MPa e tempo de subida da ordem de centenas de nanossegundos".

### 1.2 Origem histórica e relação com a litotripsia

A tecnologia nasceu da litotripsia extracorpórea (ESWL), usada desde o início dos anos 1980 para fragmentar cálculos renais "a litotripsia extracorpórea permanece como opção de primeira linha para grande parte dos pacientes com doença calculosa urinária, e desde os primeiros dias da técnica as ondas de choque passaram a ser aplicadas com sucesso a um número crescente de condições médicas". A aplicação ortopédica surgiu de observações incidentais durante estudos de litotripsia: pacientes tratados apresentavam resposta osteogênica aumentada "o efeito das ondas de choque na consolidação óssea tornou-se conhecido quando, em 1988, mostrou-se que pacientes tratados com ondas de choque durante litotripsia apresentavam resposta osteogênica pélvica aumentada". As primeiras aplicações ósseas datam do final dos anos 1980 na Bulgária e início dos anos 1990 na Alemanha "focusing devices e dispositivos radiais, também chamados balísticos, tiveram suas primeiras aplicações testadas em ossos por cirurgiões ortopédicos e traumatologistas na Alemanha e na Bulgária, com diversos pesquisadores descobrindo e testando o efeito das ondas de choque em ossos de forma relativamente simultânea".

Importante marco regulatório/científico: em 1997, na Alemanha, a falta de evidências levou à suspensão do reembolso do ESWT pelos planos de saúde "em 1997, o entusiasmo desinibido pelo ESWT como forma de terapia e a falta simultânea de evidência comprovada levaram ao questionamento desse tipo de terapia, resultando na abolição do pagamento do tratamento pelos fundos de seguro-saúde alemães a partir de 22/07/1999". Estudos multicêntricos subsequentes (grupo de Ludger Gerdesmeyer) restabeleceram a base científica da terapia "o estudo multicêntrico conduzido por Ludger Gerdesmeyer mostrou resultados significativamente melhores com ESWT do que com placebo". Nos EUA, o FDA aprovou o primeiro dispositivo específico (OssaTron) para fasceíte plantar em 2000 e para epicondilite lateral em 2003 "nos EUA, o FDA aprovou o dispositivo específico OssaTron para o tratamento da fasceíte plantar proximal em 2000 e da epicondilite lateral do cotovelo em 2003, seguido pela aprovação do Epos e do Sonocur em 2002".

### 1.3 Diferença entre onda sonora, ultrassom, onda de pressão e onda de choque

Fisicamente, os quatro fenômenos diferem em amplitude de pressão, forma de onda (número de ciclos) e velocidade de propagação:

| Fenômeno | Amplitude típica | Forma da onda | Nº de ciclos | Velocidade |
|---|---|---|---|---|
| Ultrassom diagnóstico | ~1 MPa (0,5 bar de pico-a-pico) | Senoidal, bifásica | Vários (contínua/pulsada) | Igual à do som no meio |
| Onda de pressão radial | até ~15–30 MPa | Compressão + rarefação, subida lenta (~1–25 µs) | Um ciclo (meio positivo + meio negativo) | Igual à do som no meio (não supersônica) |
| Onda de choque focada | 10–150 MPa (foco) | Subida quase instantânea (ns), pico agudo seguido de fase de tração | Um único pulso | Supersônica no ponto de formação |
| Onda de choque (clínica ESWT, comparativamente à ESWL) | tipicamente menos da metade dos valores de ESWL | Igual à onda de choque, porém energias mais baixas | Um único pulso | Supersônica |

Fontes: "shockwave é uma perturbação sonora súbita e de alta pressão que, apesar de não ser uma "onda" no sentido intuitivo, é uma onda longitudinal; embora as partículas não viajem com a onda, elas oscilam ao redor de uma posição de equilíbrio, e o que se transmite de um lugar a outro é energia, não matéria"; "a onda de choque atinge sua amplitude máxima (40 MPa) em apenas 3 nanossegundos, enquanto a onda de pressão radial permanece praticamente estável no mesmo intervalo, levando pelo menos 200 nanossegundos para alcançar apenas 2 MPa; fontes de ESWL geram pulsos de compressão entre aproximadamente 10 e 150 MPa seguidos de pulsos de rarefação de até 30 MPa, enquanto no ESWT são comumente usadas ondas de choque com pulsos positivos e negativos de menos da metade desses valores, e equipamentos balísticos produzem picos de pressão de até aproximadamente 15 MPa com tempos de subida de poucos microssegundos"; e "um pulso de choque focado apresenta faixa larga de frequência (de aprox. 150 kHz a 100 MHz), alta amplitude de pressão (até 150 MPa), onda de tração baixa (até -25 MPa), pequena largura de pulso e tempo de subida curto, de até algumas centenas de nanossegundos".

**Distinção terminológica crítica** — e um dos pontos mais mal compreendidos na literatura: dispositivos "radiais" **não geram ondas de choque verdadeiras**. "apenas ondas de choque conseguem entregar quantidade significativa de energia a vários centímetros de profundidade no corpo; ondas de pressão radiais atuam quase exclusivamente na superfície, de modo que usá-las para tratar condições profundas não faz sentido". O termo "radial shock wave therapy" (RSWT) é considerado tecnicamente incorreto pela literatura mais recente "o termo radial shock wave therapy é tecnicamente impreciso, pois é usado para se referir a ondas de pressão que se propagam radialmente, e não a ondas de choque que se propagam radialmente; embora ondas de choque de expansão radial existam de fato (em sistemas eletro-hidráulicos), elas tipicamente não são usadas para transmissão através do corpo do paciente". Esse ponto terá implicações diretas na Seção 12 (oportunidades de redução de custo), pois **radial ≠ focado ≠ mesma física**, e a escolha da tecnologia deve ser feita com base na aplicação clínica-alvo, não em uma equivalência de marketing.

### 1.4 Mecanismo geral de ação (biologia)

Não há consenso completo sobre o mecanismo molecular, mas o modelo mais aceito é o de **mecanotransdução em cascata**: "a transformação da energia física em resposta biológica é semelhante a um processo em cascata: primeiro os anexos do citoesqueleto celular são ativados, levando à liberação de mRNA do núcleo celular, seguida pela ativação de organelas como mitocôndrias, retículo endoplasmático e vesículas celulares, que liberam proteínas específicas do processo de cicatrização". Evidências mostram indução de radicais livres/oxigênio, fatores de crescimento, neovascularização e efeitos osteogênicos: "em modelos animais, observa-se que o ESWT induz radicais livres e radicais de oxigênio, que induzem a produção de diversos fatores de crescimento"; "estudos recentes mostram que a osteogênese é induzida por inibição de osteoclastos, e na aumentação óssea o ESWT ativa a osteogênese por diferenciação e proliferação de osteoblastos, demonstrado in vivo e in vitro". A revisão mais recente [5] também aponta um mecanismo emergente e promissor: "achados emergentes mostram que o ESWT pode induzir a liberação de vesículas extracelulares (EVs), especialmente exossomos, representando um avanço importante na medicina regenerativa baseada em EVs, o que pode posicionar o ESWT como uma modalidade de tratamento não invasiva de ponta para modular a comunicação célula-célula e potencializar a regeneração tecidual".

Do ponto de vista de **hipótese mecanística vs. evidência clínica**, deve-se destacar: a maioria dos mecanismos celulares acima vem de estudos *in vitro* e em animais; a correlação causal direta com o resultado clínico em humanos permanece objeto de pesquisa "as propriedades das ondas de choque e de pressão que desencadeiam um efeito no corpo ainda não são claras, e diversos efeitos físicos podem ser observados, como mudanças em gradientes de pressão, mudanças de temperatura e cavitação; qual dessas mudanças é necessária para o efeito clínico ainda é objeto de investigação, e afirmações definitivas ainda não podem ser feitas".

---

## 2. CLASSIFICAÇÃO DAS TECNOLOGIAS DE GERAÇÃO

Existem três tecnologias consolidadas para gerar ondas de choque **focadas** — eletro-hidráulica, eletromagnética e piezoelétrica — mais a tecnologia **radial/balística** (que gera ondas de pressão, não ondas de choque verdadeiras). "há três diferentes tecnologias geradoras de onda de choque usadas atualmente".

### 2.1 Eletro-hidráulica (Electrohydraulic)

**Princípio físico:** descarga elétrica de alta tensão entre dois eletrodos posicionados no primeiro foco (F1) de um refletor semi-elipsoidal preenchido com água. "um eletrodo é posicionado no primeiro ponto focal F1 de um refletor semi-elipsoidal preenchido com água, e alta tensão é aplicada às pontas do eletrodo; uma faísca elétrica é gerada entre essas pontas e uma onda de choque esférica é liberada pela vaporização rápida da água entre as pontas; a onda se espalha a partir do aplicador, gerando uma onda radial primária de baixa intensidade, seguida por uma onda de choque focada no foco F2, devido à reflexão da onda esférica no refletor". Fisicamente, a onda de choque já nasce como choque (formada pela explosão), diferentemente das outras duas tecnologias: "enquanto o gerador eletro-hidráulico produz uma onda de choque durante a explosão entre os eletrodos, as fontes eletromagnéticas e piezoelétricas produzem uma onda sonora "comum"; a onda de choque se forma no caminho até o ponto focal devido a efeitos não lineares da propagação do som na água".

**Vantagens:** primeira tecnologia usada em ESWL, ampla zona focal axial (útil quando a localização exata do alvo é incerta), alta energia total disponível "é caracterizado por grandes diâmetros axiais do volume focal e alta energia total dentro desse volume"; tecnologicamente mais simples e potencialmente mais barata de fabricar (eletrodo + refletor + fonte de alta tensão), sem necessidade de matriz complexa de cristais.

**Desvantagens:** desgaste do eletrodo (consumível, exige substituição periódica — o "jitter" entre disparos causa variabilidade), "deve-se enfatizar que a qualidade das ondas de choque geradas eletro-hidraulicamente é obviamente muito diferente da qualidade das ondas de choque produzidas por dispositivos eletromagnéticos e piezoelétricos; por exemplo, o efeito de "jitter" torna difícil medir corretamente cada impulso, o que significa que valores médios são fornecidos"; necessidade de reposicionamento do eletrodo após desgaste, o que é um fator de manutenção recorrente (implicação direta de custo operacional).

### 2.2 Eletromagnética (Electromagnetic — plana ou cilíndrica)

**Princípio físico:** uma bobina eletromagnética gera um campo que repele uma membrana metálica; o deslocamento da membrana gera um pulso acústico de baixa pressão no fluido ao redor, que é então focado. "usa uma bobina eletromagnética e uma membrana metálica oposta a ela; um pulso acústico de baixa pressão é gerado pela aceleração da membrana para longe da bobina devido a forças eletromagnéticas; existem dois tipos construtivos: o primeiro cria uma onda plana, focada por uma lente acústica, cujo ponto focal é definido pelo comprimento focal da lente; o segundo usa uma fonte cilíndrica que cria uma onda de pressão em formato de cilindro, focada por reflexão em um refletor metálico com forma hiperbólica".

**Vantagens:** sem eletrodo consumível (maior vida útil, menor custo operacional), reprodutibilidade de pulso a pulso superior à eletro-hidráulica, ajuste de energia relativamente simples via tensão da bobina.

**Desvantagens:** zona focal pequena, exigindo posicionamento preciso "como acontece com fontes piezoelétricas, a zona focal relativamente pequena da maioria dos litotritores eletromagnéticos requer posicionamento preciso do paciente"; requer bobina, capacitores de descarga rápida e, em geral, uma lente acústica ou refletor hiperbólico — maior complexidade de fabricação de precisão do que a eletro-hidráulica.

### 2.3 Piezoelétrica

**Princípio físico:** centenas (a milhares) de elementos piezocerâmicos são montados sobre uma superfície esférica; ao receber um pulso elétrico de alta tensão, expandem-se simultaneamente, gerando um pulso de pressão que converge naturalmente para o centro da esfera. "um sistema piezoelétrico forma ondas acústicas usando o efeito piezoelétrico; algumas centenas de cristais piezoelétricos são montados sobre uma superfície esférica; quando um pulso de alta tensão é aplicado aos cristais, eles se expandem imediatamente, gerando um pulso de baixa pressão na água ao redor; para aumentar a energia do pulso, algumas fontes piezoelétricas usam uma camada dupla de elementos piezo; ao contrário das outras tecnologias, o sistema piezoelétrico é autofocante pela própria forma geométrica da esfera, sem necessidade de lentes ou refletores".

**Vantagens:** autofocalização geométrica (dispensa lentes/refletores mecânicos), altíssima precisão de foco, boa reprodutibilidade pulso a pulso, sem eletrodo consumível.

**Desvantagens:** historicamente vista como desvantagem a pequena zona focal, embora hoje considerada administrável com bom posicionamento "no passado, a pequena zona focal dos litotritores piezoelétricos era considerada uma desvantagem; no entanto, foi demonstrado posteriormente que esses sistemas podem ser altamente eficazes quando garantido posicionamento preciso"; custo de fabricação potencialmente maior devido ao grande número de elementos piezocerâmicos de precisão e à eletrônica de disparo simultâneo de múltiplos canais; tecnologia de dupla camada (para aumentar energia) é proprietária e adiciona complexidade "alguns sistemas piezoelétricos empregam uma configuração de dupla camada em que elementos piezo são ligados a ambos os lados de um hemisfério metálico; a matriz externa é disparada primeiro, seguida pela interna, de forma que suas saídas se combinem construtivamente, aumentando a energia emitida e permitindo redução significativa do diâmetro do gerador".

### 2.4 Radial / Ballistic Pressure Wave (não é onda de choque verdadeira)

**Princípio físico:** um projétil de ~5–10 g é acelerado dentro de um tubo-guia (50–100 cm) por ar comprimido (pneumático) ou por solenoide (eletromagnético), impactando um aplicador na extremidade do tubo. A energia do impacto se propaga radialmente a partir da superfície do aplicador. "ondas de pressão radiais são comumente produzidas por dispositivos balísticos, pneumáticos ou eletromagnéticos; em sistemas pneumáticos, ar comprimido acelera um projétil de aproximadamente 5 a 10 gramas dentro de um tubo-guia cilíndrico com cerca de 50 a 100 centímetros de comprimento; um pulso de pressão é gerado quando o projétil atinge o aplicador na extremidade do tubo; o impacto é amortecido por um sistema de amortecimento; em geradores eletromagnéticos, um solenoide é subitamente ativado para produzir um campo magnético forte que impulsiona o projétil em direção à extremidade do tubo-guia, onde atinge o aplicador; esses sistemas não requerem compressor de ar".

**Diferença física entre "radial shock wave" e "radial pressure wave":** como já apontado (§1.3), o termo cientificamente correto é *radial pressure wave* (RPW), reservando "shock wave" para os pulsos que atendem aos critérios físicos de choque (subida quase instantânea, alta pressão de pico, velocidade supersônica). "para evitar promover ainda mais o uso incorreto da sigla ESWT, este artigo usará o termo "extracorporeal pressure wave therapy" (EPWT) ao se referir à terapia em geral, "radial pressure wave therapy" (RPWT) para tratamentos com dispositivos balísticos, e ESWT apenas quando ondas de choque reais são aplicadas". A distinção não é semântica: tem implicação direta em profundidade de penetração, energia disponível no alvo e — para o projeto de engenharia — em qual aplicação clínica cada tecnologia é apropriada (ver §6).

**Vantagens:** mecanicamente simples, sem alta tensão perigosa no aplicador, aplicador robusto e de baixo custo de manutenção, boa tolerância do paciente, adequado para tratamento de áreas superficiais extensas (varredura de fáscia/músculo).

**Desvantagens:** energia decai rapidamente com a profundidade (não atinge estruturas profundas), rise time muito mais lento (1–25 µs vs. 5–10 ns em focadas) "comparados a dispositivos focados, os tempos de subida dos pulsos de pressão são muito mais lentos (entre aproximadamente 1 e 25 microssegundos); a intensidade de pressão também é menor: a pressão de pico no foco pode exceder 50 MPa para dispositivos focados, enquanto os picos de pressão de aproximadamente 15 MPa são significativamente menores para dispositivos radiais; os tempos de subida são ainda mais claramente diferentes: com dispositivos focados, os tempos de subida estão na faixa de 5–10 ns em altas energias, com dispositivos radiais, eles são de 5 µs a 1 ms"; profundidade de penetração efetiva de apenas ~1,5 cm contra >10 cm para focadas "em configurações de alta energia, uma profundidade de penetração de bem mais de 10 cm pode ser alcançada com dispositivos focados, enquanto com dispositivos radiais os níveis de energia a aproximadamente 1,5 cm já caíram consideravelmente, sugerindo que estruturas superficiais devem ser tratadas"; também podem induzir cavitação de forma não desprezível, contrariando a percepção popular de que seriam "inofensivos" "dispositivos balísticos podem emitir ondas de pressão radiais com fases de rarefação (pressão negativa) suficientemente fortes para induzir cavitação acústica; por essa razão, deveriam ser operados apenas por pessoal certificado".

### 2.5 Tabela comparativa das quatro tecnologias

| Critério | Eletro-hidráulica | Eletromagnética | Piezoelétrica | Radial (pneumática/EM) |
|---|---|---|---|---|
| É onda de choque verdadeira? | Sim | Sim | Sim | **Não** (onda de pressão) [2],[3] |
| Rise time típico | ns (rápido, mas c/ jitter) | 5–10 ns em alta energia [4] | 5–10 ns | 1 µs – 1 ms [2],[4] |
| Pico de pressão no foco | até ~150 MPa [1] | até ~50 MPa [4] | alto, autofocado | ~15 MPa (aplicador) [2],[4] |
| Profundidade eficaz | Alta (>10 cm) | Alta (>10 cm) [4] | Alta | ~1,5 cm [4] |
| Zona focal | Grande (axial) [3] | Pequena, precisa | Pequena, precisa | Difusa/superficial |
| Consumível principal | Eletrodo (desgaste) [4] | Nenhum crítico | Nenhum crítico | Projétil/O-rings, compressor |
| Complexidade de fabricação | Média (alta tensão + refletor) | Média-alta (bobina + lente/refletor de precisão) | Alta (centenas de cristais + eletrônica multicanal) | Baixa-média (mecânica + compressor) |
| Custo relativo do gerador | Médio | Médio-alto | Alto | **Baixo** |
| Manutenção | Troca periódica de eletrodo | Baixa | Baixa | Compressor, vedações, projétil |
| Aplicações típicas | Litotripsia, ESWT ósseo de alta energia | ESWT ortopédico focado, urologia | ESWT ortopédico focado de precisão | Fáscia, trigger points, tecidos superficiais |

*(Fontes consolidadas de [1], [2], [3], [4])*

### 2.6 Unfocused / Defocused Shock Wave (planar)

Alguns sistemas eletromagnéticos ou piezoelétricos podem operar em modo "não focado" (planar), no qual a energia é distribuída sobre uma área maior e mais superficial, em vez de convergir para um ponto profundo. "o termo planar shock wave therapy pode levar à ideia equivocada de que todas as ondas planas usadas em terapia extracorpórea são ondas de choque; no entanto, apenas as ondas emitidas por alguns sistemas atendem aos critérios de onda de choque (subida quase instantânea, alta pressão positiva de pico, tempo de subida muito curto e velocidade de propagação supersônica)". É usado quando se deseja tratar áreas mais extensas e superficiais (ex.: estimulação óssea difusa, tratamento de osteoporose experimental) "van der Jagt et al. estudaram ESWT não focado como tratamento potencial para osteoporose, com 3000 ondas de choque não focadas e densidade de energia de 0,3 mJ/mm²".

---

## 3. FUNDAMENTOS FÍSICOS

### 3.1 Grandezas fundamentais

- **Pressão positiva máxima (p⁺):** amplitude de pico da fase de compressão, medida no foco, em água, sob condições padronizadas. "as pressões p⁺ e p⁻ referem-se às amplitudes de pico dos pulsos positivo e negativo registrados no foco; são valores obtidos em laboratório seguindo padrões específicos e não devem ser interpretados como as pressões às quais os tecidos são expostos durante a terapia".
- **Pressão negativa (p⁻)** — fase de rarefação, relevante para cavitação.
- **Tempo de subida (rise time, tr):** "definido como o tempo necessário para a pressão aumentar de 10% a 90% de p⁺".
- **Largura de pulso a meia altura (tFWHM):** "tempo desde o instante em que a pressão excede 50% de p⁺ pela primeira vez até o instante em que a pressão cai novamente a esse valor".
- **Impedância acústica:** produto da densidade do meio pela velocidade do som nele; determina reflexão/transmissão nas interfaces de tecido "a impedância é o produto da densidade do meio pela velocidade da onda".
- **Reflexão/refração/dispersão/atenuação:** governam a distorção da onda ao atravessar múltiplas camadas de tecido, sendo especialmente críticas em interfaces com ar. "reflexão de 99% da onda ocorre em qualquer bolha de ar, de modo que o transdutor deve ser acoplado, por exemplo, com gel ultrassônico à pele do paciente; se o acoplamento for perturbado por bolhas, a energia que chega ao corpo do paciente diminui significativamente e a eficácia terapêutica é reduzida"; e a onda refletida em uma interface de menor impedância se inverte, aumentando o risco de dano tecidual: "quando uma onda se propaga de um meio de maior impedância acústica para um de menor impedância, como do tecido mole para o ar, o pulso de pressão se inverte e é refletido como uma rarefação, o que aumenta o risco de dano tecidual por cavitação e ruptura; por essa razão, direcionar ondas de pressão para cavidades preenchidas com ar, como os pulmões, pode ser perigoso".
- **Cavitação acústica:** colapso de microbolhas, gerando microjatos e ondas de choque secundárias — mecanismo dual (benéfico e potencialmente lesivo). "a cavitação ocorre quando o pulso de pressão positivo de uma onda de choque comprime microbolhas; a fase de rarefação seguinte e a alta pressão dentro das bolhas fazem com que elas se expandam até colapsar violentamente em algumas centenas de microssegundos; esse colapso é tão intenso que gera microjatos e ondas de choque secundárias, que podem causar dano tecidual localizado".
- **Energy Flux Density (EFD ou ED):** energia transmitida por unidade de área, por pulso (mJ/mm²), calculada para o pulso positivo isoladamente ou para a onda completa. "a EFD é a energia transmitida por unidade de área por pulso; pode ser calculada tanto para o pulso positivo isoladamente quanto para a onda completa (positiva e negativa)". É um parâmetro amplamente usado, mas seu papel tem sido superestimado: "mesmo que se correlacione com a mecanotransdução, sua importância tem sido superestimada", e a soma simples EFD × nº de pulsos **não** equivale à energia total de forma trivial: "há publicações proeminentes que assumem que o produto entre ED e número de impulsos é a quantidade total de energia, mas isso não leva em conta que o tamanho do foco varia muito com diferentes níveis de energia, e a pressão declina do centro para a margem, de modo que se deveriam considerar os diversos níveis de pressão dentro do foco como isóbaras".
- **Zonas focais:** dependem do limiar escolhido. "a mais usada é a chamada zona focal de -6 dB, definida como o volume dentro do qual a pressão positiva de pico atinge pelo menos 50% do máximo; outras zonas focais comumente relatadas são definidas por limiares de 5 MPa e 10 MPa; nos litotritores extracorporais, essas zonas focais tipicamente se assemelham à forma de um charuto, com o eixo mais longo alinhado ao eixo do feixe".
- **Momento/Impulso (M = m·v, em N·s):** proposto como parâmetro alternativo/complementar, potencialmente mais relevante clinicamente que EFD. "Wess e Mayer propuseram recentemente que a transferência de momento de uma onda de choque — o processo físico pelo qual a força é gerada quando a onda interage com diferentes interfaces teciduais — é um dos fatores mais influentes nas aplicações clínicas, com efeitos que vão desde a fragmentação de cálculos renais até a mecanotransdução e até a estimulação transcraniana por pulso para melhorar sintomas de Alzheimer".
- **Frequência de repetição dos pulsos (Hz) ≠ frequência/conteúdo espectral acústico:** a taxa de disparo (número de pulsos por segundo, tipicamente 1–15 Hz nos aplicadores focados e ~1–21 Hz em alguns radiais) é uma variável de protocolo clínico (dose temporal). O **conteúdo espectral** da própria onda de choque é muito mais amplo — de dezenas de kHz a dezenas de MHz — e caracteriza a forma do pulso, não a cadência dos disparos. "um pulso de choque pode ser descrito como um pulso único com uma faixa de frequência larga (de aprox. 150 kHz a 100 MHz)". Do ponto de vista clínico, a **taxa de disparo (Hz)** tem efeito documentado sobre a eficácia e o risco de cavitação em ESWL: "há evidência forte mostrando que frequências mais altas levam a cavitação aumentada, o que por sua vez reduz a eficácia do tratamento".

### 3.2 Parâmetros clinicamente mais relevantes

Segundo a síntese mais recente da literatura [2] e [6], os parâmetros que devem obrigatoriamente ser reportados e controlados no projeto de um equipamento são: p⁺, p⁻, tempo de subida, tFWHM, EFD⁺ e EFD total "para ESWT e ESWL, os seguintes parâmetros, fornecidos pelo fabricante do equipamento, devem ser reportados: pressão positiva de pico (p⁺), pressão negativa de pico (p⁻), tempo de subida (tr), largura total do pulso a meia altura (tFWHM), densidade de fluxo de energia do pulso positivo (EFD⁺) e densidade de fluxo de energia da onda completa (EFD)". O padrão internacional relevante é a norma **IEC 61846** (edição 2025, atualizada e expandida para cobrir também ESWT ortopédico, cardíaco, neurológico e de tecidos moles) "os parâmetros de medição mais importantes para ESWL são definidos na norma internacional IEC 61846:2025; sua nova edição, publicada em janeiro de 2025, atualiza e expande as definições originais para ESWL, adaptando-as ao uso atual em ESWT, incluindo aplicações ortopédicas, cardíacas, neurológicas e de tecidos moles", complementada pela **IEC 63045:2020** para fontes não focadas, incluindo balísticas "a norma IEC 63045:2020 estabelece um arcabouço uniforme para medir e avaliar os parâmetros acústicos de dispositivos terapêuticos que geram pulsos de pressão, incluindo geradores balísticos; não cobre dispositivos de ESWL".

---

## 4. DOSE TERAPÊUTICA

A "dose" em ESWT não é um conceito único — é definida operacionalmente por uma combinação de EFD, número de pulsos, frequência de repetição e número de sessões, e **varia por indicação clínica**. Não deve ser generalizada de uma condição para outra.

### 4.1 Protocolos por indicação (evidência da literatura fornecida)

| Condição | Intensidade/EFD | Pulsos por sessão | Sessões | Fonte |
|---|---|---|---|---|
| Fasceíte plantar (baixa energia) | 0,06 mJ/mm² | 1000 | 3 semanais | [4] "três tratamentos semanais com 1000 impulsos de ondas de choque de baixa energia a 0,06 mJ/mm² parecem ser uma terapia eficaz para fasceíte plantar" |
| Fasceíte plantar / tendinopatias em geral | Baixa | 1500–2000 | 3 (a cada 1–2 semanas) | [6], Tabela 2 |
| Tendinite calcificante do ombro (alta energia) | 0,32 mJ/mm² (alta) vs. 0,08 mJ/mm² (baixa) | 1500–2000 | 3–4 (a cada 1–2 semanas) | [3],[6] "Gerdesmeyer et al. mostraram que ESWT de alta energia (0,32 mJ/mm²) produziu melhores resultados que ESWT de baixa energia (0,08 mJ/mm²), mas também que a ESWT de baixa energia foi capaz de dissolver o "calcário"" |
| Fratura de consolidação tardia/pseudartrose (osso, alta energia) | 0,35–0,70 mJ/mm² | 2000–4000 | 1–4 (a cada 1–2 semanas) | [4],[6] "embora existam hoje estudos que descrevem ESWT ósseo com dispositivos de energia não alta, só se pode recomendar tratamento de alta energia com dispositivos focados, como aplicado nas publicações com resultados positivos, com dispositivos eletro-hidráulicos e eletromagnéticos e níveis de energia de 0,35 mJ/mm² a 0,70 mJ/mm²" |
| Necrose avascular da cabeça femoral (alta energia) | Alta (não detalhado em mJ/mm² nas fontes) | 4000–6000 | 1–2 (a cada 1–2 semanas) | [6], Tabela 2 |
| Síndrome miofascial trapézio / dor lombar | Baixa | 1000 | 4–10 (1–2/semana) | [6], Tabela 2 |
| Osteoartrose de joelho | 0,12–0,25 mJ/mm² (EFD moderada) | 2000–4000 | 4 (a cada 1–2 semanas) | [6] "EFD moderada (0,12 a 0,25 mJ/mm²) parece apresentar melhores resultados em termos de dor e função, sem diferença encontrada entre receber 2000 e 4000 pulsos por sessão" |
| Limite de segurança tendínea (referência de dano) | > 0,28 mJ/mm² não deve ser usado clinicamente; 0,6 mJ/mm² causou necrose em coelhos | — | — | [4],[3] "Rompe et al. demonstraram efeitos dose-dependentes de ondas de choque sobre o tendão de Aquiles em coelhos, sugerindo que densidade de fluxo de energia superior a 0,28 mJ/mm² não deve ser usada clinicamente no tratamento de distúrbios tendíneos"; "Rompe et al. mostraram que níveis de energia muito altos podem causar dano tecidual, como por exemplo 0,6 mJ/mm² de densidade de fluxo de energia causando necrose de tendões em coelhos" |

### 4.2 Observação de engenharia crítica

A dose recomendada varia **em mais de uma ordem de grandeza de EFD** e em número de pulsos entre indicações (de ~1000 pulsos de baixa energia para fáscia plantar a 4000–6000 pulsos de alta energia para necrose femoral). Isso significa que **um dispositivo de baixo custo com faixa de energia fixa ou muito estreita restringe fortemente o público de indicações atendíveis** — decisão de projeto central discutida na Seção 12 e 17.

---

## 5. APLICAÇÕES CLÍNICAS E NÍVEL DE EVIDÊNCIA

| Aplicação | Tecnologia típica | Evidência (nível, conforme [6]) | Observações |
|---|---|---|---|
| Fasceíte plantar | Focada e radial | **1+** (forte) | "um meta-análise de 13 artigos (1185 pacientes) constatou que pacientes tratados com ESWT tiveram maior redução da dor e melhora funcional, além de retorno ao trabalho mais rápido, comparados a diferentes grupos-controle" |
| Epicondilite lateral (cotovelo de tenista) | Focada e radial | **1+**, porém controverso | Resultados mistos: "um artigo relatou que ESWT em epicondilite radial rapidamente se estabeleceu, mas certamente apresenta os piores resultados entre as indicações reconhecidas", enquanto [6] classifica com evidência 1+ em meta-análise maior |
| Tendinite calcificante do ombro | Focada (alta energia preferida) | **1+** | "só se pode recomendar tratamento de alta energia com dispositivos focados; há também estudo (Cacchio) comparando radial e focada, com melhores resultados para o dispositivo radial, embora essa avaliação não seja compartilhada por todos os usuários" |
| Síndrome da dor trocantérica maior | Focada | **1+** | "Heaver et al. relataram, em ensaio clínico randomizado com 104 pacientes, que aos 12 meses o grupo tratado com ondas de choque teve maior melhora de dor e função que o grupo tratado com infiltração de corticoide guiada por ultrassom" |
| Retardo de consolidação/pseudartrose óssea | Focada, alta energia | **1+** | "um meta-análise de 1737 pacientes com pseudartroses e retardos de consolidação relatou taxas de sucesso de 62% a 83% com ESWT" |
| Tendinopatia patelar (joelho do saltador) | Focada e radial | **1-** | "uma revisão sistemática recente mostrou que o tratamento com ondas de choque tem pouco efeito de curto prazo comparado a placebo, mas parece ter efeito significativo sobre a dor comparado a tratamento conservador" |
| Tendinopatia de Aquiles | Focada e radial | **1-** | Efeito pequeno sobre dor/função a curto prazo, comparável a outros tratamentos conservadores [6] |
| Necrose avascular da cabeça femoral (estágios iniciais) | Focada, alta energia | **1-** | "um meta-análise de seis ensaios clínicos randomizados (256 pacientes) relatou que ESWT parece produzir melhora de dor e função na osteonecrose da cabeça femoral, especialmente em estágios iniciais (ARCO I e II), com benefícios mantidos a longo prazo" |
| Osteoartrose de joelho | Focada/radial | **1-** | "um meta-análise de 32 ensaios (2408 pacientes) constatou que ondas de choque produziram maior redução de dor e melhora funcional que placebo, medicação oral, ultrassom, ácido hialurônico e corticoides intra-articulares" |
| Síndrome do túnel do carpo | Radial (melhores resultados) e focada | **1-** | "uma revisão sistemática de 10 estudos (433 pacientes) constatou que ondas de choque radiais teriam melhores resultados que ondas de choque focadas" |
| Dor lombar / síndrome miofascial trapézio | Radial (extenso)/focada (pontual) | **1-** | "a extensa terapia de músculos e fáscia é usualmente realizada com dispositivos radiais, e a busca por pontos-gatilho e seu tratamento estático é mais provavelmente realizado com tratamento focado" |
| Bone marrow edema syndrome (quadril) | Focada, alta energia | **2-** | [6] |
| Osteíte púbica | Focada | **1-** | [6] |
| Doença de Kienböck / coccigodinia | Focada | **3** (série de casos) | [6] |

*(Fonte principal desta tabela consolidada: [6], De la Corte-Rodríguez et al. 2023, complementada por [3], [4] e [7])*

---

## 6. COMPARAÇÃO PROFUNDA FOCUSED × RADIAL

| Dimensão | Onda de Choque Focada | Onda de Pressão Radial |
|---|---|---|
| Profundidade eficaz | > 10 cm [4] | ~1,5 cm [4] |
| Pressão de pico | 50–150 MPa [1],[4] | ~15 MPa [4] |
| Tempo de subida | 5–10 ns (alta energia) [4] | 1 µs – 1 ms [2],[4] |
| EFD útil | Ampla faixa, inclusive alta energia (até 0,7 mJ/mm² em osso) [4] | Tipicamente mais baixa e localizada na superfície |
| Tamanho da região tratada | Pontual/focal (mm a poucos cm³) | Área ampla, por varredura manual |
| Precisão de mira | Alta (requer localização, às vezes por imagem) | Baixa exigência de mira — aplicador varre a região |
| Mecanismo de geração | Eletro-hidráulico/eletromagnético/piezoelétrico (água, alta tensão) | Pneumático/eletromagnético (ar comprimido/solenoide) |
| Custo do gerador | Médio–alto | **Baixo** |
| Complexidade de fabricação | Média–alta (alta tensão, precisão de foco) | Baixa–média |
| Manutenção | Eletrodo (eletro-hidráulica) ou baixa (demais) | Compressor, vedações, projétil |
| Conforto do paciente | Menor (mais doloroso em energias altas) | Maior |
| Aplicações mais adequadas | Osso profundo, calcificações, tecido profundo, foco preciso | Fáscia, trigger points, músculo superficial, varredura extensa |
| Nível de evidência típico | Frequentemente 1+ nas indicações profundas/localizadas | Frequentemente 1+/1- nas indicações superficiais/difusas |

**Quando uma tecnologia pode substituir a outra:** para indicações superficiais (fasceíte plantar, síndrome miofascial, trigger points musculares) há evidência de eficácia comparável entre focada e radial "há publicações que mostraram bons resultados tanto para dispositivos focados quanto radiais [em fasceíte plantar]". **Quando não é adequado substituir:** para alvos profundos (necrose femoral, pseudartrose de ossos longos, tendinite calcificante profunda do ombro), a radial é fisicamente inadequada, pois a energia não atinge a profundidade necessária "usar ondas de pressão radiais para tratar condições profundas não faz sentido". Não se deve, portanto, assumir que "focada é sempre superior" — é superior apenas para as indicações que exigem profundidade e precisão; para indicações superficiais extensas, a radial é tecnicamente mais adequada e mais barata.

---

## 7. ARQUITETURA DOS EQUIPAMENTOS — DECOMPOSIÇÃO DE ENGENHARIA

### 7.1 Fluxo de blocos genérico

```
[Fonte de energia elétrica] → [Eletrônica de potência / carregador de capacitor
  ou driver de bobina ou driver piezo ou compressor+solenoide]
        → [Elemento gerador do pulso: eletrodo em água | bobina+membrana | matriz piezo | projétil+aplicador]
              → [Transformação/focalização acústica: refletor elipsoidal | lente/refletor hiperbólico | geometria esférica autofocante | (radial: sem focalização)]
                    → [Acoplamento (gel/membrana/água) → pele → tecido → região terapêutica]
        (paralelo) → [Sistema de controle: MCU, sensores, interface, software]
        (paralelo) → [Sistema de refrigeração, quando aplicável]
```

### 7.2 Componentes por tecnologia

| Bloco funcional | Eletro-hidráulica | Eletromagnética | Piezoelétrica | Radial |
|---|---|---|---|---|
| Fonte de energia | Rede AC + fonte de alta tensão (kV) | Rede AC + fonte de média tensão | Rede AC + fonte de alta tensão | Rede AC + compressor de ar (ou solenoide) |
| Eletrônica de potência | Carregador de capacitor + spark gap/tiristor de disparo | Driver de corrente pulsada para bobina (IGBT/SCR) | Driver multicanal de alta tensão para matriz piezo | Válvula solenoide/eletroválvula pneumática, driver de bobina (versão EM) |
| Elemento gerador | Par de eletrodos + refletor semi-elipsoidal em câmara de água | Bobina plana ou cilíndrica + membrana metálica | Matriz de cristais piezocerâmicos em casca esférica | Projétil + tubo-guia + damper |
| Focalização | Geometria do refletor (fixa) | Lente acústica (plana) ou refletor hiperbólico (cilíndrica) | Geometria esférica (autofocante, fixa) | Nenhuma (aplicador plano/côncavo/convexo define padrão) |
| Meio acústico | Água (câmara) | Água/gel (acoplamento) | Água (câmara) | Ar (interno) + gel/pele (acoplamento) |
| Sensores | Hidrofone (calibração), tensão do capacitor | Corrente de bobina, tensão | Tensão de disparo por canal | Pressão do compressor, contagem de disparos |
| Consumível/manutenção crítica | Eletrodo | Nenhum crítico | Nenhum crítico | Projétil, O-rings, filtro do compressor |
| Interface/software | Painel de controle, seleção de energia/frequência | Idem, controle direto no handpiece em modelos modernos [W9] | Idem | Painel + pedal |
| Mecanismo de posicionamento | Manual (handpiece) ou fixo (mesa, ESWL) | Manual | Manual | Manual |

---

## 8. PARÂMETROS DE PROJETO

| Parâmetro | Unidade | Significado | Influência clínica | Influência no projeto |
|---|---|---|---|---|
| Tensão de disparo | kV | Energiza o elemento gerador | Determina p⁺ e EFD | Define isolamento elétrico, custo dos componentes de alta tensão |
| Corrente de descarga | A (pico) | Energia entregue ao elemento | Junto à tensão, define energia do pulso | Dimensiona capacitores, chaveamento (IGBT/tiristor), dissipação térmica |
| Potência média | W | Energia/tempo | Define ritmo de tratamento (Hz) | Dimensiona fonte, refrigeração |
| Energia por pulso | mJ | Energia mecânica entregue | Correlaciona com EFD e profundidade de efeito | Define capacitância/tensão necessárias |
| Pressão de pico (p⁺, p⁻) | MPa | Amplitude mecânica no foco/aplicador | Efeito terapêutico e limiar de dano | Define geometria do gerador/refletor, resistência mecânica |
| EFD | mJ/mm² | Densidade de energia por pulso | Dose terapêutica (§4) | Calibração, controle de software |
| Frequência de disparo | Hz | Cadência de pulsos | Afeta cavitação/eficácia (ESWL) [2] | Define ciclo de trabalho da eletrônica, aquecimento |
| Nº de pulsos por sessão | — | Dose total | Protocolo clínico (§4) | Vida útil do consumível (eletrodo/projétil), UX do software |
| Profundidade focal | mm | Onde o pico de pressão ocorre | Alcance do alvo terapêutico | Geometria do refletor/lente, distância de acoplamento |
| Diâmetro focal (zona -6dB) | mm | Extensão lateral do efeito | Precisão necessária de mira | Geometria do transdutor |
| Duração do pulso (tFWHM) | µs/ns | Forma temporal do pulso | Relacionada a cavitação/mecanotransdução | Projeto do circuito de disparo |
| Temperatura do transdutor | °C | Segurança térmica | Conforto/segurança do paciente | Refrigeração (ar/água), ciclo de trabalho |
| Força de contato do aplicador | N | Qualidade do acoplamento acústico | Eficácia (evita perda de energia por ar) [2] | Sensor de força, eventual atuação robótica (§13) |
| Posição/orientação do aplicador | mm / graus | Localização do alvo | Precisão terapêutica | Sistema de posicionamento/fixação (manual vs. robótico) |

---

## 9. BENCHMARKING DE PRODUTOS COMERCIAIS

**Nota de metodologia:** os documentos científicos fornecidos não trazem tabelas de preço/especificação comercial detalhadas por modelo (são artigos clínicos/físicos, não catálogos). Os dados abaixo com especificações de produto foram obtidos por pesquisa complementar em páginas de fabricantes/distribuidores (identificadas [W#]) e devem ser tratadas como **fonte secundária/comercial**, não como evidência científica.

| Fabricante | Modelo | Tecnologia | Focused/Radial | Parâmetros informados | Preço informado | Brasil/ANVISA |
|---|---|---|---|---|---|---|
| Storz Medical (Suíça) | DUOLITH SD1 T-TOP "ultra" | Eletromagnética (fonte cilíndrica) | Focada + radial (modular) | Handpiece Sepia, controle de energia/frequência no próprio handpiece [W9] | US$ 60.000–120.000 (novo); US$ 30.000–70.000 (usado) [W11] | não informado |
| Storz Medical | Duolith (linha geral) | Eletromagnética | Focada | não detalhado nas fontes | US$ 40.000–75.000 (faixa geral citada por concorrente) [W8] | não informado |
| CECBRA (Brasil) | "Ondas de Choque" (radial) | Pneumática | Radial | 220V/110V; 350 VA ±10%; 50–5500 disparos (passos de 50); 1–15 Hz; EFD 1,6–50 mJ/cm²; pressão 1–5 bar; peso 9,45 kg; dimensões 185×500×380 mm [W2],[W6] | não informado (revendedores não divulgam publicamente) | Registro ANVISA 80689309001 [W2],[W6] |
| Ibramed/Thork (Brasil, revenda ShopFisio) | Thork (com 1 aplicador) | não informado | Radial (provável) | não informado | A partir de R$ 62.951,00 (pacote combinado, valor pode incluir outro equipamento) [W5] | não informado |
| BioChoque (Brasil) | Linha radial nacional (montagem com componentes Storz) | Pneumática | Radial | não detalhado | não informado | Registro ANVISA 81722119002 [W7] |

**Observações de engenharia sobre o benchmarking:**
1. **Não há, nas fontes disponíveis, um equipamento focado (eletro-hidráulico/eletromagnético/piezoelétrico) fabricado no Brasil** — os produtos nacionais localizados (CECBRA, BioChoque) são todos **radiais pneumáticos**, o que é coerente com a menor complexidade e custo dessa tecnologia (§2.4, §11).
2. A diferença de preço entre um radial nacional (dezena de milhares de reais, por extrapolação dos preços de mercado de estética análogos [W1]) e um focado importado (US$ 40.000–120.000, ou seja, ~R$ 220.000–650.000 em câmbio de referência) é de **uma ordem de grandeza**, evidenciando que a tecnologia focada é o gargalo de custo real, não a terapia em si.
3. Preço de sessão ao paciente no Brasil: "o preço médio da sessão de terapia por ondas de choque é de 500 reais" — dado de mercado (não uma especificação de equipamento), mas relevante para o caso de negócio do HU/clínica.

---

## 10. MERCADO BRASILEIRO

| Item | Situação |
|---|---|
| Fabricantes nacionais localizados | CECBRA e BioChoque, ambos fabricantes de equipamentos **radiais pneumáticos** [W2],[W6],[W7] |
| Fabricantes estrangeiros com presença no Brasil | não informado nas fontes disponíveis (Storz Medical não confirmado com distribuidor brasileiro nas fontes consultadas) |
| Registro ANVISA (radiais nacionais) | Confirmado para CECBRA (80689309001) [W2],[W6] e BioChoque (81722119002) [W7] — **fonte secundária/comercial**, não uma norma oficial consultada diretamente |
| Registro ANVISA (equipamentos focados importados) | não informado |
| Classificação regulatória detalhada (classe de risco ANVISA) | não informado — recomenda-se verificação direta na base de dados da ANVISA antes de qualquer decisão de projeto |
| Preços de equipamento nacional radial | não informado publicamente pelos fabricantes pesquisados (modelo de venda por orçamento) |
| Preço de sessão clínica (mercado, não equipamento) | ~R$ 500 por sessão, segundo clínica privada consultada [W4] — **fonte secundária** |
| Assistência técnica nacional | BioChoque anuncia suporte técnico em São Paulo com "componentes Storz e montagem nacional" [W7] — sugere um modelo de negócio de montagem local com peças importadas |
| Barreiras de entrada | Inferidas (não citadas explicitamente nas fontes): necessidade de registro ANVISA, conformidade com normas de segurança elétrica (IEC 60601-1) e EMC (IEC 60601-1-2) — confirmadas como normas certificadas pelos produtos CECBRA [W2] |

**Distinção de confiabilidade das fontes:** todas as informações desta seção vêm de páginas comerciais de fabricantes/distribuidores (fonte secundária de marketing), não de bases de dados oficiais (ANVISA, INPI) nem de artigos científicos. Recomenda-se, na fase seguinte do projeto, consulta direta ao portal de consultas de produtos da ANVISA para confirmar classe de risco e requisitos regulatórios exatos.

---

## 11. ANÁLISE DE CUSTO (QUALITATIVA)

Como nenhuma fonte fornece uma planilha de custo de fabricação (BOM) de equipamentos comerciais, a análise a seguir é **qualitativa**, baseada na decomposição de engenharia (§7) e no contraste de preços observado (§9).

### 11.1 Custo de hardware (ordenado do mais crítico ao menos crítico, por tecnologia focada)

1. **Eletrônica de potência de alta tensão** (carregador de capacitor + chaveamento) — provavelmente o maior custo relativo em eletro-hidráulica e eletromagnética, dado o requisito de isolamento e confiabilidade em ambiente médico.
2. **Elemento gerador**: matriz piezoelétrica (centenas de cristais + fiação individual) é provavelmente o componente unitário mais caro entre as três tecnologias focadas, por complexidade de manufatura; eletrodo eletro-hidráulico é mais barato por unidade, porém consumível recorrente; bobina eletromagnética fica em posição intermediária.
3. **Refletor/lente de focalização** — usinagem de precisão (elipsoide, hiperboloide) tem custo de fabricação não trivial se feita localmente sem escala.
4. **Sistema de acoplamento/câmara de água e vedações** — custo moderado, mas crítico para confiabilidade (vazamentos).
5. **Aplicador radial (projétil + tubo + damper + compressor)** — comparativamente **o mais barato** dos elementos geradores, o que explica a predominância de fabricantes nacionais em radiais (§10).
6. **Estrutura mecânica, gabinete, ergonomia do handpiece** — custo moderado, mas influencia fortemente a percepção de qualidade/profissionalismo do produto.
7. **Sensores** (hidrofone de calibração, força de contato, temperatura) — tipicamente baixo custo unitário, mas hidrofones de calibração de precisão (fibra óptica ~100 µm, conforme referenciado em [1]) são itens especializados e caros se comprados prontos "nowadays elas são usualmente medidas com um hidrofone de sonda de fibra óptica usando uma fibra de vidro de diâmetro de aproximadamente 100 µm".

### 11.2 Custo de fabricação
Usinagem de precisão do refletor/lente e calibração/teste de cada unidade (verificação de campo de pressão em tanque de água) são etapas que tradicionalmente exigem laboratório e hidrofone certificado — **etapa não trivial de terceirizar a baixo custo** e que provavelmente domina o custo de fabricação de sistemas focados.

### 11.3 Custo de operação
Eletro-hidráulica tem custo de operação elevado por causa da troca periódica de eletrodos; radial tem custo de operação moderado (compressor, projéteis, vedações); eletromagnética e piezoelétrica têm custo de operação mais baixo.

### 11.4 Custo regulatório
Certificação de segurança elétrica (IEC 60601-1), EMC (IEC 60601-1-2), gerenciamento de risco (ISO 14971) e, quando aplicável, conformidade com IEC 61846 (caracterização do campo de pressão) representam custo fixo significativo, relativamente mais pesado para pequenas séries — argumento a favor de modularização e reaproveitamento de plataforma certificada (§12).

---

## 12. OPORTUNIDADES DE REDUÇÃO DE CUSTO

| Alteração proposta | Redução de custo potencial | Impacto clínico | Impacto técnico | Risco | Viabilidade |
|---|---|---|---|---|---|
| Adotar tecnologia **radial pneumática** como plataforma principal, em vez de focada | Alta (ordem de grandeza, conforme §9) | Restringe indicações a tecidos superficiais (fasceíte plantar, trigger points, tendinopatias superficiais) — **não serve** para necrose óssea profunda, pseudartrose ou tendinite calcificante profunda | Reduz drasticamente a complexidade eletrônica (sem alta tensão de kV) | Baixo, se o escopo clínico for definido corretamente (ver §17/§20) | **Alta** |
| Nacionalizar/produzir localmente o compressor, tubo-guia e projétil | Média | Nenhum (não altera a física do tratamento se as tolerâncias forem mantidas) | Requer controle de qualidade dimensional do tubo-guia e do projétil (tolerância afeta reprodutibilidade do pulso [3]) | Médio (variação de pulso a pulso se a manufatura for imprecisa) | Alta |
| Modularizar o sistema (gerador + console + aplicador intercambiável) | Média | Nenhum direto | Facilita manutenção e futura adição de um segundo modo (ex.: módulo focado opcional) | Baixo | Alta |
| Usar compressor de ar comercial (COTS) em vez de compressor médico proprietário | Alta | Nenhum, desde que a vazão/pressão seja suficiente e filtrada adequadamente | Precisa validar ruído, vibração e conformidade elétrica | Médio (uso de peça não "medical grade" precisa de validação/certificação adicional) | Média |
| Simplificar a interface para um conjunto mínimo de parâmetros (energia, frequência, contagem de pulsos) em vez de software complexo com múltiplos protocolos pré-configurados | Média | Nenhum, se o protocolo mínimo cobrir as indicações do HU | Reduz custo de desenvolvimento de firmware/UI | Baixo | Alta |
| Reduzir sensores não essenciais (ex.: retirar hidrofone de calibração embarcado, calibrar só na fábrica/manutenção) | Média | Nenhum direto, desde que a calibração de fábrica seja confiável e haja plano de recalibração periódica | Reduz custo de BOM recorrente | Médio (perda de verificação em tempo real da dose entregue) | Média |
| Reduzir mecanismos: eliminar posicionamento robótico motorizado na primeira geração, usar braço passivo ou aplicação manual assistida | Alta | Nenhum, se a aplicação-alvo (fasceíte plantar, tendinopatias) não exigir precisão submilimétrica de mira | Reduz custo e complexidade de controle drasticamente | Baixo | **Alta (recomendado para MVP)** |
| Reduzir o tamanho/peso do console (eletrônica embarcada compacta) | Baixa-média | Nenhum | Facilita portabilidade, mas exige projeto térmico cuidadoso em volume reduzido | Baixo-médio | Média |
| Reduzir consumo elétrico (fonte chaveada eficiente) | Baixa | Nenhum | Permite uso em instalações elétricas mais simples (127V/220V padrão residencial/clínico) | Baixo | Alta |
| **NÃO recomendado:** eliminar sensor de segurança térmica ou de contagem de pulsos para reduzir custo | — | Pode comprometer segurança (superaquecimento do transdutor) e rastreabilidade da dose entregue ao paciente | — | **Alto — não deve ser adotado** | Baixa (rejeitado) |
| **NÃO recomendado:** usar componentes de alta tensão sem certificação/isolamento adequados para "baratear" um sistema focado | — | Risco elétrico ao paciente/operador | — | **Alto — não deve ser adotado** | Baixa (rejeitado) |

### Síntese da diferenciação de risco

- **Redução de custo sem impacto clínico relevante:** nacionalização de compressor/mecânica, modularização, simplificação de interface, eliminação de robótica motorizada de alta precisão para indicações superficiais.
- **Redução de custo que pode comprometer eficácia:** remoção de calibração/verificação de dose (EFD real entregue pode divergir do nominal ao longo da vida útil do consumível).
- **Redução de custo que compromete segurança e não deve ser adotada:** eliminação de proteção térmica, elétrica ou de intertravamento de segurança; uso de componentes de alta tensão sem certificação em sistemas focados.

---

## 13. ROBÓTICA

### 13.1 Onde a robótica poderia agregar valor

- **Manutenção da pressão de contato constante** do aplicador contra a pele — relevante porque a perda de acoplamento (ar entre aplicador e pele) reduz drasticamente a energia transmitida: "um dos erros mais comuns é o acoplamento inadequado das ondas de choque ao paciente; o ar preso entre a membrana do gerador e a pele do paciente é frequentemente negligenciado, mesmo podendo reduzir significativamente a transmissão de energia; pequenas bolhas de ar no meio de acoplamento, especialmente em géis ultrassônicos, podem causar atenuação considerável".
- **Repetibilidade de varredura** em tratamentos de área extensa (fáscia, síndrome miofascial) — tarefa naturalmente adequada à automação por sua natureza repetitiva.
- **Rastreamento/orientação** para manter o eixo do aplicador perpendicular à superfície, reduzindo perda de energia por reflexão oblíqua.

### 13.2 Onde a robótica NÃO parece justificar o custo (nesta fase)

Para as indicações mais baratas de "entrada" (fasceíte plantar, tendinopatias superficiais, trigger points) com **onda radial**, a literatura mostra que a aplicação é feita manualmente por fisioterapeuta/médico "varrendo" a região dolorosa, sem exigência de posicionamento submilimétrico. A automação robótica de posicionamento fino é uma exigência de **litotripsia e ESWT focado de precisão** (onde a zona focal é pequena, ver §3), não das indicações radiais superficiais. Introduzir um braço robótico completo (SCARA, cartesiano ou paralelo) em um dispositivo de baixo custo para indicações superficiais **aumentaria desnecessariamente o custo e a complexidade** sem ganho clínico proporcional, contrariando o próprio objetivo do projeto (baixo custo).

### 13.3 Papel recomendado da robótica (arquitetura mínima viável)

Um **suporte mecânico passivo/semi-ativo** (braço articulado passivo com trava de posição, tipo os usados em ultrassom/dermatologia) que:
1. Sustenta o peso do handpiece (reduz fadiga do operador em sessões longas);
2. Incorpora um sensor de força simples no aplicador, com retroalimentação visual/sonora ao operador para indicar "contato adequado" — uma forma de **controle de força assistido, não autônomo**;
3. Deixa a robótica motorizada completa (posicionamento automático XYZ, tracking por imagem) como evolução de **Conceito C** (§17), reservada para uma futura versão focada em litotripsia/tendinite calcificante de precisão, quando (e se) o produto migrar para tecnologia focada.

Esta abordagem responde diretamente à pergunta "a robótica realmente agrega valor ou aumentaria desnecessariamente o custo?": **para o escopo radial de baixo custo, um suporte passivo com sensor de força é suficiente; automação completa só se justifica ao migrar para tecnologia focada de precisão.**

---

## 14. ARQUITETURA DE CONTROLE (PROPOSTA)

```
                    ┌─────────────────────────┐
                    │   Interface (display +   │
                    │   botões/pedal)           │
                    └───────────┬──────────────┘
                                │
                    ┌───────────▼──────────────┐
                    │   Microcontrolador (MCU)  │
                    │  - seleciona EFD/energia  │
                    │  - define freq. (Hz)      │
                    │  - contagem de pulsos     │
                    │  - lógica de segurança    │
                    └──┬─────────┬─────────┬────┘
                       │         │         │
        ┌──────────────▼──┐ ┌────▼─────┐ ┌─▼─────────────────┐
        │ Driver do        │ │ Sensor   │ │ Sensor de força de │
        │ elemento gerador │ │ de       │ │ contato do         │
        │ (válvula/bobina/ │ │ temp.    │ │ aplicador          │
        │ HV, conforme     │ │ (aplicador│ │ (opcional, robusto │
        │ tecnologia)      │ │ /gerador) │ │ para radial)       │
        └──────────────────┘ └──────────┘ └────────────────────┘
                       │
        ┌──────────────▼──────────────┐
        │ Interlock de segurança/parada│
        │ de emergência (hardware,     │
        │ independente do firmware)    │
        └──────────────────────────────┘
```

Elementos essenciais:
- **Monitoramento de pressão/energia** — idealmente com verificação periódica via hidrofone em manutenção (não necessariamente embarcado, ver §12);
- **Monitoramento de temperatura** do compressor/gerador — proteção contra superaquecimento;
- **Monitoramento de força de contato** — proteção contra tratamento com acoplamento inadequado (ver §13);
- **Detecção de falhas** (queda de pressão do compressor, falha do sensor) com corte automático de disparo;
- **Botão de emergência físico**, independente do firmware (norma de segurança elétrica/gerenciamento de risco).

---

## 15. SEGURANÇA

### 15.1 Segurança clínica

- **Contraindicações gerais:** "contraindicações são coagulopatia severa para ESWT de alta energia, e ESWT com foco no feto ou embrião e foco em infecção severa".
- **Risco em interfaces de ar (pulmão/intestino):** "deve-se garantir que os pulmões não estejam no campo sonoro, pois isso pode levar a lacerações e sangramento ou pneumotórax"; e de forma consistente, "reflexão de 99% da onda ocorre em qualquer bolha de ar", tornando qualquer cavidade aérea um ponto de risco.
- **Dano tecidual por excesso de energia:** "densidade de fluxo de energia superior a 0,28 mJ/mm² não deve ser usada clinicamente no tratamento de distúrbios tendíneos"; overtreatment com protocolos fixos de alta energia é um erro documentado.
- **Riscos específicos do radial:** cavitação induzida por fase de rarefação suficientemente forte "dispositivos balísticos podem emitir ondas de pressão radiais com fases de rarefação suficientemente fortes para induzir cavitação acústica; uso impróprio pode causar dano tecidual, motivo pelo qual completar um curso de certificação deveria ser exigência obrigatória, não só para médicos, mas também para fisioterapeutas e veterinários".
- **Efeitos colaterais esperados (não complicações):** "o tratamento em si é desagradável ou doloroso como efeito colateral, não uma complicação; ESWT pode causar vermelhidão e hematomas superficiais na pele devido à dor durante o ESWT; o paciente pode desenvolver reação vago-vasal e ficar tonto".
- **Contraindicação de gestação, tumor e crescimento ósseo:** "contraindicações incluem coagulopatias mal controladas, infecção aguda, gravidez, aplicação direta sobre a placa de crescimento, tecido oncológico na área a ser tratada, metástases tumorais, mieloma múltiplo, linfoma e ruptura tendínea completa" (Tabela 4 de [6]).

### 15.2 Segurança do equipamento/robô

- Risco elétrico: alta tensão em sistemas eletro-hidráulico/eletromagnético/piezoelétrico exige isolamento galvânico e caixa selada — item crítico de certificação (IEC 60601-1).
- Risco mecânico: projétil acelerado em sistema radial deve ter batente/damper confiável para não expelir o projétil.
- Risco de posicionamento incorreto: relevante principalmente se/quando o projeto evoluir para robótica motorizada (Conceito C, §17) — exigiria limites de curso por software E hardware, redundantes.
- Falha de sensores/software: qualquer falha do sensor de força/temperatura deve resultar em parada segura (fail-safe), não em continuação do tratamento.

---

## 16. REGULAMENTAÇÃO (NÃO EXAUSTIVA — VERIFICAR DIRETAMENTE COM A ANVISA)

| Item | Situação nas fontes disponíveis |
|---|---|
| Classificação ANVISA do dispositivo | não informado nas fontes científicas fornecidas; produtos comerciais radiais nacionais possuem registro (números citados em §9/§10), mas a classe de risco específica não foi confirmada em fonte primária |
| Norma de caracterização do campo de pressão (ondas de choque focadas) | IEC 61846 (edição 1998, atualizada em 2025) "IEC 61846: 1998-04, "Ultrasonics - Pressure pulse lithotripters - Characteristics of fields"" e "a nova edição, publicada em janeiro de 2025, atualiza e expande as definições originais para ESWL, adaptando-as ao uso atual em ESWT" |
| Norma de caracterização de fontes não focadas/balísticas | IEC 63045:2020 "a norma IEC 63045:2020 estabelece um arcabouço uniforme para medir e avaliar os parâmetros acústicos de dispositivos terapêuticos que geram pulsos de pressão, incluindo geradores balísticos" |
| Segurança elétrica geral / EMC | IEC 60601-1 / IEC 60601-1-2 — citadas como normas certificadas em produto comercial nacional [W2],[W6]; **não confirmadas em fonte científica primária como obrigatórias para este tipo de dispositivo no Brasil** — recomenda-se verificação regulatória formal |
| Gerenciamento de risco | não citado explicitamente nas fontes; prática internacional recomenda ISO 14971, a ser confirmada com órgão regulador |
| Diretrizes de sociedades médicas | ISMST publica recomendações de boas práticas e guidelines de operação "conforme publicado na página da International Society for Medical Shockwave Treatment (ISMST), recomenda-se registrar todos os parâmetros possíveis nos documentos clínicos" |

**Recomendação explícita de engenharia:** antes de qualquer decisão de arquitetura final, a equipe deve consultar diretamente o portal de registros da ANVISA e, se possível, o próprio Dr. Clécio Yuhara e o setor de Engenharia Clínica do HU-USP, para confirmar a classe de risco exigida e o caminho regulatório (registro pleno vs. notificação simplificada), pois isso pode alterar significativamente o cronograma e o custo do projeto.

---

## 17. PROPOSTAS DE ARQUITETURA

### Conceito A — Baixo custo máximo (Radial pneumático manual)

- **Arquitetura:** console compacto com compressor de ar comercial adaptado, eletroválvula, handpiece com projétil balístico e três aplicadores intercambiáveis (plano, côncavo, convexo) — replicando a arquitetura já validada comercialmente por fabricantes nacionais radiais [W2],[W6].
- **Tecnologia de geração:** pneumática radial.
- **Componentes principais:** compressor COTS, eletroválvula, tubo-guia + projétil, MCU simples, display básico, pedal.
- **Vantagens:** menor custo absoluto; menor risco elétrico; manutenção simples; já validado tecnicamente por concorrentes nacionais.
- **Desvantagens:** limitado a indicações superficiais (fasceíte plantar, tendinopatias superficiais, trigger points, síndrome miofascial) — **não atende** necrose óssea, pseudartrose profunda ou tendinite calcificante profunda.
- **Custo relativo:** Baixo.
- **Riscos:** menor risco técnico; risco de mercado (baixa diferenciação frente a concorrentes já existentes, exigindo diferenciação por preço/serviço/robótica assistiva).
- **Dificuldade de desenvolvimento:** Baixa-Média.
- **Potencial de mercado:** Alto para clínicas de fisioterapia/reabilitação e HU, mas commoditizado.

### Conceito B — Equilíbrio custo/desempenho (Eletromagnética focada simplificada)

- **Arquitetura:** gerador eletromagnético de coil plana com lente acústica fixa (foco único, não ajustável — elimina a complexidade do foco variável dos produtos premium), console com fonte de média tensão, handpiece fixo.
- **Tecnologia de geração:** eletromagnética focada.
- **Componentes principais:** bobina + membrana, lente acústica de foco fixo, driver de corrente pulsada, MCU, display.
- **Vantagens:** acessa indicações de maior evidência clínica de alto impacto (calcificações, pseudartrose, osso) sem o consumível de eletrodo da eletro-hidráulica nem a complexidade de matriz multicanal da piezoelétrica.
- **Desvantagens:** ainda exige eletrônica de média/alta tensão (maior custo e complexidade regulatória que o Conceito A); foco fixo reduz flexibilidade de profundidade de tratamento.
- **Custo relativo:** Médio.
- **Riscos:** técnico moderado (fabricação de bobina/lente de precisão localmente); regulatório moderado (maior classe de risco provável).
- **Dificuldade de desenvolvimento:** Alta.
- **Potencial de mercado:** Alto (diferenciação real frente à ausência de fabricante nacional focado), mas exige mais tempo/investimento em P&D.

### Conceito C — Solução robótica (Radial ou focada com posicionamento assistido)

- **Arquitetura:** Conceito A ou B associado a um braço de suporte (passivo, com sensor de força — ver §13.3) ou, em uma segunda geração, um mecanismo de posicionamento motorizado leve (ex.: mecanismo dedicado de 2-3 graus de liberdade, não um braço robótico industrial completo) para tratamentos repetitivos de varredura ou aplicações que exijam maior repetibilidade (ex.: protocolos de pesquisa/ensaio clínico do próprio HU).
- **Tecnologia de geração:** herdada do Conceito A ou B.
- **Componentes principais:** os do conceito-base + estrutura de suporte + sensor de força + (opcional) atuadores.
- **Vantagens:** melhora repetibilidade e reduz fadiga do operador; abre caminho para estudos comparativos de dose entregue.
- **Desvantagens:** aumenta custo e complexidade de controle e certificação (risco mecânico adicional).
- **Custo relativo:** Médio-Alto (função da complexidade do mecanismo escolhido).
- **Riscos:** técnico e regulatório mais altos que A/B isoladamente.
- **Dificuldade de desenvolvimento:** Alta.
- **Potencial de mercado:** Nicho (pesquisa acadêmica, ensino em PMR3540, HU como early adopter), mas alinhado ao tema "Robótica Médica" da disciplina.

---

## 18. MATRIZ DE DECISÃO

| Critério | Peso | Conceito A (Radial manual) | Conceito B (EM focada) | Conceito C (Robótico) |
|---|---|---|---|---|
| Custo | 20% | 5 | 3 | 2 |
| Eficácia potencial (amplitude de indicações) | 15% | 3 | 4 | 4 |
| Segurança | 15% | 5 | 3 | 3 |
| Complexidade | 15% | 5 | 2 | 2 |
| Fabricação nacional | 10% | 5 | 3 | 3 |
| Manutenção | 10% | 4 | 3 | 3 |
| Disponibilidade de componentes | 5% | 5 | 3 | 3 |
| Profundidade de tratamento | 5% | 2 | 5 | 5 |
| Capacidade de automação futura | 5% | 3 | 3 | 5 |
| **Pontuação ponderada (0–5)** | 100% | **4,35** | **3,15** | **3,00** |

*(Escala: 1 = pior, 5 = melhor; pesos justificados pela prioridade do projeto — baixo custo e segurança como requisitos dominantes de um MVP acadêmico/HU, seguidos por complexidade/fabricabilidade local, deixando profundidade de tratamento e automação como diferenciais de evolução futura, não requisitos de primeira geração.)*

**Conclusão da matriz:** o **Conceito A (radial pneumático manual)** apresenta a melhor pontuação para um primeiro protótipo funcional de baixo custo compatível com o escopo e o cronograma típico de uma disciplina de graduação, servindo de plataforma sobre a qual o Conceito C (suporte com sensor de força) pode ser incrementalmente adicionado.

---

## 19. LACUNAS DA LITERATURA

- **Mecanismo biológico ainda não plenamente estabelecido:** "quais mudanças físicas são necessárias para o efeito clínico ainda é objeto de investigação; afirmações definitivas ainda não podem ser feitas".
- **Ausência de protocolos padronizados entre estudos:** "a falta de protocolos unificados a serem aplicados às mesmas indicações clínicas dificulta tirar conclusões sólidas; muitos estudos comparam ondas de choque com diferentes tratamentos conservadores, dificultando estabelecer o papel das ondas de choque frente a outras terapias".
- **Divergência entre estudos sobre epicondilite lateral:** resultados vão de "sem benefício sobre placebo" a "melhores resultados a longo prazo que corticoide" — nível de evidência contestado mesmo dentro da mesma indicação [7].
- **Falta de dados de engenharia/custo publicados:** nenhuma das fontes científicas fornece BOM (lista de materiais) ou custo de fabricação de equipamentos comerciais — um "dado que seria necessário" para dimensionar com precisão o Conceito B (eletromagnética focada).
- **Ausência de estudo direto comparando radial × focada em ESWT ortopédico de baixo custo no contexto brasileiro** — não localizado nas fontes.
- **Dados que seriam necessários para validar um novo equipamento:** caracterização do campo de pressão em tanque de água (hidrofone, conforme IEC 61846/63045), testes de reprodutibilidade pulso a pulso, testes de segurança elétrica/EMC, e um estudo piloto comparativo de eficácia clínica (mesmo que pequeno) frente a um equipamento comercial de referência.

---

## 20. CONCLUSÃO

1. **Qual tecnologia parece mais adequada para um equipamento de baixo custo?** A tecnologia **radial pneumática**, por apresentar a menor complexidade eletrônica (sem alta tensão), o menor custo de componentes e já ser fabricada nacionalmente com registro ANVISA — desde que o escopo clínico do HU seja compatível com as indicações superficiais para as quais essa tecnologia é fisicamente adequada (fasceíte plantar, tendinopatias superficiais, trigger points).
2. **Quais componentes representam os maiores desafios?** Na radial: o compressor/eletroválvula e a reprodutibilidade do projétil/tubo-guia. Se o projeto evoluir para focada: a eletrônica de alta tensão e a focalização de precisão (lente/refletor).
3. **Onde existe maior oportunidade de redução de custo?** Na escolha da tecnologia de geração (radial vs. focada) — é a decisão que domina o custo total, muito mais do que otimizações incrementais dentro de uma mesma tecnologia (§9, §11).
4. **O que pode ser simplificado sem comprometer segurança?** Interface de usuário, robótica motorizada (substituída por suporte passivo), calibração embarcada em tempo real (substituída por calibração periódica em manutenção) — nunca os sistemas de proteção térmica, elétrica e de intertravamento.
5. **A solução deveria ser focused ou radial?** **Radial**, para a primeira geração de baixo custo alinhada às indicações mais frequentes e de melhor relação custo-evidência (fasceíte plantar, tendinopatias, trigger points).
6. **Qual arquitetura parece mais promissora?** **Conceito A**, evoluindo incrementalmente para o **Conceito C** (suporte com sensor de força), conforme a Matriz de Decisão (§18).
7. **Qual papel a robótica deveria desempenhar?** Suporte passivo e sensoriamento de força na primeira geração; posicionamento motorizado apenas como evolução futura, se e quando o projeto migrar para tecnologia focada de precisão.
8. **Quais experimentos seriam necessários para validar o conceito?** Caracterização do campo de pressão (bancada com hidrofone/sensor de pressão em água), medição de força de contato do aplicador, testes de reprodutibilidade do pulso, e testes preliminares de segurança elétrica.
9. **Quais são os maiores riscos?** Regulatório (classe de risco ANVISA não confirmada nas fontes disponíveis — requer verificação direta), clínico (uso fora de indicação, ex.: aplicar radial em condição que exigiria focada), e de reprodutibilidade mecânica (projétil/tubo-guia fabricados localmente sem controle dimensional adequado).
10. **Qual deveria ser o próximo passo do projeto?** (a) validar com o Dr. Clécio Yuhara o escopo clínico exato a ser atendido no HU (indicações prioritárias); (b) consultar a ANVISA sobre a classe regulatória aplicável; (c) construir uma bancada de caracterização de pulso (mesmo que rudimentar, com sensor de pressão piezoelétrico e osciloscópio) para validar qualquer protótipo; (d) desenvolver um protótipo mínimo do Conceito A com compressor COTS antes de investir em qualquer geração focada.

---

## SEÇÃO ESPECIAL — INSIGHTS DE ENGENHARIA (10 descobertas mais importantes)

1. **Descoberta:** Radial ≠ onda de choque verdadeira; é uma onda de pressão de baixa penetração.
   **Evidência:** [2],[3],[4] (§1.3, §2.4).
   **Implicação:** o marketing de "radial shock wave" não deve orientar a escolha de arquitetura; a decisão deve ser guiada pela profundidade real exigida pela indicação clínica-alvo do HU.

2. **Descoberta:** A energia declarada (EFD × pulsos) não é uma medida trivial de "dose total", pois o foco muda de tamanho com a energia.
   **Evidência:** [3],[4] (§3.1).
   **Implicação:** o firmware de controle não deve apresentar ao operador uma "energia total" simplista sem ressalva metodológica.

3. **Descoberta:** O acoplamento (ar entre aplicador e pele) é a causa de erro mais subestimada na prática clínica.
   **Evidência:** [1],[2] (§7, §13, §15).
   **Implicação:** um sensor de força/contato simples tem retorno desproporcional de qualidade clínica para um custo baixo — deve ser priorizado sobre robótica de posicionamento fino.

4. **Descoberta:** A profundidade de penetração cai de >10 cm (focada) para ~1,5 cm (radial).
   **Evidência:** [4] (§2.4, §6).
   **Implicação:** define de forma definitiva o escopo de indicações atendíveis por um dispositivo radial de baixo custo.

5. **Descoberta:** A dose terapêutica varia mais de uma ordem de grandeza entre indicações (0,06 a 0,7 mJ/mm²).
   **Evidência:** [3],[4],[6] (§4).
   **Implicação:** o dispositivo deve ter faixa de energia ajustável ampla, mesmo em versão de baixo custo, sob pena de atender apenas uma fração das indicações.

6. **Descoberta:** Frequência de disparo elevada aumenta cavitação e pode reduzir eficácia (em ESWL, extrapolável com cautela ao ESWT).
   **Evidência:** [2] (§2.1, §3.1).
   **Implicação:** o firmware não deve permitir frequências de disparo excessivas por padrão; usar valores validados na literatura como default.

7. **Descoberta:** Não existe, nas fontes localizadas, fabricante nacional de equipamento **focado**; toda a produção nacional identificada é radial.
   **Evidência:** [W2],[W6],[W7] (§9, §10).
   **Implicação:** um eventual Conceito B (focado nacional) endereçaria uma lacuna real de mercado, mas com risco técnico e regulatório significativamente maior.

8. **Descoberta:** ESWT tem efeitos colaterais esperados (dor, hematoma) que não são complicações, mas a literatura também documenta dano tecidual em energias excessivas.
   **Evidência:** [3],[4] (§4.1, §15.1).
   **Implicação:** o software deve limitar EFD/nº de pulsos a faixas validadas por indicação, não deixar liberdade irrestrita ao operador.

9. **Descoberta:** A evidência clínica de melhor qualidade (1+) concentra-se em fasceíte plantar, epicondilite, tendinite calcificante do ombro, síndrome trocantérica e retardo de consolidação óssea — nem todas acessíveis por radial.
   **Evidência:** [6] (§5).
   **Implicação:** o Conceito A atende plenamente 2 das 5 indicações de maior evidência (fasceíte plantar e, com ressalvas, epicondilite/síndrome trocantérica superficial), mas não atende retardo de consolidação óssea nem tendinite calcificante profunda — informação crítica para alinhar expectativas com o Dr. Clécio Yuhara.

10. **Descoberta:** Não há consenso mecanístico definitivo, mas a hipótese de mecanotransdução e o achado emergente de liberação de vesículas extracelulares (exossomos) são as linhas mais promissoras.
    **Evidência:** [3],[5] (§1.4).
    **Implicação:** não é necessário resolver o mecanismo biológico para construir um equipamento eficaz — mas o projeto deve garantir que os parâmetros físicos entregues (EFD, pressão, número de pulsos) sejam **reprodutíveis e mensuráveis**, já que são esses os parâmetros controláveis pelo engenheiro, independentemente do mecanismo biológico final.

---

## SEÇÃO ESPECIAL — RECOMENDAÇÃO FINAL

**Tecnologia sugerida:** onda de pressão radial pneumática (Conceito A), como primeira geração.

**Arquitetura:** console compacto com compressor comercial adaptado, eletroválvula de disparo, handpiece com projétil balístico, três aplicadores intercambiáveis (plano/côncavo/convexo), suporte passivo articulado com sensor de força de contato (elemento simplificado do Conceito C).

**Principais componentes:** compressor COTS filtrado, eletroválvula pneumática, tubo-guia e projétil calibrados, MCU com firmware de limites de segurança por indicação, display simples, pedal, sensor de força no aplicador, sensor de temperatura do compressor.

**Parâmetros-alvo (com base nos protocolos documentados, §4):** faixa de EFD ajustável de aproximadamente 0,06 a 0,3 mJ/mm² (cobrindo fasceíte plantar, tendinopatias superficiais e trigger points — não cobrindo indicações ósseas profundas), frequência de disparo de 1 a 15 Hz, 1.000 a 4.000 pulsos por sessão.

**Estratégia de redução de custo:** priorizar componentes pneumáticos comerciais (COTS) sobre desenvolvimento de eletrônica de alta tensão; modularizar o aplicador; simplificar a interface a um conjunto mínimo e seguro de parâmetros.

**Papel da robótica:** suporte passivo com sensor de força na primeira geração; posicionamento motorizado apenas em versões futuras, condicionado à eventual migração para tecnologia focada.

**Principais riscos:** confirmação da classe regulatória ANVISA; escopo clínico do HU pode incluir indicações que exigem tecnologia focada (não atendida pelo Conceito A) — **este ponto deve ser validado explicitamente com o Dr. Clécio Yuhara antes de congelar a arquitetura**; reprodutibilidade mecânica do conjunto projétil/tubo-guia se fabricado localmente.

**Experimentos necessários:** bancada de caracterização de pulso de pressão (sensor piezoelétrico + osciloscópio, mesmo sem hidrofone certificado em primeira instância), medição de força de contato do aplicador, ensaio de reprodutibilidade pulso a pulso, e testes preliminares de segurança elétrica antes de qualquer teste em tecido/paciente.

**Próximos passos:** (1) reunião de escopo clínico com Dr. Clécio Yuhara para confirmar as indicações prioritárias do HU; (2) consulta regulatória preliminar (ANVISA); (3) construção de bancada de caracterização; (4) protótipo funcional do Conceito A; (5) avaliação incremental de suporte passivo com sensor de força (Conceito C simplificado).

O objetivo não é a solução de menor custo isolada, mas o melhor compromisso entre **custo × eficácia × segurança × complexidade × viabilidade regulatória**, e por esse critério o Conceito A, com evolução planejada para o Conceito C, é a recomendação desta análise.

---

## REFERÊNCIAS

**Documentos científicos fornecidos:**

[1] Dietz-Laursonn K. Basic physical principles. ISMST — International Society for Medical Shockwave Treatment, 2016-07-13.

[2] Loske AM. Clarifying misconceptions in the medical use of shock waves and radial pressure waves: Insights into common errors and the physical principles behind them. *Medical Research Archives*, 2025;13(8). https://doi.org/10.18103/mra.v13i8.6799

[3] Auersperg V, Trieb K. Extracorporeal shock wave therapy: an update. *EFORT Open Reviews*, 2020;5:584-592. https://doi.org/10.1302/2058-5241.5.190067

[4] Wang CJ. Extracorporeal shockwave therapy in musculoskeletal disorders. *Journal of Orthopaedic Surgery and Research*, 2012;7:11. https://doi.org/10.1186/1749-799X-7-11

[5] Ryskalin L, Fulceri F, D'Agostino MC, Vetrano M, Vulpiani MC, Gesi M. Recent Advances in Shockwave Therapy for Musculoskeletal and Soft-Tissue Disorders. *Life*, 2025;15:1912. https://doi.org/10.3390/life15121912

[6] De la Corte-Rodríguez H, Román-Belmonte JM, Rodríguez-Damiani BA, Vázquez-Sasot A, Rodríguez-Merchán EC. Extracorporeal Shock Wave Therapy for the Treatment of Musculoskeletal Pain: A Narrative Review. *Healthcare*, 2023;11:2830. https://doi.org/10.3390/healthcare11212830

**Fontes de mercado/comerciais (pesquisa complementar, não peer-reviewed):**

[W1] TudoBelo Estética — Aparelhos de Ondas de Choque. https://www.tudobeloestetica.com.br/eletroterapia/aparelho-ondas-de-choque

[W2] Casa da Estética — Aparelho de Ondas de Choque CECBRA 110V. https://www.casadaestetica.com.br/aparelho-de-ondas-de-choque-110v-cecbra

[W3] Medmart — Ondas de Choque CECBRA. https://www.medmart.com.br/ondas-de-choque-cecbra-aparelho-de-ondas-de-choque-pneumaticas

[W4] Dr. Eduardo Araújo Pires — Terapia por Ondas de Choque, preço por sessão. https://dreduardoaraujopires.com.br/terapia-por-ondas-de-choque-preco-por-sessao/

[W5] ShopFisio — Terapia por Ondas de Choque, produtos e equipamentos. https://m.shopfisio.com.br/aparelhos-eletroterapia/terapia-por-ondas-de-choque

[W6] HS Med — Aparelho de Ondas de Choque CECBRA. https://www.hsmed.com.br/ondas-de-choque-cecbra

[W7] BioChoque. https://biochoque.com.br/

[W8] SoftWave TRT — Storz Duolith Machines Compared. https://softwavetrt.com/storz-duolith-machines-compared/

[W9] Storz Medical — DUOLITH SD1 T-TOP Focused Shockwave Therapy. https://www.storzmedical.com/us/disciplines-and-products/eswt-products/duolith-sd1-t-top-ultra/

[W10] Remington Medical — Storz Medical Shockwave Therapy Canada. https://remingtonmedical.com/collections/storz-medical-shockwave

[W11] The Device Pulse — DUOLITH SD1 Review: Price, Specs, Verdict. https://thedevicepulse.com/devices/duolith/

[W12] Vale Medical — Storz Duolith SD1 Ultra Modular Shockwave. https://valemedical.com/products/storz-medical-duolith-sd1-ultra/

---

*Documento preparado como Estudo Técnico (Documento 1) do projeto de Robótica Médica PMR3540 — EPUSP, em atendimento à demanda do Dr. Clécio Seiji Yuhara (Ortopedia, HU-USP). Ver Documento 2 (apresentação executiva) em arquivo separado.*
