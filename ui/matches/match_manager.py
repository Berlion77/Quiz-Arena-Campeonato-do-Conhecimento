def run_match():
    """Conduz uma partida completa.

    Fluxo previsto (TODO Acacio):
      1. escolher os adversarios com ai.adapt_difficulty(player_level, weak_areas)
      2. por cada ronda: questions.get_question(area, difficulty)
      3. validar a resposta do jogador (questions.validate_answer) e obter as dos
         adversarios (ai.opponent_answer)
      4. calcular pontos com questions.calculate_score
      5. guardar resultados em data/ e mostrar ui.screens.results_screen
    """
    raise NotImplementedError
