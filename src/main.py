
import random

from config import (
    PATCHES_DIR,
    SAMPLES_PER_CLASS,
    RANDOM_SEED
)

from data_loader import load_dataset
from patching import create_patches


def main():

    # Step 1: Load dataset
    normal_images, stroke_images = load_dataset()

    # Check sufficient images
    if (
        len(normal_images) < SAMPLES_PER_CLASS
        or len(stroke_images) < SAMPLES_PER_CLASS
    ):
        raise ValueError(
            "Not enough images for random selection."
        )

    # Step 2: Random selection
    rng = random.Random(RANDOM_SEED)

    selected_normal = rng.sample(
        normal_images,
        SAMPLES_PER_CLASS
    )

    selected_stroke = rng.sample(
        stroke_images,
        SAMPLES_PER_CLASS
    )

    print("\nSelected images:")
    print("Normal:", len(selected_normal))
    print("Stroke:", len(selected_stroke))

    # Step 3: Generate Normal patches
    print("\nProcessing Normal images...")

    normal_result = create_patches(
        selected_normal,
        PATCHES_DIR / "Normal"
    )

    # Step 4: Generate Stroke patches
    print("\nProcessing Stroke images...")

    stroke_result = create_patches(
        selected_stroke,
        PATCHES_DIR / "Stroke"
    )

    # Step 5: Final report
    print("\n========== FINAL REPORT ==========")

    print("Normal patches:", normal_result[1])
    print("Stroke patches:", stroke_result[1])

    print(
        "Total patches:",
        normal_result[1] + stroke_result[1]
    )


if __name__ == "__main__":
    main()
