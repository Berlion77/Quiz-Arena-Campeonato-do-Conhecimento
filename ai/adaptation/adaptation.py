"""Areas fracas do jogador e adaptacao da dificuldade dos adversarios."""
from ai.agents.virtual_agent import create_opponent
from ai.difficulty.levels import level_up

OPPONENT_NAMES = ["Ana", "Bruno", "Carla"]
WEAK_AREA_BONUS = 0.10


def area_stats(history):
    """Estatisticas por area: {area: {"correct": int, "total": int, "accuracy": float}}."""
    stats = {}
    for h in history:
        s = stats.setdefault(h["area"], {"correct": 0, "total": 0})
        s["correct"] += int(h["correct"])
        s["total"] += 1
    for s in stats.values():
        s["accuracy"] = s["correct"] / s["total"]
    return stats


def get_weak_areas(history, min_answers=3, threshold=0.5):
    """Areas com percentagem de acertos abaixo de `threshold`, da pior para a menos ma.

    Areas com menos de `min_answers` respostas sao ignoradas (poucos dados).
    """
    stats = area_stats(history)
    weak = [(a, s["accuracy"]) for a, s in stats.items()
            if s["total"] >= min_answers and s["accuracy"] < threshold]
    return [a for a, _ in sorted(weak, key=lambda x: x[1])]


def adapt_difficulty(player_level, weak_areas=None):
    """Devolve 3 adversarios: um abaixo, um igual e um acima do nivel do jogador.

    Nas areas fracas do jogador os adversarios jogam melhor (bonus de acerto).
    """
    bonus = {a: WEAK_AREA_BONUS for a in (weak_areas or [])}
    return [create_opponent(level_up(player_level, step), name, dict(bonus))
            for step, name in zip((-1, 0, +1), OPPONENT_NAMES)]


def adapt_during_match(opponents, history, window=5, high=0.8, low=0.3):
    """Ajusta o nivel dos adversarios com base nas ultimas `window` respostas do jogador.

    - acertos >= high: os adversarios sobem um nivel em relacao ao nivel original;
    - acertos <= low: descem um nivel;
    - caso contrario voltam ao nivel original.
    E idempotente (pode ser chamada apos cada pergunta sem acumular alteracoes).
    """
    recent = history[-window:]
    if len(recent) < window:
        return opponents
    acc = sum(h["correct"] for h in recent) / window
    step = 1 if acc >= high else (-1 if acc <= low else 0)
    for opp in opponents:
        opp.level = level_up(opp.base_level, step)
    return opponents
