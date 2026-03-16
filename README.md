🧠 Symptom Diagnosis AI
An AI-powered symptom analysis system that helps identify possible diseases based on user-reported symptoms.
The system uses weighted symptom scoring, threshold logic, and conversational AI to interact with users and estimate disease likelihood.

The goal of this project is to build a production-grade AI assistant that can:

Accept symptoms from a user

Calculate disease likelihood using a cost-weighted symptom model

Ask clarifying questions intelligently

Provide possible disease predictions with probability scores

Use a local LLM for natural conversation

⚠️ Disclaimer: This project is for educational and research purposes only and is not a medical diagnostic tool.

🚀 Project Goals
Build a symptom-based disease detection system

Implement weighted symptom scoring

Design smart question generation logic

Integrate local LLMs for conversational responses

Create a Streamlit-based interactive UI

Maintain a production-ready architecture

🏗️ System Architecture
User Input (Symptoms)
        │
        ▼
Symptom Parser
        │
        ▼
Disease Scoring Engine
(weighted symptom model)
        │
        ├── Disease probability calculation
        │
        └── Next best symptom question
        │
        ▼
LLM Response Generator
(Phi-2 / local LLM)
        │
        ▼
Streamlit UI
📂 Project Structure
symptom-diagnosis-ai/

app/
 ├── main.py              # Streamlit UI entry
 ├── llm_interface.py     # Local LLM interaction
 ├── config.py            # Configuration settings

logic/
 ├── disease_logic.py     # Core disease scoring engine
 ├── data_loader.py       # Load data from PostgreSQL
 ├── utils.py             # Helper functions

database/
 ├── init_db.sql          # Database schema
 ├── seed_data.sql        # Initial diseases & symptoms

models/
 └── phi2/                # Local LLM model

tests/
 ├── test_logic.py
 ├── test_integration.py

requirements.txt
README.md
🧩 Core AI Logic
The system uses a symptom weight model.

Example:

Disease	Symptom	Weight
Heart Attack	Chest Pain	50
Heart Attack	Shortness of Breath	30
Heart Attack	Nausea	20
Each disease has a threshold score.

Example:

Heart Attack threshold = 100
If a user reports:

Chest Pain (50)
Shortness of Breath (30)
Score:

80 / 100 = 80% probability
The system then asks high-impact symptoms to confirm the disease.

💻 Tech Stack
Layer	Technology
Language	Python
UI	Streamlit
Database	PostgreSQL
AI Logic	Custom weighted symptom model
LLM	Phi‑2 (local)
ML Tools	Scikit-learn (future expansion)
Data	Pandas
📚 Learning Requirements
Before building this project, it helps to understand the following technologies.

1️⃣ Python & Basic Data Handling
Topics to Learn
Python fundamentals

Functions and OOP

CLI usage

Data handling with Pandas

Recommended Videos
Python Full Course for Beginners

Pandas Tutorial for Beginners

Python + Pandas ML projects

2️⃣ Machine Learning Fundamentals
Topics
Classification

Feature engineering

Model evaluation

Weight-based decision systems

Videos
Scikit-learn Classifier Basics

Regression & Classification for Beginners

Machine Learning Full Course

3️⃣ PostgreSQL (Database Layer)
Topics
SQL basics

SELECT / INSERT / JOIN

PostgreSQL with Python

psycopg2 / SQLAlchemy

Videos
PostgreSQL Tutorial for Beginners

PostgreSQL with Python (psycopg2)

4️⃣ Building UI with Streamlit
Topics
Interactive forms

State management

Displaying ML predictions

Building AI apps

Videos
Streamlit for Machine Learning

Build Python Web Apps with Streamlit

5️⃣ LLM & Transformers
Topics
Transformer architecture

Prompt engineering

Local LLM inference

HuggingFace models

Videos
Intro to Large Language Models

HuggingFace Transformers Tutorial

LLM App Development with Streamlit

6️⃣ Integrating ML + UI + LLM
Topics
Calling ML logic from UI

Conversational responses

State handling in Streamlit

Smart question prompting

Videos
Building AI Apps with Streamlit

Streamlit + LLM integration tutorial

🧠 Future Improvements
Planned upgrades:

Fine‑tuning Phi‑2 for medical conversation

Dynamic symptom weighting using ML

Reinforcement learning for optimal questioning

Deployment with Docker + Cloud

Real‑time health dataset integration

⚡ Setup Instructions
Clone the repository:

git clone https://github.com/yourusername/symptom-diagnosis-ai
cd symptom-diagnosis-ai
Install dependencies:

pip install -r requirements.txt
Run the application:

streamlit run app/main.py
🤝 Contributing
Contributions are welcome!

You can help by:

Adding more diseases & symptoms

Improving AI scoring logic

Enhancing UI/UX

Optimizing LLM interaction

📜 License
MIT License
 