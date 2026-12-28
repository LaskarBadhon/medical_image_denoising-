
from pathlib import Path

from config import (
    PATCH_SIZE,
    PATCHES_PER_ROW
)

from preprocessing import load_and_validate_image


def create_patches(image_paths, output_folder):

    output_folder = Path(output_folder)

    output_folder.mkdir(
        parents=True,
        exist_ok=True
    )

    processed_images = 0
    total_patches = 0
    skipped_images = 0

    for image_path in image_paths:

        image = load_and_validate_image(image_path)

        if image is None:
            skipped_images += 1
            continue

        for row in range(PATCHES_PER_ROW):

            for col in range(PATCHES_PER_ROW):

                left = col * PATCH_SIZE
                upper = row * PATCH_SIZE

                right = left + PATCH_SIZE
                lower = upper + PATCH_SIZE

                patch = image.crop(
                    (left, upper, right, lower)
                )

                patch_name = (
                    f"{image_path.stem}_"
                    f"r{row:02d}_c{col:02d}.png"
                )

                patch.save(
                    output_folder / patch_name
                )

                total_patches += 1

        processed_images += 1

    print("\nPatch generation completed!")
    print("Processed images:", processed_images)
    print("Generated patches:", total_patches)
    print("Skipped images:", skipped_images)

    return processed_images, total_patches, skipped_images
