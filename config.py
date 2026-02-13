"""Configuration settings for Resume Evaluator"""

import os

# App settings
APP_NAME = "AI Resume Evaluator"
APP_VERSION = "1.0.0"
APP_ICON = "📄"

# File paths
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
ASSETS_DIR = os.path.join(BASE_DIR, "assets")
RECORDINGS_DIR = os.path.join(BASE_DIR, "recordings")

# Create directories if they don't exist
os.makedirs(ASSETS_DIR, exist_ok=True)
os.makedirs(RECORDINGS_DIR, exist_ok=True)

# Analysis settings
MIN_KEYWORD_LENGTH = 3
MAX_KEYWORDS = 50
MATCH_THRESHOLD = 70  # Percentage

# UI settings
THEME_COLOR = "#4CAF50"
BACKGROUND_COLOR = "#f0f2f6"