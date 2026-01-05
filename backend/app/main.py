from fastapi import FastAPI, UploadFile, File, Form
import shutil
import uuid

from app.speech.stt import speech_to_text

app = FastAPI(
    title="MediVoice API",
    version="1.0.0"
)

@app.get("/")
def root():
    return {"message": "MediVoice backend is running"}
  
@app.post("/speech-to-text")
async def speech_api(
    audio: UploadFile = File(...),
    language: str = Form("en")
):
    file_id = f"temp_{uuid.uuid4()}.wav"
    file_path = f"/tmp/{file_id}"

    with open(file_path, "wb") as buffer:
        shutil.copyfileobj(audio.file, buffer)

    text = speech_to_text(file_path, language)

    return {
        "language": language,
        "transcribed_text": text
    }
