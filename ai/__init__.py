"""Modulo de IA (Bernardo Leao): API publica usada pelos outros modulos."""
from ai.agents.virtual_agent import create_opponent, opponent_answer
from ai.classification.classifier import classify_performance
from ai.adaptation.adaptation import get_weak_areas, adapt_difficulty

__all__ = ["create_opponent", "opponent_answer", "classify_performance",
           "get_weak_areas", "adapt_difficulty"]
