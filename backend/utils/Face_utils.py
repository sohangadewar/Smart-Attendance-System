import os
import cv2
import base64
import numpy as np
from io import BytesIO
from PIL import Image
from insightface.app import FaceAnalysis

# ==========================================================
# CONFIG
# ==========================================================

UPLOAD_FOLDER = "backend/uploads/faces"
EMBEDDING_FOLDER = "ai/embeddings"

os.makedirs(UPLOAD_FOLDER, exist_ok=True)
os.makedirs(EMBEDDING_FOLDER, exist_ok=True)

# ==========================================================
# LOAD INSIGHTFACE MODEL
# ==========================================================

face_app = FaceAnalysis(
    name="buffalo_s",
    providers=["CPUExecutionProvider"]
)

face_app.prepare(
    ctx_id=0,
    det_size=(320, 320)
)

# ==========================================================
# BASE64 IMAGE DECODER
# ==========================================================

def decode_base64_image(base64_string: str):

    if "," in base64_string:
        base64_string = base64_string.split(",")[1]

    image_bytes = base64.b64decode(base64_string)

    image = Image.open(BytesIO(image_bytes))

    return cv2.cvtColor(np.array(image), cv2.COLOR_RGB2BGR)


# ==========================================================
# SAVE IMAGE
# ==========================================================

def save_student_image(student_id: str, image):

    path = os.path.join(
        UPLOAD_FOLDER,
        f"{student_id}.jpg"
    )

    cv2.imwrite(path, image)

    return path


# ==========================================================
# GET FACE EMBEDDING
# ==========================================================

def get_face_embedding(image):

    faces = face_app.get(image)

    if len(faces) == 0:
        return None, "No face detected"

    if len(faces) > 1:
        return None, "Multiple faces detected"

    return faces[0].embedding.astype(np.float32), None


# ==========================================================
# SAVE EMBEDDING
# ==========================================================

def save_embedding(student_id, embedding):

    np.save(
        os.path.join(
            EMBEDDING_FOLDER,
            f"{student_id}.npy"
        ),
        embedding
    )


# ==========================================================
# LOAD EMBEDDING
# ==========================================================

def load_embedding(student_id):

    path = os.path.join(
        EMBEDDING_FOLDER,
        f"{student_id}.npy"
    )

    if not os.path.exists(path):
        return None

    return np.load(path)


# ==========================================================
# COSINE SIMILARITY
# ==========================================================

def cosine_similarity(a, b):

    a = np.asarray(a, dtype=np.float32)
    b = np.asarray(b, dtype=np.float32)

    return float(
        np.dot(a, b) /
        (
            np.linalg.norm(a) *
            np.linalg.norm(b)
        )
    )


# ==========================================================
# FIND BEST MATCH
# ==========================================================

def find_best_match(
    unknown_embedding,
    threshold=0.55
):

    best_student = None
    best_score = -1

    for file in os.listdir(EMBEDDING_FOLDER):

        if not file.endswith(".npy"):
            continue

        student_id = file.replace(".npy", "")

        known = np.load(
            os.path.join(
                EMBEDDING_FOLDER,
                file
            )
        )

        score = cosine_similarity(
            unknown_embedding,
            known
        )
        print("--------------------------------")
        print(f"{student_id} -> {score:.4f}")
        print("--------------------------------")

        if score > best_score:
            best_score = score
            best_student = student_id
  
    print("===================================")
    print("BEST STUDENT :", best_student)
    print("BEST SCORE   :", best_score)
    print("THRESHOLD    :", threshold)
    print("===================================")
    if best_score < threshold:
        return None

    return {
        "student_id": best_student,
        "score": round(float(best_score), 4)
    }


# ==========================================================
# REGISTER FACE
# ==========================================================

def register_face(student_id, base64_image):

    image = decode_base64_image(base64_image)

    embedding, error = get_face_embedding(image)

    if error:
        return {
            "success": False,
            "message": error
        }

    save_student_image(student_id, image)

    save_embedding(student_id, embedding)

    return {
        "success": True,
        "student_id": student_id,
        "message": "Face Registered Successfully"
    }


# ==========================================================
# RECOGNIZE FACE
# ==========================================================

def recognize_from_base64(
    base64_image,
    threshold=0.55
):

    image = decode_base64_image(base64_image)

    embedding, error = get_face_embedding(image)

    if error:
        return {
            "success": False,
            "message": error
        }

    result = find_best_match(
        embedding,
        threshold
    )

    if result is None:
        return {
            "success": False,
            "message": "Unknown Person"
        }

    return {
        "success": True,
        **result
    }