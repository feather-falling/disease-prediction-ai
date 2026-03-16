import os

# Base directory
BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

# Database Config
DATABASE_PATH = os.path.join(BASE_DIR, "database", "disease_ai.db")

# Logic Default Values
DEFAULT_THRESHOLD = 50
