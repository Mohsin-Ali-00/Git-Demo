from pydantic import BaseModel, Field
from typing import List


class TextResponse(BaseModel):
    text: str
    language: str = Field(description="BCP-47 language code, e.g., 'en' or 'sd'")


class TextToSignRequest(BaseModel):
    text: str
    language: str = Field(default="en", description="Input text language code")


class TextToSignResponse(BaseModel):
    tokens: List[str]
    animation_ids: List[str]
    language: str


class STTResponse(BaseModel):
    text: str
    language: str


class TextToSpeechRequest(BaseModel):
    text: str
    language: str = Field(default="en")

