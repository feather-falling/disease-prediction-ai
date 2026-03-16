from app.logic.data_loader import load_disease_database
from app.logic.utils import compute_probability

def calculate_disease(user_symptoms):
    """
    Calculate disease scores based on user symptoms against the DB.

    Returns:
        disease_scores: dict
        possible_diseases: list
        missing_symptoms: dict
    """
    # Dynamic load from SQLite
    db = load_disease_database()

    disease_scores = {}
    possible_diseases = []
    missing_symptoms = {}

    for disease, data in db.items():
        symptom_weights = data["symptoms"]
        threshold = data["threshold"]

        current_score = 0
        missing = []

        for symptom, weight in symptom_weights.items():
            if symptom in user_symptoms:
                current_score += weight
            else:
                missing.append((symptom, weight))

        disease_scores[disease] = {
            "score": current_score,
            "threshold": threshold
        }

        # Check if above 50% threshold (preliminary match)
        if current_score >= threshold * 0.5:
            possible_diseases.append(disease)
            # Store missing symptoms for next question calculation
            missing_symptoms[disease] = missing

    return disease_scores, possible_diseases, missing_symptoms

def select_next_question(disease_scores, missing_symptoms):
    """
    Select the highest weight missing symptom across all probable diseases.
    """
    # Find most probable disease
    highest_prob = 0
    target_disease = None

    for disease, values in disease_scores.items():
        prob = compute_probability(values["score"], values["threshold"])
        if prob > highest_prob:
            highest_prob = prob
            target_disease = disease

    if not target_disease or not missing_symptoms:
        return None

    if target_disease not in missing_symptoms:
        return None

    missing = missing_symptoms[target_disease]

    if not missing:
        return None

    # Select symptom with highest weight
    next_symptom = max(missing, key=lambda x: x[1])[0]

    return next_symptom