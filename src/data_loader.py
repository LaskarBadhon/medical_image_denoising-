
from pathlib import Path

from config import (
    PROCESSED_DIR,
    SUPPORTED_FORMATS
)


def load_image_paths(category):

    image_folder = PROCESSED_DIR / category

    if not image_folder.exists():
        raise FileNotFoundError(
            f"Image folder not found: {image_folder}"
        )

    image_paths = sorted([
        path
        for path in image_folder.iterdir()
        if path.is_file()
        and path.suffix.lower() in SUPPORTED_FORMATS
    ])

    print(
        f"{category} images found: {len(image_paths)}"
    )

    return image_paths


def load_dataset():

    normal_images = load_image_paths("Normal")
    stroke_images = load_image_paths("Stroke")

    return normal_images, stroke_images
