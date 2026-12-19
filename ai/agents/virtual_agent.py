"""Agentes virtuais: adversarios controlados por IA com diferentes niveis de conhecimento."""
import random

from ai.difficulty.levels import DIFFICULTY_PENALTY, LEVELS


class VirtualAgent:
    def __init__(self, name, level, area_bonus=None):
        if level not in LEVELS:
            raise ValueError(f"Nivel desconhecido: {level!r}. Niveis validos: {list(LEVELS)}")
        self.name = name
        self.base_level = level          # nivel original (usado pela adaptacao durante a partida)
        self.level = level               # nivel actual
        self.area_bonus = area_bonus or {}   # ex.: {"history": +0.10}

    def accuracy_for(self, area, difficulty=1):
        """Probabilidade de acertar uma pergunta da area e dificuldade indicadas."""
        p = LEVELS[self.level] + self.area_bonus.get(area, 0.0)
        p -= DIFFICULTY_PENALTY * (difficulty - 1)
        return min(0.98, max(0.05, p))

    def answer(self, question):
        """question = {"area": str, "difficulty": 1..3}. Devolve {"correct": bool, "time": float}."""
        p = self.accuracy_for(question["area"], question.get("difficulty", 1))
        correct = random.random() < p
        time = random.uniform(4, 12) if correct else random.uniform(8, 20)
        return {"correct": correct, "time": round(time, 1)}

    def __repr__(self):
        return f"VirtualAgent(name={self.name!r}, level={self.level!r})"


def create_opponent(level, name="Bot", area_bonus=None):
    return VirtualAgent(name, level, area_bonus)


def opponent_answer(opponent, question):
    return opponent.answer(question)
