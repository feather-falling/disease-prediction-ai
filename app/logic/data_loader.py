import sqlite3
import pandas as pd
from app.config import DATABASE_PATH

def get_db_connection():
    """Returns a connection to the SQLite database."""
    conn = sqlite3.connect(DATABASE_PATH)
    conn.row_factory = sqlite3.Row  # Allow dict-like access
    return conn

def load_disease_database():
    """
    Loads disease, symptoms, and weights from SQLite.
    Returns:
        A dictionary mapping disease names to their thresholds and symptom weights.
        Format matching the old static database:
        {
            "Disease Name": {
                "threshold": X,
                "symptoms": { "symptom1": weight1, "symptom2": weight2 }
            }
        }
    """
    conn = get_db_connection()
    
    query = """
        SELECT d.disease_name, d.threshold_cost, s.symptom_name, w.weight
        FROM diseases d
        JOIN disease_symptom_weights w ON d.disease_id = w.disease_id
        JOIN symptoms s ON w.symptom_id = s.symptom_id
    """
    
    df = pd.read_sql_query(query, conn)
    conn.close()
    
    disease_db = {}
    
    for _, row in df.iterrows():
        d_name = row['disease_name']
        threshold = row['threshold_cost']
        s_name = row['symptom_name']
        weight = row['weight']
        
        if d_name not in disease_db:
            disease_db[d_name] = {
                "threshold": threshold,
                "symptoms": {}
            }
            
        disease_db[d_name]["symptoms"][s_name] = weight
        
    return disease_db

def load_all_symptoms():
    """Returns a flat list of all recognized symptoms down-cased."""
    conn = get_db_connection()
    query = "SELECT symptom_name FROM symptoms"
    df = pd.read_sql_query(query, conn)
    conn.close()
    return df['symptom_name'].str.lower().tolist()
