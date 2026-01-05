import json
import wave
import os
from vosk import Model, KaldiRecognizer

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

EN_MODEL_PATH = os.path.join(BASE_DIR, "models", "en")
HI_MODEL_PATH = os.path.join(BASE_DIR, "models", "hi")

EN_MODEL = Model(EN_MODEL_PATH)
HI_MODEL = Model(HI_MODEL_PATH)


def speech_to_text(audio_path: str, language: str) -> str:
    wf = wave.open(audio_path, "rb")

    model = HI_MODEL if language == "hi" else EN_MODEL
    rec = KaldiRecognizer(model, wf.getframerate())
    rec.SetWords(True)

    text = ""

    while True:
        data = wf.readframes(4000)
        if len(data) == 0:
            break
        if rec.AcceptWaveform(data):
            result = json.loads(rec.Result())
            text += result.get("text", "") + " "

    final_result = json.loads(rec.FinalResult())
    text += final_result.get("text", "")

    return text.strip()
