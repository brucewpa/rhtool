# empregadores

A conta do cliente. Cada `Empregador` é um **tenant**: toda tabela de negócio tem `empregador_id`.

- `domain/tipos.py` — tipos de empregador (doméstico, MEI, empresa) e o que cada um pode fazer.
- `application/services.py` — porta pública usada pelos outros apps (`obter_perfil`).
