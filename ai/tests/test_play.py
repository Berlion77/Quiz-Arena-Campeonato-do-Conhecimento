from ai.play import play
from ai.sample_questions import QUESTIONS


def test_sample_questions_are_valid():
    ids = [q["id"] for q in QUESTIONS]
    assert len(ids) == len(set(ids))
    for q in QUESTIONS:
        assert q["answer"] in q["options"] and len(set(q["options"])) == 4
        assert q["difficulty"] in (1, 2, 3)
        assert q["area"] in ("history", "science", "geography")


def test_full_match_runs_and_scores():
    lines = []
    summary = play(input_fn=lambda prompt: "A", print_fn=lines.append, seed=3)
    assert len(summary["history"]) == 12
    assert set(summary["score"]) == {"Tu", "Ana", "Bruno", "Carla"}
    assert summary["level"] in ("beginner", "intermediate", "advanced")
    assert any("RESULTADO FINAL" in line for line in lines)


def test_player_can_quit():
    answers = iter(["A", "A", "Q"])
    summary = play(input_fn=lambda prompt: next(answers), print_fn=lambda *_: None, seed=1)
    assert len(summary["history"]) == 2


def test_invalid_input_is_asked_again():
    answers = iter(["x", "9", "A", "Q"])
    lines = []
    summary = play(input_fn=lambda prompt: next(answers), print_fn=lines.append, seed=1)
    assert len(summary["history"]) == 1
    assert lines.count("Opção inválida.") == 2
