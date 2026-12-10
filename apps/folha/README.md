# folha

Cálculos trabalhistas. O domínio é Python puro e versionado por data.

- `domain/encargos.py` — Strategy de encargos por tipo de empregador (doméstico, MEI, empresa).
- `domain/calculos/` — um arquivo por cálculo: férias, 13º, (TODO) rescisão, hora extra, DSR.
- `domain/simulador.py` — custo mensal e anual de um empregado (porta de entrada do produto).
- **UC05 Fechar folha** → `application/fechar_folha.py` (esqueleto)
- **UC04 Programar férias** → `domain/calculos/ferias.py` + TODO caso de uso

⚠️ Alíquotas marcadas com "confirmar" vieram do plano e precisam de revisão de um contador.
