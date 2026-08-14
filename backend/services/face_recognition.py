import os
import cv2
import numpy as np
from insightface.app import FaceAnalysis

app = FaceAnalysis(name="buffalo_s", providers=["CPUExecutionProvider"])

app.prepare(ctx_id=0, det_size=(320, 320))

EMBEDDINGS_FOLDER = "ai/embeddings"
EMBEDDINGS = {}

if os.path.exists(EMBEDDINGS_FOLDER):

    for file in os.listdir(EMBEDDINGS_FOLDER):

        if file.endswith(".npy"):

            student_id = file.replace(".npy", "")

            EMBEDDINGS[student_id] = np.load(
                os.path.join(EMBEDDINGS_FOLDER, file)
            )

print("Loaded", len(EMBEDDINGS), "embeddings")


def cosine_similarity(a, b):

    a = np.asarray(a, dtype=np.float32)
    b = np.asarray(b, dtype=np.float32)

    a = a / np.linalg.norm(a)
    b = b / np.linalg.norm(b)

    return float(np.dot(a, b))


def recognize_face(image_path, threshold=0.70):

    image = cv2.imread(image_path)

    if image is None:
        return None

    faces = app.get(image)

    if len(faces) != 1:
        return None

    unknown_embedding = faces[0].embedding

    best_student = None
    best_score = -1

    for student_id, known_embedding in EMBEDDINGS.items():

        score = cosine_similarity(unknown_embedding, known_embedding)

        print(student_id, score)

        if score > best_score:
            best_score = score
            best_student = student_id

    print("Best Match:", best_student)
    print("Score:", best_score)

    if best_score >= threshold:

        return {"student_id": best_student, "score": float(best_score)}

    return None