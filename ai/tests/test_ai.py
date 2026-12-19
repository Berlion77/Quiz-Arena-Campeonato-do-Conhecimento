import random

from ai.adaptation.adaptation import adapt_difficulty, get_weak_areas
from ai.agents.virtual_agent import create_opponent, opponent_answer
from ai.classification.classifier import _simulate_player, classify_performance, train_and_save


def test_agent_accuracy_follows_level():
    random.seed(0)
    q = {"area": "x", "difficulty": 1}
    for level, expected in [("beginner", 0.40), ("advanced", 0.80)]:
        bot = create_opponent(level)
        acc = sum(opponent_answer(bot, q)["correct"] for _ in range(3000)) / 3000
        assert abs(acc - expected) < 0.05


def test_classifier_extremes(tmp_path):
    random.seed(0)
    model = train_and_save(tmp_path / "model.joblib")
    assert classify_performance(_simulate_player(0.25, 25), model) == "beginner"
    assert classify_performance(_simulate_player(0.95, 25), model) == "advanced"


def test_weak_areas_sorted_and_filtered():
    h = [{"area": "history", "correct": False, "time": 9, "difficulty": 1}] * 4 \
        + [{"area": "science", "correct": True, "time": 5, "difficulty": 1}] * 4
    assert get_weak_areas(h) == ["history"]


def test_adapt_returns_three_levels():
    levels = [o.level for o in adapt_difficulty("intermediate", [])]
    assert levels == ["beginner", "intermediate", "advanced"]
