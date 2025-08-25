# Two-Way Sign Language ↔ English & Sindhi Communication System

This project enables real-time communication between signers and non-signers.

## Monorepo Layout
- `backend/`: FastAPI server exposing AI services
- `frontend/`: React + Three.js UI (to be added)

## Quickstart

### Backend
```
cd backend
python -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
bash uvicorn_app.sh
```
Open docs at: http://localhost:8000/docs

### Endpoints
- POST `/api/sign-to-text`
- POST `/api/text-to-sign`
- POST `/api/speech-to-text`
- POST `/api/text-to-speech`
- GET `/api/health`

Notes:
- Current CV/STT/NLP are stub implementations for rapid prototyping.
- Replace with MediaPipe/YOLO+LSTM, Whisper, and MarianMT/MBART for production.
