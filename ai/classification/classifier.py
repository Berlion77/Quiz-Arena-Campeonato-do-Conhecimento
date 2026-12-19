"""Classificacao do desempenho do jogador com Scikit-learn (Random Forest)."""
import random
from pathlib import Path

import joblib
import numpy as np
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import accuracy_score, classification_report, confusion_matrix
from sklearn.model_selection import train_test_split

MODEL_PATH = Path(__file__).resolve().parents[1] / "models" / "performance_model.joblib"
LABELS = ["beginner", "intermediate", "advanced"]
DEFAULT_LEVEL = "intermediate"   # usado quando ainda nao ha respostas suficientes
MIN_ANSWERS = 5
SKILL_LIMITS = (0.45, 0.72)      # fronteiras de habilidade entre os tres niveis (dados simulados)


def extract_features(history):
    """history = lista de {"area", "correct", "time", "difficulty"}.

    Features: acertos totais, tempo medio, acertos nas ultimas 5 respostas,
    acertos nas perguntas de dificuldade 3.
    """
    n = len(history)
    acc = sum(h["correct"] for h in history) / n
    avg_time = sum(h["time"] for h in history) / n
    recent = history[-5:]
    recent_acc = sum(h["correct"] for h in recent) / len(recent)
    hard = [h for h in history if h["difficulty"] == 3]
    hard_acc = sum(h["correct"] for h in hard) / len(hard) if hard else acc
    return [acc, avg_time, recent_acc, hard_acc]


def _simulate_player(skill, n=20, rng=random):
    """Simula um jogador com habilidade `skill` (0 a 1) a responder `n` perguntas."""
    hist = []
    for _ in range(n):
        d = rng.randint(1, 3)
        ok = rng.random() < max(0.02, min(0.98, skill - 0.08 * (d - 1)))
        hist.append({"area": "x", "correct": ok, "difficulty": d,
                     "time": rng.uniform(4, 12) if ok else rng.uniform(8, 20)})
    return hist


def make_training_data(n_players=600, seed=None):
    rng = random.Random(seed) if seed is not None else random
    X, y = [], []
    for _ in range(n_players):
        skill = rng.random()
        label = 0 if skill < SKILL_LIMITS[0] else (1 if skill < SKILL_LIMITS[1] else 2)
        X.append(extract_features(_simulate_player(skill, n=rng.randint(10, 30), rng=rng)))
        y.append(label)
    return np.array(X), np.array(y)


def train_and_save(path=MODEL_PATH, n_players=600, seed=None):
    """Treina o modelo com jogadores simulados e guarda-o em `path`."""
    X, y = make_training_data(n_players, seed)
    model = RandomForestClassifier(n_estimators=100, random_state=42).fit(X, y)
    Path(path).parent.mkdir(parents=True, exist_ok=True)
    joblib.dump(model, path)
    return model


def evaluate_model(n_players=1000, seed=42):
    """Treina com 80% dos dados e mede com os 20% restantes (para a apresentacao)."""
    X, y = make_training_data(n_players, seed)
    X_tr, X_te, y_tr, y_te = train_test_split(X, y, test_size=0.2, random_state=seed, stratify=y)
    model = RandomForestClassifier(n_estimators=100, random_state=42).fit(X_tr, y_tr)
    pred = model.predict(X_te)
    return {
        "accuracy": accuracy_score(y_te, pred),
        "within_one_level": float(np.mean(np.abs(pred - y_te) <= 1)),   # erros so para o nivel vizinho
        "confusion_matrix": confusion_matrix(y_te, pred).tolist(),
        "report": classification_report(y_te, pred, target_names=LABELS, zero_division=0),
    }


def load_model():
    """Carrega o modelo guardado; se nao existir, treina e guarda um novo."""
    return joblib.load(MODEL_PATH) if Path(MODEL_PATH).exists() else train_and_save()


def classify_performance(history, model=None):
    """Devolve "beginner", "intermediate" ou "advanced".

    Com menos de MIN_ANSWERS respostas nao ha dados suficientes e devolve DEFAULT_LEVEL.
    """
    if len(history) < MIN_ANSWERS:
        return DEFAULT_LEVEL
    model = model or load_model()
    return LABELS[int(model.predict([extract_features(history)])[0])]

