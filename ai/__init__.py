"""Modulo de IA (Bernardo Leao): API publica usada pelos outros modulos."""
from ai.adaptation.adaptation import adapt_difficulty, adapt_during_match, area_stats, get_weak_areas
from ai.agents.virtual_agent import create_opponent, opponent_answer
from ai.classification.classifier import classify_performance

__all__ = ["create_opponent", "opponent_answer", "classify_performance",
           "get_weak_areas", "area_stats", "adapt_difficulty", "adapt_during_match"]
