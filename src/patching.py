
from pathlib import Path
from PIL import Image

# Patch configuration
IMAGE_SIZE = 512
PATCH_SIZE = 128

PATCHES_PER_ROW = IMAGE_SIZE // PATCH_SIZE
TOTAL_PATCHES = PATCHES_PER_ROW ** 2

SUPPORTED_FORMATS = {".png", ".jpg", ".jpeg", ".tif", ".tiff"}


def create_patches(input_folder, output_folder):

    input_folder = Path(input_folder)
    output_folder = Path(output_folder)

    output_folder.mkdir(parents=True, exist_ok=True)

    image_files = [
        p for p in input_folder.iterdir()
        if p.is_file() and p.suffix.lower() in SUPPORTED_FORMATS
    ]

    total_images = 0
    total_patches = 0

    for image_path in image_files:

        with Image.open(image_path) as image:

            # Keep grayscale images grayscale.
            # Convert color images to RGB.
            if image.mode in ("RGB", "RGBA"):
                image = image.convert("RGB")
            else:
                image = image.convert("L")

            if image.size != (IMAGE_SIZE, IMAGE_SIZE):
                print(
                    f"Skipped {image_path.name}: "
                    f"expected 512x512, got {image.size}"
                )
                continue

            image_patch_count = 0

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

                    patch.save(output_folder / patch_name)

                    image_patch_count += 1

            total_images += 1
            total_patches += image_patch_count

            print(
                f"{image_path.name}: "
                f"{image_patch_count} patches created"
            )

    print("\nProcessing completed!")
    print("Images processed:", total_images)
    print("Total patches created:", total_patches)


if __name__ == "__main__":

    project_dir = Path(__file__).resolve().parent.parent

    normal_input = project_dir / "Data" / "processed" / "Normal"
    stroke_input = project_dir / "Data" / "processed" / "Stroke"

    normal_output = project_dir / "Data" / "patches" / "Normal"
    stroke_output = project_dir / "Data" / "patches" / "Stroke"

    create_patches(normal_input, normal_output)
    create_patches(stroke_input, stroke_output)
