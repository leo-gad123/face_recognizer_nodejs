import pickle

with open("face_db.pkl", "rb") as f:
    data = pickle.load(f)

print("Students:", len(data.get("students", [])))
print(data)