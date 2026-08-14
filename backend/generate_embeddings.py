import os
import cv2
import numpy as np
from insightface.app import FaceAnalysis

app = FaceAnalysis(
    name="buffalo_s",
    providers=["CPUExecutionProvider"]
)

app.prepare(ctx_id=0, det_size=(320, 320))

IMAGE_FOLDER = "backend/uploads/faces"
EMBEDDING_FOLDER = "ai/embeddings"

os.makedirs(EMBEDDING_FOLDER, exist_ok=True)

count = 0

for file in os.listdir(IMAGE_FOLDER):

    if not file.endswith(".jpg"):
        continue

    path = os.path.join(IMAGE_FOLDER, file)

    image = cv2.imread(path)

    faces = app.get(image)

    if len(faces) != 1:
        print(f"Skipped {file}")
        continue

    embedding = faces[0].embedding

    student_id = file.replace(".jpg", "")

    np.save(
        os.path.join(EMBEDDING_FOLDER, f"{student_id}.npy"),
        embedding
    )

    print(f"Generated embedding for {student_id}")

    count += 1

print(f"\nDone! Generated {count} embeddings.")