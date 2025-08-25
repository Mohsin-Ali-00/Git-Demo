from typing import Tuple
from gtts import gTTS
import io


def text_to_speech(text: str, language: str = "en") -> Tuple[bytes, str]:
    """
    Simple TTS via gTTS as a fallback. For production, consider Coqui TTS or Azure.
    Returns (audio_bytes, mime_type).
    """
    # gTTS supports 'en'; Sindhi can be approximated via 'ur' or 'ar' voices if needed.
    lang = language
    if language == "sd":
        # Approximate with Urdu if Sindhi is not directly available
        lang = "ur"

    tts = gTTS(text=text, lang=lang)
    buff = io.BytesIO()
    tts.write_to_fp(buff)
    audio_bytes = buff.getvalue()
    return audio_bytes, "audio/mpeg"

