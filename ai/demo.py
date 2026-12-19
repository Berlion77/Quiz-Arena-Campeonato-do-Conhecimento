"""Demonstracao do modulo de IA: python -m ai.demo"""
import random

from ai import (adapt_difficulty, adapt_during_match, area_stats, classify_performance,
                get_weak_areas, opponent_answer)

AREAS = {"history": 0.15, "science": 0.85, "geography": 0.65}   # habilidade do jogador por area


def player_answer(area, rng):
    difficulty = rng.randint(1, 3)
    ok = rng.random() < AREAS[area] - 0.08 * (difficulty - 1)
    return {"area": area, "correct": ok, "difficulty": difficulty,
            "time": round(rng.uniform(4, 12) if ok else rng.uniform(8, 20), 1)}


def main(seed=7):
    rng = random.Random(seed)
    random.seed(seed)

    history = [player_answer(rng.choice(list(AREAS)), rng) for _ in range(24)]
    level = classify_performance(history)
    weak = get_weak_areas(history)

    print("== Historico do jogador (24 respostas) ==")
    for area, s in area_stats(history).items():
        print(f"  {area:10s} {s['correct']}/{s['total']}  ({s['accuracy']:.0%})")
    print("Nivel classificado:", level)
    print("Areas fracas:", weak)

    opponents = adapt_difficulty(level, weak)
    print("\n== Adversarios ==")
    for o in opponents:
        print(f"  {o.name:6s} nivel {o.level}")

    print("\n== Partida de 10 perguntas ==")
    score = {o.name: 0 for o in opponents}
    for i in range(10):
        question = {"area": rng.choice(list(AREAS)), "difficulty": rng.randint(1, 3)}
        history.append(player_answer(question["area"], rng))
        adapt_during_match(opponents, history)
        for o in opponents:
            score[o.name] += opponent_answer(o, question)["correct"]
    print("Acertos dos adversarios:", score)
    print("Niveis no fim da partida:", {o.name: o.level for o in opponents})


if __name__ == "__main__":
    main()
