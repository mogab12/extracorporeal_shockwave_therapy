# Simulação acoplada v6

Modelo elétrico-magnético-mecânico de um disparo, com passo de 1 µs, usado na Entrega 2.

| Arquivo | O que faz |
|---|---|
| `sim6.py` | Modelo: bobina (`coil`), disparo com corrente regulada por histerese e corte pela posição (`shot`), dimensionamento da corrente para uma velocidade-alvo (`size`), densidade de energia na ponteira (`efd`), limite térmico (`f_term`), rajada com recarga do banco (`burst`) |
| `emsim2.py` | Versão anterior do modelo acoplado (usada pelas varreduras) |
| `configs.py` | As três configurações (Referência 56 V, Otimizada 24 V, Econômica) e a avaliação de cada uma. Gera `configs.json` |
| `bom.py` | Lista de materiais com preços de 19/10/2026 e links; marca o que é estimativa. Gera `bom_totals.json` |
| `figs.py` | Figuras da Entrega 2 (gravadas em `fig/`) |
| `*.json` | Resultados salvos: configurações, varredura de tensão (`vsweep`), de rigidez da mola (`ksweep`), cascata de perdas (`waterfall`), totais do orçamento |

Requisitos: `pip install numpy scipy matplotlib`

```
python3 configs.py     # avalia as 3 configurações
python3 bom.py         # totais do orçamento
mkdir -p fig && python3 figs.py
```

Hipótese principal: L(x) em sino com L₀ = 0,455 mH e ΔL/L₀ = 3 (com carcaça). Trocar pelos valores do ensaio 1 assim que medidos (`coil(dL_ratio=...)`).
