"""Modulo de perguntas e NLP (Eduarda Malungo): API publica."""
from questions.bank.load_questions import get_question
from questions.validation.validator import validate_answer
from questions.scoring.scoring import calculate_score

__all__ = ["get_question", "validate_answer", "calculate_score"]
