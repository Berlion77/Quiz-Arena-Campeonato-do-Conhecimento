# Documentacao do modulo de IA (Bernardo Leao)

## Funcao do modulo
Agentes virtuais, classificacao do desempenho do jogador, identificacao de areas fracas e adaptacao dos adversarios.

## Fluxo
1. A interface guarda o historico de respostas do jogador.
2. `classify_performance(history)` devolve o nivel do jogador (Random Forest, Scikit-learn).
3. `get_weak_areas(history)` devolve as areas com menos de 50% de acertos.
4. `adapt_difficulty(level, weak_areas)` devolve tres adversarios (abaixo, igual e acima do jogador).
5. `opponent_answer(opponent, question)` devolve se o adversario acertou e o tempo.

## Features do classificador
Percentagem de acertos, tempo medio, acertos recentes (ultimas 5) e acertos nas perguntas de dificuldade 3.

## Treino
O modelo e treinado com jogadores simulados (ainda nao ha dados reais):
`python -c "from ai.classification.classifier import train_and_save; train_and_save()"`

TODO: precisao no conjunto de teste, exemplos de utilizacao, limitacoes.
