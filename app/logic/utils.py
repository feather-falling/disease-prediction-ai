def compute_probability(current_score, threshold):
    """
    Compute probability percentage.
    Formula:
        probability = (current_score / threshold) * 100
    """
    if threshold == 0:
        return 0

    probability = (current_score / threshold) * 100
    return min(round(probability, 2), 100)

def match_symptoms(user_input, known_symptoms):
    """
    Given a list or string of user symptoms, map them to known valid symptoms.
    Uses partial substring matching to allow user to type 'fever' and match 'fever or chills'.
    """
    matched = []
    
    if isinstance(user_input, str):
        # basic comma separation fallback
        user_symptoms = [s.strip().lower() for s in user_input.split(',')]
    else:
        user_symptoms = [s.strip().lower() for s in user_input]
        
    for user_symp in user_symptoms:
        for known in known_symptoms:
            # If what the user typed is a substring of the medically known symptom (e.g. "fever" in "fever or chills"), match.
            if user_symp in known or known in user_symp:
                matched.append(known)
            
    return list(set(matched))
