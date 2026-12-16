import os
import secrets
import tempfile

from fastapi import FastAPI, UploadFile, File, Header, HTTPException, Depends
from fastapi.responses import FileResponse, Response
from starlette.background import BackgroundTask

from input.voice import Voice, MSG_NON_CAPITO
from robot import brain

from dotenv import load_dotenv
load_dotenv()

API_KEY = os.environ.get("BMO_API_KEY")
if not API_KEY:
    raise RuntimeError("Imposta la variabile d'ambiente BMO_API_KEY")

app = FastAPI()
voice = Voice()


def check_key(x_api_key: str = Header(default="")):
    if not secrets.compare_digest(x_api_key.encode(), API_KEY.encode()):
        raise HTTPException(status_code=401, detail="API key non valida")


def risposta_audio(testo: str, stato: str, intensita: str) -> FileResponse:
    """TTS e invio del wav (poi viene cancellato).
    Stato e intensità viaggiano negli header, il client cambia il volto."""
    out_path = voice.synthesize(testo)
    return FileResponse(
        out_path,
        media_type="audio/wav",
        headers={"X-AI-State": stato, "X-AI-Intensity": intensita},
        background=BackgroundTask(os.remove, out_path),
    )


@app.post("/talk", dependencies=[Depends(check_key)])
def talk(file: UploadFile = File(...)):
    # 1. salva il wav ricevuto
    fd, in_path = tempfile.mkstemp(suffix=".wav")
    with os.fdopen(fd, "wb") as f:
        f.write(file.file.read())

    # 2. STT
    try:
        domanda = voice.voiceRec(in_path)
    finally:
        os.remove(in_path)

    # lingua non ammessa: risposta immediata, senza LLM
    if domanda is None:
        return risposta_audio(MSG_NON_CAPITO, "curious", "lieve")

    print("Tu:", domanda)
    if not domanda:
        return Response(status_code=204)  # nessun parlato rilevato

    # 3. LLM: testo + stato emotivo + intensità
    risultato = brain.rispondi_completo(domanda)
    risposta = risultato["content"]
    stato = risultato["state"]            # idle, happy, curious, sad, ...
    intensita = risultato["intensity"]    # lieve, media, forte
    print(f"BMO: {risposta} | stato: {stato} ({intensita})")

    # 4. risposta vocale
    return risposta_audio(risposta, stato, intensita)