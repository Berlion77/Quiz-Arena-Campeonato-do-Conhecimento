import random
from pathlib import Path

import joblib
import numpy as np
from sklearn.ensemble import RandomForestClassifier

MODEL_PATH = Path(__file__).resolve().parents[1] / "models" / "performance_model.joblib"
LABELS = ["beginner", "intermediate", "advanced"]


def extract_features(history):
    """history = lista de {"area", "correct", "time", "difficulty"}"""
    n = len(history)
    acc = sum(h["correct"] for h in history) / n
    avg_time = sum(h["time"] for h in history) / n
    recent = history[-5:]
    recent_acc = sum(h["correct"] for h in recent) / len(recent)
    hard = [h for h in history if h["difficulty"] == 3]
    hard_acc = sum(h["correct"] for h in hard) / len(hard) if hard else acc
    return [acc, avg_time, recent_acc, hard_acc]


def _simulate_player(skill, n=20):
    hist = []
    for _ in range(n):
        d = random.randint(1, 3)
        ok = random.random() < max(0.02, min(0.98, skill - 0.08 * (d - 1)))
        hist.append({"area": "x", "correct": ok, "difficulty": d,
                     "time": random.uniform(4, 12) if ok else random.uniform(8, 20)})
    return hist


def make_training_data(n_players=600):
    X, y = [], []
    for _ in range(n_players):
        skill = random.random()
        label = 0 if skill < 0.45 else (1 if skill < 0.72 else 2)
        X.append(extract_features(_simulate_player(skill)))
        y.append(label)
    return np.array(X), np.array(y)


def train_and_save(path=MODEL_PATH):
    X, y = make_training_data()
    model = RandomForestClassifier(n_estimators=100, random_state=42).fit(X, y)
    Path(path).parent.mkdir(parents=True, exist_ok=True)
    joblib.dump(model, path)
    return model


def classify_performance(history, model=None):
    """Devolve "beginner", "intermediate" ou "advanced". Treina o modelo se ainda nao existir."""
    if model is None:
        model = joblib.load(MODEL_PATH) if Path(MODEL_PATH).exists() else train_and_save()
    return LABELS[int(model.predict([extract_features(history)])[0])]
