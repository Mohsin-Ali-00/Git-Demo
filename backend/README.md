# Backend (FastAPI)

## Endpoints
- POST `/api/sign-to-text` (multipart: file=video, language=en|sd)
- POST `/api/text-to-sign` (json: {text, language})
- POST `/api/speech-to-text` (multipart: file=audio, language=en|sd)
- POST `/api/text-to-speech` (json: {text, language}) -> audio/mpeg
- GET `/api/health`

## Quickstart
```
python -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
bash uvicorn_app.sh
```

Open docs: http://localhost:8000/docs

Note: CV/STT/NLP are stubbed for now; replace with real models.