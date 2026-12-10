# escalas

O diferencial do produto: escalas, jornada e ponto.

- `domain/turnos.py` — Turno e SemanaDeTrabalho (Python puro).
- `domain/regras_jornada.py` — limites por vigência (44 h → 42 h com 2 folgas em 16/12/2026 → 40 h depois).
- `domain/validador.py` — valida uma semana e devolve a lista de violações.
- `domain/modelos_prontos.py` — 5x2, 12x36, meio período.
- **UC02 Montar escala** → `application/services.py`
- **UC03 Registrar ponto** → `infrastructure/models.py::MarcacaoPonto` (TODO: caso de uso e banco de horas)
