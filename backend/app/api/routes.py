from fastapi import APIRouter, UploadFile, File, Form
from fastapi.responses import JSONResponse, StreamingResponse
from typing import Optional

from ..models.schemas import (
    TextToSignRequest,
    TextToSpeechRequest,
    STTResponse,
    TextResponse,
    TextToSignResponse,
)
from ..services import cv, nlp, stt, tts


router = APIRouter()


@router.post("/sign-to-text", response_model=TextResponse)
async def sign_to_text(file: UploadFile = File(...), language: Optional[str] = Form(default="en")):
    data = await file.read()
    text = cv.sign_to_text(data=data, language=language)
    return TextResponse(text=text, language=language)


@router.post("/text-to-sign", response_model=TextToSignResponse)
async def text_to_sign(payload: TextToSignRequest):
    tokens, animation_ids = nlp.text_to_sign_tokens(
        text=payload.text,
        source_language=payload.language,
    )
    return TextToSignResponse(tokens=tokens, animation_ids=animation_ids, language=payload.language)


@router.post("/speech-to-text", response_model=STTResponse)
async def speech_to_text(file: UploadFile = File(...), language: Optional[str] = Form(default="en")):
    data = await file.read()
    text = stt.speech_to_text(audio_bytes=data, language=language)
    return STTResponse(text=text, language=language)


@router.post("/text-to-speech")
async def text_to_speech(payload: TextToSpeechRequest):
    audio_bytes, mime_type = tts.text_to_speech(text=payload.text, language=payload.language)
    return StreamingResponse(iter([audio_bytes]), media_type=mime_type)


@router.get("/health")
async def health():
    return JSONResponse({"status": "ok"})

