import sqlite3
import os
import csv
import sys

# Add app to path to import config
sys.path.append(os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "app"))
import config

def init_db():
    print(f"Initializing database at: {config.DATABASE_PATH}")
    
    # Ensure directory exists
    os.makedirs(os.path.dirname(config.DATABASE_PATH), exist_ok=True)
    
    conn = sqlite3.connect(config.DATABASE_PATH)
    cursor = conn.cursor()
    
    # Create Tables
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS diseases (
            disease_id INTEGER PRIMARY KEY AUTOINCREMENT,
            disease_name VARCHAR(100) NOT NULL,
            threshold_cost INTEGER NOT NULL
        )
    """)
    
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS symptoms (
            symptom_id INTEGER PRIMARY KEY AUTOINCREMENT,
            symptom_name VARCHAR(100) NOT NULL UNIQUE
        )
    """)
    
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS disease_symptom_weights (
            disease_id INTEGER,
            symptom_id INTEGER,
            weight INTEGER NOT NULL,
            FOREIGN KEY(disease_id) REFERENCES diseases(disease_id),
            FOREIGN KEY(symptom_id) REFERENCES symptoms(symptom_id),
            PRIMARY KEY(disease_id, symptom_id)
        )
    """)
    
    # Clear existing data for fresh init
    cursor.execute("DELETE FROM disease_symptom_weights")
    cursor.execute("DELETE FROM symptoms")
    cursor.execute("DELETE FROM diseases")
    
    # Seed Database with sample data
    sample_data_path = os.path.join(os.path.dirname(os.path.abspath(__file__)), "sample_data.csv")
    
    if os.path.exists(sample_data_path):
        print("Loading sample data...")
        with open(sample_data_path, 'r', encoding='utf-8') as f:
            reader = csv.DictReader(f)
            
            # Temporary dict to keep track of inserted IDs
            symptoms_map = {}
            diseases_map = {}
            
            for row in reader:
                d_name = row['Disease'].strip()
                s_name = row['Symptom'].strip().lower()
                weight = int(row['Weight'])
                threshold = int(row['Disease_Threshold'])
                
                # Insert disease if not exists
                if d_name not in diseases_map:
                    cursor.execute("INSERT INTO diseases (disease_name, threshold_cost) VALUES (?, ?)", (d_name, threshold))
                    diseases_map[d_name] = cursor.lastrowid
                d_id = diseases_map[d_name]
                
                # Insert symptom if not exists
                if s_name not in symptoms_map:
                    cursor.execute("INSERT OR IGNORE INTO symptoms (symptom_name) VALUES (?)", (s_name,))
                    # Fetch ID in case it was ignored
                    cursor.execute("SELECT symptom_id FROM symptoms WHERE symptom_name = ?", (s_name,))
                    symptoms_map[s_name] = cursor.fetchone()[0]
                s_id = symptoms_map[s_name]
                
                # Insert weight
                cursor.execute("""
                    INSERT OR REPLACE INTO disease_symptom_weights (disease_id, symptom_id, weight)
                    VALUES (?, ?, ?)
                """, (d_id, s_id, weight))
                
        print("Sample data loaded successfully.")
    else:
        print("No sample_data.csv found. Schema initialized with empty tables.")

    conn.commit()
    conn.close()

if __name__ == "__main__":
    init_db()
