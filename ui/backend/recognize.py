import sys
import json
import cv2
import pickle
import face_recognition
import numpy as np

image_path = sys.argv[1]

with open("face_db.pkl", "rb") as f:
    data = pickle.load(f)

known_encodings = data["encodings"]
known_names = data["names"]
known_classes = data.get("classes", [])

image = cv2.imread(image_path)

if image is None:
    print(json.dumps({"name": "No Image", "class": ""}))
    sys.exit()

rgb = cv2.cvtColor(image, cv2.COLOR_BGR2RGB)

faces = face_recognition.face_locations(rgb)
encodings = face_recognition.face_encodings(rgb, faces)

name = "Unknown"
class_name = "CSA"

for enc in encodings:

    matches = face_recognition.compare_faces(known_encodings, enc, tolerance=0.45)
    distances = face_recognition.face_distance(known_encodings, enc)

    if len(distances) > 0:
        best = np.argmin(distances)

        if matches[best]:
            name = known_names[best]
            if len(known_classes) > best:
                class_name = known_classes[best]

print(json.dumps({
    "name": name,
    "class": class_name
}))