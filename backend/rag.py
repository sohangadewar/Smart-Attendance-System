from fastapi import FastAPI

app = FastAPI()

knowledge = {
    "attendance":
        "Attendance is marked using QR code and Face Recognition.",

    "face recognition":
        "InsightFace is used for face recognition.",

    "qr":
        "QR codes are valid only for the current attendance session.",

    "jarvis":
        "Jarvis controls attendance using voice commands."
}


def ask(question: str) -> str:
    question = question.lower()
    for key in knowledge:
        if key in question:
            return knowledge[key]
    return "I don't know."


@app.post("/jarvis")
def jarvis(query: str):
    return {
        "response": ask(query)
    }