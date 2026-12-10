# pessoas

Empregados e o ciclo de vida do vínculo.

- **UC01 Admitir empregado** → `application/admitir_empregado.py`
- **UC06 Desligar empregado** → `application/desligar_empregado.py` (esqueleto)

Fluxo da admissão: valida regras (`domain/regras.py`) → grava o empregado → publica
`pessoas.empregado_admitido` no outbox **na mesma transação** → `integracoes` envia ao eSocial
(ou abre o copiloto, se doméstico).
