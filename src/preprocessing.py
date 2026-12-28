
from PIL import Image

from config import IMAGE_SIZE


def load_and_validate_image(image_path):

    try:

        with Image.open(image_path) as img:

            # Convert image mode
            if img.mode in ("RGB", "RGBA"):
                image = img.convert("RGB")
            else:
                image = img.convert("L")

            # Validate image dimensions
            if image.size != IMAGE_SIZE:

                print(
                    f"Invalid image size: {image_path.name}"
                    f" | Found: {image.size}"
                )

                return None

            return image.copy()

    except Exception as error:

        print(
            f"Unable to load {image_path.name}: {error}"
        )

        return None
