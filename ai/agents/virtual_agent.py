import random
from ai.difficulty.levels import LEVELS


class VirtualAgent:
    def __init__(self, name, level, area_bonus=None):
        self.name = name
        self.level = level
        self.area_bonus = area_bonus or {}   # ex.: {"history": +0.10}

    def accuracy_for(self, area):
        p = LEVELS[self.level] + self.area_bonus.get(area, 0.0)
        return min(0.98, max(0.05, p))

    def answer(self, question):
        """question = {"area": str, "difficulty": 1..3}"""
        p = self.accuracy_for(question["area"]) - 0.08 * (question["difficulty"] - 1)
        correct = random.random() < p
        time = random.uniform(4, 12) if correct else random.uniform(8, 20)
        return {"correct": correct, "time": round(time, 1)}


def create_opponent(level, name="Bot", area_bonus=None):
    return VirtualAgent(name, level, area_bonus)


def opponent_answer(opponent, question):
    return opponent.answer(question)
