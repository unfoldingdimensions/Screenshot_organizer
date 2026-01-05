"""Configuration settings for the Screenshot Organizer."""
import os
from pathlib import Path

# Get user's home directory
USER_HOME = Path.home()

# Source directory (Windows default Screenshots folder)
SOURCE_DIR = USER_HOME / "Pictures" / "Screenshots"

# Destination directory
DEST_DIR = USER_HOME / "Pictures" / "OrganizedScreenshots"

# Supported image file extensions
IMAGE_EXTENSIONS = {'.png', '.jpg', '.jpeg', '.gif', '.bmp', '.webp', '.tiff', '.tif'}

# Last run timestamp file location
TIMESTAMP_FILE = Path(__file__).parent / ".last_run_timestamp"

# Screenshot naming prefix
SCREENSHOT_PREFIX = "Screenshot"

