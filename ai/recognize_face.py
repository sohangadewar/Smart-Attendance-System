import os
import cv2
import numpy as np
from insightface.app import FaceAnalysis

# ============================================================
# InsightFace Model Initialization
# ============================================================

app = FaceAnalysis(
    name="buffalo_s",
    providers=[
        "CPUExecutionProvider"
    ],  # Change to CUDAExecutionProvider if GPU available
)

app.prepare(ctx_id=0, det_size=(320, 320))

# ============================================================
# Configuration
# ============================================================

EMBEDDINGS_FOLDER = "ai/embeddings"
os.makedirs(EMBEDDINGS_FOLDER, exist_ok=True)

# Recommended threshold for Buffalo_S
MATCH_THRESHOLD = 0.55


# ============================================================
# Cosine Similarity
# ============================================================


def cosine_similarity(a, b):
    """
    Calculates cosine similarity between two embeddings.
    """

    a = np.asarray(a, dtype=np.float32)
    b = np.asarray(b, dtype=np.float32)

    similarity = np.dot(a, b) / (np.linalg.norm(a) * np.linalg.norm(b))

    return float(similarity)


# ============================================================
# Recognize Face
# ============================================================


def recognize_face(image_path, threshold=MATCH_THRESHOLD):
    """
    Recognizes a student from a captured image.

    Returns:

    {
        "student_id": "...",
        "score": 0.93
    }

    or None if no match.
    """

    # --------------------------------------------------------
    # Image Exists?
    # --------------------------------------------------------

    if not os.path.exists(image_path):
        print("Image not found:", image_path)
        return None

    image = cv2.imread(image_path)

    if image is None:
        print("Unable to load image.")
        return None

    # --------------------------------------------------------
    # Detect Faces
    # --------------------------------------------------------

    faces = app.get(image)

    print("Faces Detected :", len(faces))

    # No face

    if len(faces) == 0:
        print("No face detected.")
        return None

    # Multiple faces

    if len(faces) > 1:
        print("Multiple faces detected.")
        return None

    # --------------------------------------------------------
    # Unknown Embedding
    # --------------------------------------------------------

    unknown_embedding = faces[0].embedding

    best_student = None
    best_score = -1

    # --------------------------------------------------------
    # Embeddings Folder Exists?
    # --------------------------------------------------------

    if not os.path.exists(EMBEDDINGS_FOLDER):
        print("Embeddings folder not found.")
        return None

    embedding_files = [f for f in os.listdir(EMBEDDINGS_FOLDER) if f.endswith(".npy")]

    if len(embedding_files) == 0:
        print("No registered students.")
        return None

    # --------------------------------------------------------
    # Compare With Every Student
    # --------------------------------------------------------

    for file in embedding_files:

        student_id = file.replace(".npy", "")

        path = os.path.join(EMBEDDINGS_FOLDER, file)

        try:
            known_embedding = np.load(path)

        except Exception as e:
            print("Failed to load:", file)
            print(e)
            continue

        score = cosine_similarity(unknown_embedding, known_embedding)

        print(f"{student_id} -> {score:.4f}")

        if score > best_score:
            best_score = score
            best_student = student_id

    # --------------------------------------------------------
    # Final Decision
    # --------------------------------------------------------

    print("------------------------------------")
    print("Best Match :", best_student)
    print("Confidence :", round(best_score, 4))
    print("------------------------------------")

    if best_score >= threshold:

        return {"student_id": best_student, "score": round(float(best_score), 4)}

    print("Unknown Person")

    return None