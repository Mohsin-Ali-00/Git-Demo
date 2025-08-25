from typing import Optional


def speech_to_text(audio_bytes: bytes, language: Optional[str] = "en") -> str:
    """
    Placeholder speech-to-text implementation.
    Replace with Whisper/Vosk integration. For now returns stub text.
    """
    if language == "sd":
        return "هي هڪ ڊيمو ٽرانسكرپشن آهي"
    return "This is a demo transcription"

