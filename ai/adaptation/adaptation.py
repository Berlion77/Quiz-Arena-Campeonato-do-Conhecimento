from ai.difficulty.levels import level_up
from ai.agents.virtual_agent import create_opponent


def get_weak_areas(history, min_answers=3, threshold=0.5):
    """Areas com percentagem de acertos abaixo de `threshold`, da pior para a menos ma."""
    stats = {}
    for h in history:
        t = stats.setdefault(h["area"], [0, 0])
        t[0] += h["correct"]
        t[1] += 1
    weak = [(a, c / n) for a, (c, n) in stats.items() if n >= min_answers and c / n < threshold]
    return [a for a, _ in sorted(weak, key=lambda x: x[1])]


def adapt_difficulty(player_level, weak_areas):
    """Devolve 3 adversarios: um abaixo, um igual e um acima do jogador."""
    bonus = {a: 0.10 for a in weak_areas}   # nas areas fracas, os adversarios jogam melhor
    return [create_opponent(level_up(player_level, -1), "Bot A", bonus),
            create_opponent(player_level, "Bot B", bonus),
            create_opponent(level_up(player_level, +1), "Bot C", bonus)]
