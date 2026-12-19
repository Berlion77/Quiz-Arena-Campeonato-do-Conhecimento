# Nivel -> probabilidade base de o adversario acertar
LEVELS = {"beginner": 0.40, "intermediate": 0.60, "advanced": 0.80, "expert": 0.92}
ORDER = ["beginner", "intermediate", "advanced", "expert"]


def level_up(level, steps=1):
    """Sobe (steps > 0) ou desce (steps < 0) de nivel, sem sair dos limites."""
    i = min(len(ORDER) - 1, max(0, ORDER.index(level) + steps))
    return ORDER[i]
