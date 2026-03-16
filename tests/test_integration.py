import pytest
from app.logic.disease_logic import calculate_disease

def test_integration_disease_calculation():
    """
    Test the full flow against the local SQLite Database.
    Note: Assumes database has been initialized with sample data.
    """
    user_symptoms = ["fever", "cough", "fatigue"]
    scores, possible, missing = calculate_disease(user_symptoms)
    
    # We expect these symptoms to flag something like Flu or COVID-19
    assert isinstance(scores, dict)
    assert isinstance(possible, list)
    assert isinstance(missing, dict)
    
    # Verify the structure matches our expectations
    for p in possible:
        assert p in scores
        assert p in missing
        assert scores[p]["score"] > 0
