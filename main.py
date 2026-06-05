from fastapi import FastAPI, UploadFile, File
import fitz  # PyMuPDF

app = FastAPI()

@app.get("/")
def home():
    return {"message": "PDF Quiz API running 🚀"}

@app.post("/upload")
async def upload_pdf(file: UploadFile = File(...)):
    content = await file.read()

    with open("temp.pdf", "wb") as f:
        f.write(content)

    doc = fitz.open("temp.pdf")
    text = ""

    for page in doc:
        text += page.get_text()

    # SIMPLE quiz generator (first version)
    sentences = text.split(".")
    quiz = []

    for s in sentences[:5]:
        if len(s.strip()) > 20:
            quiz.append({
                "question": f"What is this about: {s.strip()}?",
                "answer": "From the PDF text"
            })

    return {"quiz": quiz}
from fastapi.middleware.cors import CORSMiddleware

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)