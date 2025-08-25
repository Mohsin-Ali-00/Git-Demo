from dataclasses import dataclass
from typing import Iterator, List, Tuple
import numpy as np


@dataclass
class SyntheticSample:
    video: np.ndarray  # (T, H, W, C)
    label: str


def generate_synthetic_video(num_frames: int = 16, height: int = 112, width: int = 112) -> np.ndarray:
    rng = np.random.default_rng(42)
    video = rng.integers(0, 255, size=(num_frames, height, width, 3), dtype=np.uint8)
    return video


def synthetic_dataset(size: int = 50) -> List[SyntheticSample]:
    labels = ["hello", "thanks", "yes", "no", "help"]
    dataset: List[SyntheticSample] = []
    for i in range(size):
        video = generate_synthetic_video()
        label = labels[i % len(labels)]
        dataset.append(SyntheticSample(video=video, label=label))
    return dataset


def synthetic_loader(batch_size: int = 4, size: int = 32) -> Iterator[Tuple[np.ndarray, List[str]]]:
    dataset = synthetic_dataset(size)
    for i in range(0, len(dataset), batch_size):
        batch = dataset[i : i + batch_size]
        videos = np.stack([s.video for s in batch], axis=0)
        labels = [s.label for s in batch]
        yield videos, labels

