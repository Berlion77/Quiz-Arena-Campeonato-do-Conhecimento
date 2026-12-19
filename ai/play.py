"""Jogo de consola para demonstrar o modulo de IA: python -m ai.play [--seed N]

Joga contra a Ana, o Bruno e a Carla. A IA classifica o teu nivel, descobre as tuas areas
fracas e adapta os adversarios (antes e durante a partida).
A pontuacao e as perguntas aqui sao simples e servem so para a demonstracao: no jogo final
vem de questions/ (Eduarda) e a interface de ui/ (Acacio).
"""
import random
import sys
import time

from ai import (adapt_difficulty, adapt_during_match, area_stats, classify_performance,
                get_weak_areas, opponent_answer)
from ai.sample_questions import QUESTIONS

LETTERS = "ABCD"
POINTS_PER_DIFFICULTY = 10
PLAYER = "Tu"
AREA_NAMES = {"history": "História", "science": "Ciência", "geography": "Geografia"}


def pick_question(pool, used, weak_areas, rng):
    """Escolhe uma pergunta por usar; prefere as areas fracas do jogador (60% das vezes)."""
    free = [q for q in pool if q["id"] not in used]
    if not free:
        return None
    if weak_areas and rng.random() < 0.6:
        weak_pool = [q for q in free if q["area"] in weak_areas]
        if weak_pool:
            return rng.choice(weak_pool)
    return rng.choice(free)


def ask(question, input_fn, print_fn, rng):
    """Mostra a pergunta. Devolve (acertou, tempo) ou None se o jogador quiser sair."""
    options = question["options"][:]
    rng.shuffle(options)
    print_fn(f"\n[{AREA_NAMES[question['area']]} | dificuldade {question['difficulty']}] {question['text']}")
    for letter, option in zip(LETTERS, options):
        print_fn(f"  {letter}) {option}")
    start = time.monotonic()
    while True:
        try:
            raw = input_fn("Resposta (A-D, Q para sair): ").strip().upper()
        except EOFError:
            return None
        if raw == "Q":
            return None
        if len(raw) == 1 and raw in LETTERS[:len(options)]:
            chosen = options[LETTERS.index(raw)]
            return chosen == question["answer"], round(max(0.1, time.monotonic() - start), 1)
        print_fn("Opção inválida.")


def play(total_questions=12, warmup=6, input_fn=input, print_fn=print, seed=None):
    rng = random.Random(seed)
    if seed is not None:
        random.seed(seed)            # os adversarios usam o gerador global

    history, used = [], set()
    level = classify_performance(history)          # sem dados -> nivel por omissao
    opponents = adapt_difficulty(level)
    score = {PLAYER: 0, **{o.name: 0 for o in opponents}}

    print_fn("=== QUIZ ARENA - demonstração do módulo de IA ===")
    print_fn(f"Adversários: {', '.join(f'{o.name} ({o.level})' for o in opponents)}")

    for n in range(1, total_questions + 1):
        if n == warmup + 1:
            level = classify_performance(history)
            weak = get_weak_areas(history, min_answers=2)
            opponents = adapt_difficulty(level, weak)
            score.update({o.name: score.get(o.name, 0) for o in opponents})
            print_fn(f"\n--- A IA analisou as tuas {warmup} primeiras respostas ---")
            print_fn(f"Nível classificado: {level}")
            print_fn(f"Áreas fracas: {', '.join(AREA_NAMES[a] for a in weak) or 'nenhuma'}")
            print_fn(f"Novos adversários: {', '.join(f'{o.name} ({o.level})' for o in opponents)}")
        weak_now = get_weak_areas(history, min_answers=2)
        question = pick_question(QUESTIONS, used, weak_now, rng)
        if question is None:
            break
        used.add(question["id"])

        print_fn(f"\nPergunta {n}/{total_questions}")
        answered = ask(question, input_fn, print_fn, rng)
        if answered is None:
            print_fn("A sair da partida...")
            break
        correct, elapsed = answered
        history.append({"area": question["area"], "correct": correct, "time": elapsed,
                        "difficulty": question["difficulty"]})
        if correct:
            score[PLAYER] += POINTS_PER_DIFFICULTY * question["difficulty"]
        print_fn("Certo!" if correct else f"Errado. Resposta certa: {question['answer']}")

        marks = []
        for opp in opponents:
            result = opponent_answer(opp, question)
            if result["correct"]:
                score[opp.name] += POINTS_PER_DIFFICULTY * question["difficulty"]
            marks.append(f"{opp.name}: {'acertou' if result['correct'] else 'falhou'}")
        print_fn("Adversários: " + "   ".join(marks))
        adapt_during_match(opponents, history)

    # ---- resumo ----
    print_fn("\n=== RESULTADO FINAL ===")
    for name, pts in sorted(score.items(), key=lambda kv: -kv[1]):
        print_fn(f"  {name:6s} {pts:4d} pontos")
    summary = {"score": score, "history": history, "level": None, "weak_areas": []}
    if history:
        summary["level"] = classify_performance(history)
        summary["weak_areas"] = get_weak_areas(history, min_answers=2)
        print_fn(f"\nO teu nível: {summary['level']}")
        for area, s in area_stats(history).items():
            print_fn(f"  {AREA_NAMES[area]:10s} {s['correct']}/{s['total']} ({s['accuracy']:.0%})")
        if summary["weak_areas"]:
            print_fn("Deves estudar: " + ", ".join(AREA_NAMES[a] for a in summary["weak_areas"]))
    return summary


if __name__ == "__main__":
    seed = int(sys.argv[sys.argv.index("--seed") + 1]) if "--seed" in sys.argv else None
    play(seed=seed)
