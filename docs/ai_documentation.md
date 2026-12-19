# Documentação do módulo de IA (Bernardo Leão)

Pasta: `ai/`. Linguagem: Python. Bibliotecas: Scikit-learn, NumPy, joblib.

## 1. Função do módulo

O módulo fornece os adversários virtuais do Quiz Arena e adapta-os ao desempenho do jogador:

1. **Agentes virtuais** que respondem às perguntas com diferentes níveis de conhecimento.
2. **Classificação do desempenho** do jogador (iniciante, intermédio ou avançado) com Scikit-learn.
3. **Identificação das áreas fracas** do jogador.
4. **Adaptação da dificuldade** dos adversários, antes e durante a partida.

## 2. Como usar (API pública)

```python
from ai import (classify_performance, get_weak_areas, area_stats,
                adapt_difficulty, adapt_during_match, create_opponent, opponent_answer)

level = classify_performance(history)               # "beginner" | "intermediate" | "advanced"
weak = get_weak_areas(history)                      # ["history", ...], da pior para a menos má
opponents = adapt_difficulty(level, weak)           # 3 adversários: abaixo, igual e acima do jogador
result = opponent_answer(opponents[0], question)    # {"correct": bool, "time": float}
adapt_during_match(opponents, history)              # ajusta o nível durante a partida
```

| Função | Recebe | Devolve |
|---|---|---|
| `create_opponent(level, name, area_bonus)` | nível, nome, bónus por área | `VirtualAgent` |
| `opponent_answer(opponent, question)` | adversário e pergunta | `{"correct", "time"}` |
| `classify_performance(history)` | histórico de respostas | nível do jogador |
| `get_weak_areas(history, min_answers=3, threshold=0.5)` | histórico | lista de áreas fracas |
| `area_stats(history)` | histórico | `{área: {correct, total, accuracy}}` (útil para a interface) |
| `adapt_difficulty(player_level, weak_areas)` | nível e áreas fracas | lista de 3 adversários |
| `adapt_during_match(opponents, history, window=5)` | adversários e histórico | os mesmos adversários, com o nível ajustado |

### Formato dos dados

```python
question = {"area": "history", "difficulty": 2}      # difficulty: 1, 2 ou 3 (outros campos são ignorados)
history  = [{"area": "history", "correct": True, "time": 7.5, "difficulty": 2}, ...]
```

## 3. Agentes e níveis de dificuldade

Cada nível define a probabilidade base de o adversário acertar uma pergunta de dificuldade 1:

| Nível | Probabilidade base |
|---|---|
| `beginner` | 0,40 |
| `intermediate` | 0,60 |
| `advanced` | 0,80 |
| `expert` | 0,92 |

A probabilidade final de acerto é: `base + bónus da área − 0,08 × (dificuldade − 1)`, limitada entre 0,05 e 0,98.
O tempo de resposta é sorteado: mais curto quando acerta e mais longo quando falha.

## 4. Classificação do desempenho

- **Modelo:** Random Forest (100 árvores), `RandomForestClassifier` do Scikit-learn.
- **Features:** percentagem total de acertos, tempo médio de resposta, acertos nas últimas 5 respostas e acertos nas perguntas de dificuldade 3.
- **Classes:** `beginner` (habilidade < 0,45), `intermediate` (0,45 a 0,72), `advanced` (> 0,72).
- **Poucos dados:** com menos de 5 respostas devolve `intermediate`.
- **Treino:** `python -m ai.train` treina, guarda o modelo em `ai/models/performance_model.joblib` e mostra a avaliação. Se o modelo não existir, é treinado automaticamente na primeira utilização.

### Dados de treino

Ainda não existem partidas reais, por isso o modelo é treinado com **jogadores simulados** (habilidade aleatória, 10 a 30 respostas cada). Com dados reais bastaria substituir `make_training_data` e treinar de novo.

### Avaliação (20% dos dados para teste, 1000 jogadores simulados)

| Métrica | Resultado |
|---|---|
| Precisão global | 78,0% |
| Erros só para o nível vizinho | 99,5% |
| F1 `beginner` / `intermediate` / `advanced` | 0,88 / 0,59 / 0,80 |

O nível `intermediate` é o mais difícil porque fica entre os outros dois: um jogador perto de uma fronteira de habilidade, com poucas respostas, é inevitavelmente ambíguo. Em 99,5% dos casos o erro é para o nível vizinho, e nunca de iniciante para avançado.

## 5. Áreas fracas

`get_weak_areas` calcula a percentagem de acertos por área e devolve as que estão abaixo de 50%, da pior para a menos má. Áreas com menos de 3 respostas são ignoradas, por falta de dados.

## 6. Adaptação da dificuldade

**Antes da partida** (`adapt_difficulty`): cria três adversários (Ana, Bruno e Carla) com um nível abaixo, igual e acima do jogador. Nas áreas fracas do jogador, os adversários recebem um bónus de +0,10 na probabilidade de acerto, para o desafiar onde ele mais precisa.

**Durante a partida** (`adapt_during_match`): olha para as últimas 5 respostas do jogador.

| Acertos recentes | Efeito nos adversários |
|---|---|
| 80% ou mais | sobem um nível em relação ao nível original |
| 30% ou menos | descem um nível |
| entre 30% e 80% | voltam ao nível original |

A função é idempotente (pode ser chamada após cada pergunta sem acumular alterações), porque usa sempre o nível original do adversário (`base_level`) como referência.

## 7. Como executar e testar

```bash
python -m ai.play                 # JOGO de consola: jogas contra a Ana, o Bruno e a Carla
python -m ai.demo                 # demonstração automática (sem jogador)
python -m ai.train                # treina e avalia o modelo
python -m pytest -q ai/tests      # 25 testes
```

`python -m ai.play` usa as perguntas de exemplo de `ai/sample_questions.py` (24 perguntas em 3 áreas), só para demonstrar o módulo. O banco real fica em `questions/`. Na partida, as primeiras 6 perguntas servem para a IA conhecer o jogador; depois ela classifica o nível, identifica as áreas fracas, cria novos adversários e passa a fazer mais perguntas das áreas fracas.

## 8. Limitações e melhorias futuras

- O modelo é treinado com dados simulados; os resultados reais podem diferir.
- Os adversários não respondem de facto às perguntas: simulam acertos com uma probabilidade. Para respostas reais, seria preciso um banco de respostas por adversário.
- As probabilidades dos níveis e o limiar de 50% das áreas fracas foram escolhidos por julgamento e podem ser afinados após testes com jogadores reais.
