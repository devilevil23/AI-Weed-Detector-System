"""
Configuration file for WeedWatch AI Weed Detector
Contains all paths and settings in one place for easy management
"""
import os

# Base directory (project root)
BASE_DIR = os.path.dirname(os.path.abspath(__file__))

# Model paths
MODEL_DIR = os.path.join(BASE_DIR, "models")
MODEL_PATH = os.path.join(MODEL_DIR, "trained-model.h5")

# Dataset paths
DATASET_DIR = os.path.join(BASE_DIR, "Dataset")
TRAIN_DIR = os.path.join(DATASET_DIR, "train")
TRAIN_IMAGES_DIR = os.path.join(DATASET_DIR, "train_images")
WEED_DIR = os.path.join(TRAIN_DIR, "weed")
NON_WEED_DIR = os.path.join(TRAIN_DIR, "non_weed")

# Labels
LABELS_CSV = os.path.join(DATASET_DIR, "labels.csv")

# Output paths
OUTPUT_DIR = os.path.join(BASE_DIR, "output")
BATCH_PREDICTIONS_CSV = os.path.join(OUTPUT_DIR, "batch_predictions.csv")
VIDEO_OUTPUT = os.path.join(OUTPUT_DIR, "detected_output.mp4")

# Model settings
IMAGE_SIZE = (128, 128)
CLASS_NAMES = ["non-weed", "weed"]  # 0=non-weed, 1=weed

# Create directories if they don't exist
os.makedirs(OUTPUT_DIR, exist_ok=True)
os.makedirs(MODEL_DIR, exist_ok=True)
os.makedirs(DATASET_DIR, exist_ok=True)