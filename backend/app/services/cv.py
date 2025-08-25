from typing import Optional


def sign_to_text(data: bytes, language: Optional[str] = "en") -> str:
    """
    Placeholder sign-language recognition pipeline.
    Accepts raw video bytes (e.g., mp4/webm) and returns dummy text.

    Later, integrate MediaPipe/YOLO for keypoint detection and
    LSTM/Transformer for sequence classification.
    """
    # TODO: Implement real CV pipeline. For now, return a deterministic stub.
    if language == "sd":
        return "هي رڳو نمونو متن آهي"  # "This is only sample text" in Sindhi
    return "This is a sample recognized sentence"

