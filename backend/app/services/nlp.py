from typing import List, Tuple


def translate_text(text: str, source_language: str, target_language: str) -> str:
    """
    Placeholder translation using simple dictionary and identity mapping.
    Later replace with Hugging Face Transformers (MarianMT/MBART) fine-tuned for Sindhi.
    """
    if source_language == target_language:
        return text

    # Minimal mock dictionary for demo
    small_dict = {
        ("en", "sd"): {"hello": "السلام عليڪم", "thanks": "مهرباني"},
        ("sd", "en"): {"السلام عليڪم": "hello", "مهرباني": "thanks"},
    }
    mapping = small_dict.get((source_language, target_language), {})
    tokens = text.split()
    translated = " ".join(mapping.get(t.lower(), t) for t in tokens)
    return translated


def text_to_sign_tokens(text: str, source_language: str) -> Tuple[List[str], List[str]]:
    """
    Naive text-to-sign tokenization: split words and map to animation IDs.
    In production, this should map to sign glosses and grammar adjustments.
    """
    tokens = text.strip().split()
    # Map tokens to animation IDs deterministically for now
    animation_ids = [f"sign_{i%20:02d}" for i, _ in enumerate(tokens)]
    return tokens, animation_ids

