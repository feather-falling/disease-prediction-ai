import pytest
from app.logic.utils import compute_probability, match_symptoms
from app.logic.disease_logic import select_next_question

def test_compute_probability():
    assert compute_probability(5, 10) == 50.0
    assert compute_probability(10, 10) == 100.0
    assert compute_probability(5, 0) == 0

def test_match_symptoms():
    known = ["fever", "cough", "headache"]
    
    # Test string input
    assert set(match_symptoms("Fever, Cough, Random", known)) == {"fever", "cough"}
    
    # Test list input
    assert set(match_symptoms(["FEVER", "cough"], known)) == {"fever", "cough"}

def test_select_next_question():
    scores = {
        "Flu": {"score": 5, "threshold": 10},
        "Cold": {"score": 2, "threshold": 10}
    }
    missing = {
        "Flu": [("fatigue", 3), ("headache", 1)],
        "Cold": [("runny nose", 2)]
    }
    
    # Flu has higher probability (50% vs 20%), fatigue has highest weight (3)
    assert select_next_question(scores, missing) == "fatigue"
    
def test_select_next_question_no_missing():
    scores = {
        "Flu": {"score": 10, "threshold": 10}
    }
    missing = {
        "Flu": []
    }
    assert select_next_question(scores, missing) is None
