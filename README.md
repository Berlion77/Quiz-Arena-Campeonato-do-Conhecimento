# Quiz Arena – Campeonato do Conhecimento

Jogo de perguntas e respostas em que o jogador compete contra agentes virtuais (adversários controlados por Inteligência Artificial) com diferentes níveis de conhecimento. O jogo avalia o jogador em várias áreas, identifica as suas dificuldades e adapta os adversários ao seu desempenho.

**Equipa:** Bernardo Leão, Eduarda Malungo, Acácio dos Santos  
**Entrega:** 29 de Dezembro de 2026

## Estrutura e responsáveis

| Pasta | Responsável | Conteúdo |
|---|---|---|
| `ai/` | Bernardo Leão | Agentes virtuais, dificuldade, classificação (Scikit-learn) e adaptação |
| `questions/` | Eduarda Malungo | Banco de perguntas, NLP (spaCy), validação e pontuação |
| `ui/` | Acácio dos Santos | Ecrãs, partidas, ranking e recursos gráficos |
| `integration/` | Acácio dos Santos (com apoio de todos) | Ligação dos três módulos |
| `data/` | Partilhada | `schema.sql` e `quiz_arena.db` |
| `docs/` | Todos | Documentação de cada módulo |

Cada integrante altera **apenas as suas pastas**.

## Como começar

```bash
python -m venv venv
source venv/bin/activate          # Windows: venv\Scripts\activate
pip install -r requirements.txt
python -m spacy download pt_core_news_sm    # modelo de português do spaCy
python main.py
```

## Testes

```bash
python -m pytest -q               # todos os módulos
python -m pytest -q ai/tests      # apenas um módulo
```

## Git

Um ramo por integrante: `ai-bernardo`, `questions-eduarda`, `ui-acacio`.  
Os ramos são juntados ao `main` a partir de 24 de Dezembro, quando começa a integração.  
Nenhum módulo é considerado concluído sem testes na respectiva pasta `tests/`.

## Contratos entre módulos

As funções que cada módulo oferece aos outros estão em [`docs/architecture.md`](docs/architecture.md).
