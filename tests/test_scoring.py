"""Tests du scoring déterministe (sans appel LLM)."""
from src.scoring.compute import compute_rule_based_rating


def test_empty_match():
    r = compute_rule_based_rating({"goals": [], "cards": [], "key_moments": [], "final_score": {"home": 0, "away": 0}})
    assert 0 <= r["rating"] <= 10


def test_high_scoring_tight_match():
    analysis = {
        "goals": [
            {"minute": 10, "team": "home"},
            {"minute": 25, "team": "away"},
            {"minute": 60, "team": "home"},
            {"minute": 89, "team": "away"},
        ],
        "cards": [{"minute": 70, "type": "red"}],
        "key_moments": [{"minute": 45, "description": "arrêt décisif"}],
        "final_score": {"home": 2, "away": 2},
    }
    r = compute_rule_based_rating(analysis)
    assert r["rating"] >= 6.0
    assert r["breakdown"]["goals"] == 4
    assert r["breakdown"]["red_cards"] == 1
