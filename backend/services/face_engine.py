from insightface.app import FaceAnalysis
import insightface
import cv2
import numpy as np

app = FaceAnalysis(name="buffalo_s", providers=["CPUExecutionProvider"])
app.prepare(ctx_id=0, det_size=(224, 224))


def get_face_embedding(image_path):
    image = cv2.imread(image_path)

    if image is None:
        return None

    faces = app.get(image)

    print("Faces detected:", len(faces))

    if len(faces) != 1:
        return None

    print("Embedding length:", len(faces[0].embedding))

    return faces[0].embedding.astype(np.float32)
