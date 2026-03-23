#!/usr/bin/env python3
"""
Model Retraining Script
Helps retrain the model with proper bias correction
"""

import os
import numpy as np
import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.utils import class_weight
from tensorflow.keras.models import Sequential
from tensorflow.keras.layers import Conv2D, MaxPooling2D, Flatten, Dense, Dropout, BatchNormalization
from tensorflow.keras.preprocessing.image import ImageDataGenerator
from tensorflow.keras.utils import to_categorical
from tensorflow.keras.callbacks import EarlyStopping, ReduceLROnPlateau
import cv2

from config import *

def create_improved_model():
    """Create an improved CNN model with better architecture"""
    model = Sequential([
        # First block
        Conv2D(32, (3, 3), activation='relu', input_shape=(128, 128, 3)),
        BatchNormalization(),
        Conv2D(32, (3, 3), activation='relu'),
        MaxPooling2D(2, 2),
        Dropout(0.25),
        
        # Second block
        Conv2D(64, (3, 3), activation='relu'),
        BatchNormalization(),
        Conv2D(64, (3, 3), activation='relu'),
        MaxPooling2D(2, 2),
        Dropout(0.25),
        
        # Third block
        Conv2D(128, (3, 3), activation='relu'),
        BatchNormalization(),
        Conv2D(128, (3, 3), activation='relu'),
        MaxPooling2D(2, 2),
        Dropout(0.25),
        
        # Classifier
        Flatten(),
        Dense(512, activation='relu'),
        BatchNormalization(),
        Dropout(0.5),
        Dense(256, activation='relu'),
        Dropout(0.5),
        Dense(2, activation='softmax')  # 2 classes: non-weed, weed
    ])
    
    model.compile(
        optimizer='adam',
        loss='categorical_crossentropy',
        metrics=['accuracy']
    )
    
    return model

def load_and_preprocess_data():
    """Load and preprocess training data"""
    print("📂 Loading training data...")
    
    # Check if directories exist
    if not os.path.exists(WEED_DIR) or not os.path.exists(NON_WEED_DIR):
        print(f"❌ Training directories not found:")
        print(f"   Weed dir: {WEED_DIR}")
        print(f"   Non-weed dir: {NON_WEED_DIR}")
        print("   Please create these directories and add training images.")
        return None, None, None, None
    
    images = []
    labels = []
    
    # Load weed images
    weed_count = 0
    if os.path.exists(WEED_DIR):
        for filename in os.listdir(WEED_DIR):
            if filename.lower().endswith(('.png', '.jpg', '.jpeg')):
                img_path = os.path.join(WEED_DIR, filename)
                img = cv2.imread(img_path)
                if img is not None:
                    img = cv2.resize(img, IMAGE_SIZE)
                    img = cv2.cvtColor(img, cv2.COLOR_BGR2RGB)
                    img = img.astype('float32') / 255.0
                    images.append(img)
                    labels.append(1)  # weed
                    weed_count += 1
    
    # Load non-weed images
    non_weed_count = 0
    if os.path.exists(NON_WEED_DIR):
        for filename in os.listdir(NON_WEED_DIR):
            if filename.lower().endswith(('.png', '.jpg', '.jpeg')):
                img_path = os.path.join(NON_WEED_DIR, filename)
                img = cv2.imread(img_path)
                if img is not None:
                    img = cv2.resize(img, IMAGE_SIZE)
                    img = cv2.cvtColor(img, cv2.COLOR_BGR2RGB)
                    img = img.astype('float32') / 255.0
                    images.append(img)
                    labels.append(0)  # non-weed
                    non_weed_count += 1
    
    if len(images) == 0:
        print("❌ No training images found!")
        return None, None, None, None
    
    print(f"📊 Loaded {weed_count} weed images and {non_weed_count} non-weed images")
    
    # Check for class imbalance
    if weed_count == 0 or non_weed_count == 0:
        print("❌ Missing one class of images! Need both weed and non-weed samples.")
        return None, None, None, None
    
    ratio = max(weed_count, non_weed_count) / min(weed_count, non_weed_count)
    if ratio > 3:
        print(f"⚠️  Class imbalance detected! Ratio: {ratio:.1f}:1")
        print("   Consider balancing your dataset for better results.")
    
    # Convert to numpy arrays
    X = np.array(images)
    y = to_categorical(labels, 2)
    
    # Split data
    X_train, X_test, y_train, y_test = train_test_split(
        X, y, test_size=0.2, random_state=42, stratify=labels
    )
    
    print(f"✅ Data split: {len(X_train)} training, {len(X_test)} testing samples")
    
    return X_train, X_test, y_train, y_test

def train_model():
    """Train the improved model"""
    print("🚀 Starting model training...")
    
    # Load data
    X_train, X_test, y_train, y_test = load_and_preprocess_data()
    if X_train is None:
        return False
    
    # Create model
    model = create_improved_model()
    print("✅ Model created")
    
    # Calculate class weights to handle imbalance
    y_labels = np.argmax(y_train, axis=1)
    class_weights = class_weight.compute_class_weight(
        class_weight='balanced',
        classes=np.unique(y_labels),
        y=y_labels
    )
    class_weights_dict = dict(enumerate(class_weights))
    print(f"📊 Class weights: {class_weights_dict}")
    
    # Data augmentation
    datagen = ImageDataGenerator(
        rotation_range=30,
        width_shift_range=0.2,
        height_shift_range=0.2,
        horizontal_flip=True,
        vertical_flip=True,
        zoom_range=0.2,
        shear_range=0.2,
        fill_mode='nearest'
    )
    datagen.fit(X_train)
    
    # Callbacks
    callbacks = [
        EarlyStopping(patience=10, restore_best_weights=True),
        ReduceLROnPlateau(patience=5, factor=0.5, min_lr=1e-7)
    ]
    
    # Train model
    print("🏋️ Training model...")
    history = model.fit(
        datagen.flow(X_train, y_train, batch_size=32),
        epochs=100,
        validation_data=(X_test, y_test),
        class_weight=class_weights_dict,
        callbacks=callbacks,
        verbose=1
    )
    
    # Evaluate model
    print("📊 Evaluating model...")
    test_loss, test_acc = model.evaluate(X_test, y_test, verbose=0)
    print(f"✅ Test accuracy: {test_acc:.4f}")
    
    # Save model
    backup_path = MODEL_PATH.replace('.h5', '_backup.h5')
    if os.path.exists(MODEL_PATH):
        os.rename(MODEL_PATH, backup_path)
        print(f"📦 Old model backed up to: {backup_path}")
    
    model.save(MODEL_PATH)
    print(f"💾 New model saved to: {MODEL_PATH}")
    
    return True

def main():
    print("🌿 WeedWatch Model Retraining Tool")
    print("=" * 50)
    
    # Check if training data exists
    print("🔍 Checking training data...")
    
    if not os.path.exists(TRAIN_DIR):
        print(f"❌ Training directory not found: {TRAIN_DIR}")
        print("📁 Please create the following structure:")
        print(f"   {TRAIN_DIR}/")
        print(f"   ├── weed/        (add weed images here)")
        print(f"   └── non_weed/    (add non-weed images here)")
        return
    
    # Start training
    if train_model():
        print("\n🎉 Training completed successfully!")
        print("💡 Tips for better results:")
        print("   • Use diverse, high-quality images")
        print("   • Ensure balanced dataset (equal weed/non-weed)")
        print("   • Validate results with test images")
    else:
        print("\n❌ Training failed. Check error messages above.")

if __name__ == "__main__":
    main()