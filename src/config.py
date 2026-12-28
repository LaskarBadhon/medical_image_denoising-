
from pathlib import Path

# Main project directory
PROJECT_DIR = Path(__file__).resolve().parent.parent

# Dataset directories
DATA_DIR = PROJECT_DIR / "Data"

RAW_DIR = DATA_DIR / "Raw"
PROCESSED_DIR = DATA_DIR / "Processed"
PATCHES_DIR = DATA_DIR / "Patches"

# Image configuration
IMAGE_SIZE = (512, 512)
PATCH_SIZE = 128

# Patch configuration
PATCHES_PER_ROW = 4
TOTAL_PATCHES_PER_IMAGE = 16

# Random selection
SAMPLES_PER_CLASS = 100
RANDOM_SEED = 42

# Supported image formats
SUPPORTED_FORMATS = {
    ".png",
    ".jpg",
    ".jpeg",
    ".tif",
    ".tiff"
}
