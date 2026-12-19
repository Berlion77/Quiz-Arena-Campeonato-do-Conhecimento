import random

import pytest

from ai import (adapt_difficulty, adapt_during_match, area_stats, classify_performance,
                create_opponent, get_weak_areas, opponent_answer)
from ai.classification.classifier import (DEFAULT_LEVEL, _simulate_player, evaluate_model,
                                          extract_features, train_and_save)
from ai.difficulty.levels import level_up


def entry(area, correct, difficulty=1, time=8):
    return {"area": area, "correct": correct, "time": time, "difficulty": difficulty}


# ---------- niveis ----------
def test_level_up_respects_limits():
    assert level_up("expert", 1) == "expert"
    assert level_up("beginner", -1) == "beginner"
    assert level_up("intermediate", 1) == "advanced"


def test_level_up_rejects_unknown_level():
    with pytest.raises(ValueError):
        level_up("god")


# ---------- agentes ----------
def test_agent_accuracy_follows_level():
    random.seed(0)
    q = {"area": "x", "difficulty": 1}
    for level, expected in [("beginner", 0.40), ("advanced", 0.80)]:
        bot = create_opponent(level)
        acc = sum(opponent_answer(bot, q)["correct"] for _ in range(3000)) / 3000
        assert abs(acc - expected) < 0.05


def test_higher_levels_answer_better():
    levels = ["beginner", "intermediate", "advanced", "expert"]
    accs = [create_opponent(lv).accuracy_for("x") for lv in levels]
    assert accs == sorted(accs)


def test_area_bonus_raises_accuracy():
    bot = create_opponent("intermediate", area_bonus={"history": 0.10})
    assert bot.accuracy_for("history") > bot.accuracy_for("science")


def test_harder_questions_are_answered_less_often():
    random.seed(0)
    bot = create_opponent("advanced")

    def rate(d):
        return sum(opponent_answer(bot, {"area": "x", "difficulty": d})["correct"] for _ in range(3000)) / 3000

    assert rate(3) < rate(1)


def test_answer_format_and_default_difficulty():
    bot = create_opponent("advanced")
    result = opponent_answer(bot, {"area": "x"})          # sem "difficulty"
    assert set(result) == {"correct", "time"}
    assert isinstance(result["correct"], bool) and result["time"] > 0


def test_agent_rejects_unknown_level():
    with pytest.raises(ValueError):
        create_opponent("god")


def test_accuracy_is_clamped():
    assert create_opponent("expert", area_bonus={"x": 0.5}).accuracy_for("x") == 0.98
    assert create_opponent("beginner", area_bonus={"x": -0.9}).accuracy_for("x") == 0.05


# ---------- classificacao ----------
def test_classifier_extremes(tmp_path):
    random.seed(0)
    model = train_and_save(tmp_path / "model.joblib")
    assert classify_performance(_simulate_player(0.25, 25), model) == "beginner"
    assert classify_performance(_simulate_player(0.95, 25), model) == "advanced"


def test_classifier_default_with_few_answers():
    assert classify_performance([entry("x", True)] * 3) == DEFAULT_LEVEL
    assert classify_performance([]) == DEFAULT_LEVEL


def test_extract_features_values():
    h = [entry("x", True, 3, time=4), entry("x", False, 1, time=10)]
    acc, avg_time, recent_acc, hard_acc = extract_features(h)
    assert (acc, avg_time, recent_acc, hard_acc) == (0.5, 7.0, 0.5, 1.0)


def test_model_evaluation_is_good_enough():
    result = evaluate_model(n_players=600, seed=1)
    assert result["accuracy"] > 0.70
    assert result["within_one_level"] > 0.97


# ---------- areas fracas ----------
def test_weak_areas_sorted_and_filtered():
    h = [entry("history", False)] * 4 + [entry("science", True)] * 4
    assert get_weak_areas(h) == ["history"]


def test_weak_areas_worst_first_and_ignore_few_answers():
    h = ([entry("a", False)] * 3 + [entry("b", True)] + [entry("b", False)] * 2
         + [entry("c", False)] * 2)               # c tem so 2 respostas -> ignorada
    assert get_weak_areas(h) == ["a", "b"]
    assert get_weak_areas([]) == []


def test_area_stats():
    stats = area_stats([entry("a", True), entry("a", False), entry("b", True)])
    assert stats["a"] == {"correct": 1, "total": 2, "accuracy": 0.5}
    assert stats["b"]["accuracy"] == 1.0


# ---------- adaptacao ----------
def test_adapt_returns_three_levels():
    levels = [o.level for o in adapt_difficulty("intermediate", [])]
    assert levels == ["beginner", "intermediate", "advanced"]


def test_adapt_gives_bonus_in_weak_areas():
    for bot in adapt_difficulty("intermediate", ["history"]):
        assert bot.accuracy_for("history") > bot.accuracy_for("science")


def test_adapt_clamps_at_extremes():
    assert [o.level for o in adapt_difficulty("advanced")] == ["intermediate", "advanced", "expert"]
    assert [o.level for o in adapt_difficulty("beginner")][0] == "beginner"


def test_adapt_during_match_raises_and_lowers_levels():
    bots = adapt_difficulty("intermediate")
    base = [o.level for o in bots]
    good = [entry("x", True)] * 5
    adapt_during_match(bots, good)
    assert [o.level for o in bots] == [level_up(b, 1) for b in base]
    adapt_during_match(bots, good)                       # idempotente: nao volta a subir
    assert [o.level for o in bots] == [level_up(b, 1) for b in base]
    adapt_during_match(bots, good + [entry("x", False)] * 5)
    assert [o.level for o in bots] == [level_up(b, -1) for b in base]


def test_adapt_during_match_needs_enough_answers():
    bots = adapt_difficulty("intermediate")
    base = [o.level for o in bots]
    adapt_during_match(bots, [entry("x", True)] * 3)
    assert [o.level for o in bots] == base
