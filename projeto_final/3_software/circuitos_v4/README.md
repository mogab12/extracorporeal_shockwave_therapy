# Circuitos v4

Gera os esquemas e as simulações de circuito do documento `../../2_projeto_eletronico/Circuitos_Equivalentes_v4.pdf`.

| Arquivo | O que faz |
|---|---|
| `c_console.py` | Esquema do console (fonte, banco, meia-ponte, laço de corrente) |
| `c_modes.py` | Os três modos da meia-ponte assimétrica |
| `c_domains.py` | Circuitos equivalentes nos domínios elétrico, magnético e mecânico |
| `blocks.py` | Diagramas de blocos |
| `simfigs.py` | Figuras de simulação dos circuitos |
| `emsim2.py` | Modelo acoplado elétrico-magnético-mecânico (meia-ponte assimétrica) |

Requisitos: `pip install numpy scipy matplotlib schemdraw`

```
python3 c_console.py; python3 c_modes.py; python3 c_domains.py; python3 blocks.py; python3 simfigs.py
```

As figuras saem em `fig/`.
