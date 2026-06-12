import sys
import cv2
import pickle
import face_recognition
import json
import os

image_path = sys.argv[1]
name = sys.argv[2]
class_name = sys.argv[3]

# =========================
# LOAD IMAGE
# =========================
image = cv2.imread(image_path)

if image is None:
    print(json.dumps({"status": "invalid_image"}))
    sys.exit()

rgb = cv2.cvtColor(image, cv2.COLOR_BGR2RGB)

encodings = face_recognition.face_encodings(rgb)

if len(encodings) == 0:
    print(json.dumps({"status": "no_face_detected"}))
    sys.exit()

# =========================
# LOAD DATABASE SAFELY
# =========================
try:
    with open("face_db.pkl", "rb") as f:
        data = pickle.load(f)
except:
    data = {}

if "encodings" not in data:
    data["encodings"] = []

if "names" not in data:
    data["names"] = []

if "classes" not in data:
    data["classes"] = []

# =========================
# SAVE STUDENT
# =========================
data["encodings"].append(encodings[0])
data["names"].append(name)
data["classes"].append(class_name)

with open("face_db.pkl", "wb") as f:
    pickle.dump(data, f)

print(json.dumps({
    "status": "success",
    "name": name,
    "class": class_name
}))