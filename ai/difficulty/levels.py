"""Niveis de dificuldade dos adversarios."""

# Nivel -> probabilidade base de o adversario acertar uma pergunta de dificuldade 1
LEVELS = {"beginner": 0.40, "intermediate": 0.60, "advanced": 0.80, "expert": 0.92}
ORDER = ["beginner", "intermediate", "advanced", "expert"]

# Cada ponto de dificuldade da pergunta acima de 1 reduz a probabilidade de acerto
DIFFICULTY_PENALTY = 0.08


def level_up(level, steps=1):
    """Sobe (steps > 0) ou desce (steps < 0) de nivel, sem sair dos limites."""
    if level not in ORDER:
        raise ValueError(f"Nivel desconhecido: {level!r}. Niveis validos: {ORDER}")
    i = min(len(ORDER) - 1, max(0, ORDER.index(level) + steps))
    return ORDER[i]
