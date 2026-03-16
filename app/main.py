import streamlit as st
import os
import sys

# Ensure app package is importable
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from app.logic.disease_logic import calculate_disease, select_next_question
from app.logic.utils import match_symptoms, compute_probability
from app.logic.data_loader import load_all_symptoms
from app.logic.disease_info import DISEASE_INFO

#-----------------------------
# Page configuration
#-----------------------------

def run_ui():
    st.set_page_config(
        page_title="Symptom-Based Disease AI",
        page_icon="🏥",
        layout="centered"
    )

    if "confirmed_symptoms" not in st.session_state:
        st.session_state.confirmed_symptoms = []
    
    if "rejected_symptoms" not in st.session_state:
        st.session_state.rejected_symptoms = []

    #-----------------------------
    # App Title
    #-----------------------------

    st.title("🏥 Symptom-Based Disease AI")
    st.markdown("### Enter your symptoms to get a possible disease prediction.")

    #-----------------------------
    # User input
    #-----------------------------
    user_input = st.text_input("Enter symptoms (e.g., fever, cough, body ache):")

    col1, col2 = st.columns([1, 4])
    with col1:
        if st.button("Analyze Symptoms"):
            if user_input.strip() != "":
                known_symptoms = load_all_symptoms()
                matched_symptoms = match_symptoms(user_input, known_symptoms)
                
                if matched_symptoms:
                    for s in matched_symptoms:
                        if s not in st.session_state.confirmed_symptoms:
                            st.session_state.confirmed_symptoms.append(s)
                else:
                    st.warning("We couldn't recognize those symptoms. Please try standard medical terms.")
            else:
                st.warning("Please enter at least one symptom.")
                
    with col2:
        if st.button("Clear History"):
            st.session_state.confirmed_symptoms = []
            st.session_state.rejected_symptoms = []
            st.rerun()

    if st.session_state.confirmed_symptoms:
        st.write(f"**Recognized Symptoms:** {', '.join(st.session_state.confirmed_symptoms)}")

        # Execute Core Logic
        disease_scores, possible_diseases, missing_symptoms = calculate_disease(st.session_state.confirmed_symptoms)

        st.markdown("---")
        if possible_diseases:
            st.success("### Prediction Results")
            
            fully_confirmed_disease = None

            # Display all probable diseases
            for d in possible_diseases:
                score = disease_scores[d]['score']
                threshold = disease_scores[d]['threshold']
                prob = compute_probability(score, threshold)
                st.write(f"**{d}**: {prob}% match (Score: {score}/{threshold})")
                
                if prob == 100.0:
                    fully_confirmed_disease = d
            
            if fully_confirmed_disease and fully_confirmed_disease in DISEASE_INFO:
                st.markdown("---")
                st.error(f"## 🚨 CONFIRMED MATCH: {fully_confirmed_disease} 🚨")
                info = DISEASE_INFO[fully_confirmed_disease]
                st.write(info["urgency"])
                st.write(f"**Description:** {info['description']}")
                st.write(f"**Recommended Action:** {info['action']}")
                st.write(f"**Learn More:** {info['documents']}")
            else:
                # Determine intelligent follow-up
                filtered_missing = {}
                for d, m_list in missing_symptoms.items():
                    filtered_missing[d] = [m for m in m_list if m[0] not in st.session_state.rejected_symptoms]
                    
                next_q = select_next_question(disease_scores, filtered_missing)
                
                if next_q:
                    st.info(f"**Follow-up Question:** Do you also have **{next_q}**?")
                    
                    col_y, col_n, _ = st.columns([1, 1, 4])
                    with col_y:
                        if st.button("Yes", key=f"yes_{next_q}"):
                            st.session_state.confirmed_symptoms.append(next_q)
                            st.rerun()
                    with col_n:
                        if st.button("No", key=f"no_{next_q}"):
                            st.session_state.rejected_symptoms.append(next_q)
                            st.rerun()
                else:
                    st.info("No further high-impact symptoms specifically needed to ask.")
        else:
            st.warning("Your symptoms do not strongly match diseases in our current database.")
        
        st.markdown("---")
        st.caption("*This is a symptom-based prediction.*")

if __name__ == "__main__":
    run_ui()