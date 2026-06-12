import os
import cv2
import pickle
import face_recognition

# Folder containing student images
DATASET_DIR = "csa"

# Output database
OUTPUT_FILE = "face_db.pkl"

known_encodings = []
known_names = []

# =========================
# IMAGE AUGMENTATION
# =========================

def augment_image(image):

    images = []

    # Original
    images.append(image)

    # Flip
    images.append(cv2.flip(image, 1))

    # Bright
    bright = cv2.convertScaleAbs(image, alpha=1.2, beta=30)
    images.append(bright)

    # Dark
    dark = cv2.convertScaleAbs(image, alpha=0.8, beta=-20)
    images.append(dark)

    return images

# =========================
# PROCESS IMAGES
# =========================

for image_name in os.listdir(DATASET_DIR):

    image_path = os.path.join(DATASET_DIR, image_name)

    # Load image
    image = cv2.imread(image_path)

    if image is None:
        continue

    rgb = cv2.cvtColor(image, cv2.COLOR_BGR2RGB)

    # Generate augmented images
    augmented_images = augment_image(rgb)

    # Student name from filename
    name = os.path.splitext(image_name)[0]

    count = 0

    # Encode each augmented image
    for aug_image in augmented_images:

        encodings = face_recognition.face_encodings(aug_image)

        if len(encodings) == 0:
            continue

        encoding = encodings[0]

        known_encodings.append(encoding)
        known_names.append(name)

        count += 1

    print(f"Encoded: {name} -> {count} encodings")

# =========================
# SAVE DATABASE
# =========================

data = {
    "encodings": known_encodings,
    "names": known_names
}

with open(OUTPUT_FILE, "wb") as f:
    pickle.dump(data, f)

print("\nDatabase saved as", OUTPUT_FILE)