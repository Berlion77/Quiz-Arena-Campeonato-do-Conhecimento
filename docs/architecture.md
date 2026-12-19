# Arquitectura

Cada modulo e independente e oferece funcoes simples aos outros. A interface (`ui/`) e o centro do jogo.

```
ui/ + integration/  -->  ai/          (adversarios, nivel do jogador, areas fracas)
ui/ + integration/  -->  questions/   (perguntas, validacao, pontuacao)
ui/                 -->  data/        (guarda resultados e historico)
questions/          -->  data/        (banco de perguntas)
```

## Formato dos dados (a confirmar ate 19 Dez)

```python
question = {"id": 1, "area": "history", "difficulty": 2, "text": "...", "answer": "..."}   # difficulty: 1, 2 ou 3
history  = [{"area": "history", "correct": True, "time": 7.5, "difficulty": 2}, ...]
opponent_answer(...) -> {"correct": True, "time": 6.8}
```

## Funcoes de cada modulo

| Modulo | Funcao | Devolve |
|---|---|---|
| `questions` | `get_question(area, difficulty)` | Uma pergunta |
| `questions` | `validate_answer(question, answer)` | `True` / `False` |
| `questions` | `calculate_score(question, correct, time)` | Pontos |
| `ai` | `create_opponent(level, name, area_bonus)` | Um adversario |
| `ai` | `opponent_answer(opponent, question)` | `{"correct", "time"}` |
| `ai` | `classify_performance(history)` | `"beginner"`, `"intermediate"` ou `"advanced"` |
| `ai` | `get_weak_areas(history)` | Lista de areas fracas |
| `ai` | `adapt_difficulty(player_level, weak_areas)` | Lista de 3 adversarios |
| `ai` | `adapt_during_match(opponents, history)` | Os mesmos adversarios com o nivel ajustado (chamar apos cada pergunta) |
| `ai` | `area_stats(history)` | Acertos por area (para mostrar na interface) |
| `ui` | `run_match()` | Conduz uma partida |
