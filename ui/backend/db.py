import pickle
import os

DB_FILE = "face_db.pkl"

def load_db():
    if os.path.exists(DB_FILE):
        with open(DB_FILE, "rb") as f:
            return pickle.load(f)
    return {"students": []}

def save_db(data):
    with open(DB_FILE, "wb") as f:
        pickle.dump(data, f)