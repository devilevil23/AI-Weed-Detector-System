import os
import pandas as pd

# Define the base directory containing 'weed' and 'non_weed' subfolders
base_dir = os.path.join(os.path.dirname(__file__), "Dataset", "train")

# Map subfolder names to labels
label_map = {
    "weed": 1,
    "non_weed": 0
}

image_labels = []

# Loop through each subfolder
for folder_name, label in label_map.items():
    folder_path = os.path.join(base_dir, folder_name)
    if not os.path.exists(folder_path):
        print(f"Warning: Directory not found - {folder_path}")
        continue

    # Loop through all images in the subfolder
    for image_file in os.listdir(folder_path):
        if image_file.lower().endswith((".jpg", ".jpeg", ".png", ".bmp")):
            image_labels.append((f"{folder_name}/{image_file}", label))

# Save the image labels to a CSV file
df = pd.DataFrame(image_labels, columns=["image_filename", "label"])
df.to_csv("labels.csv", index=False)

print(f"Labeled {len(image_labels)} images successfully and saved to labels.csv!")
