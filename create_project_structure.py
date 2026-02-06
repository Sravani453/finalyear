import os

# Base project folder
base_dir = "Helmet_Detection_Project"

# List of folders to create
folders = [
    "dataset/images/train",
    "dataset/images/val",
    "dataset/labels/train",
    "dataset/labels/val",
    "test_images",
    "runs/detect/train/weights"
]

# List of files to create
files = [
    "dataset/data.yaml",
    "helmet_detection.py",
    "train_model.py",
    "requirements.txt",
    "README.md"
]

# Create base directory
os.makedirs(base_dir, exist_ok=True)

# Create folders
for folder in folders:
    path = os.path.join(base_dir, folder)
    os.makedirs(path, exist_ok=True)

# Create empty files
for file in files:
    path = os.path.join(base_dir, file)
    if not os.path.exists(path):
        open(path, "w").close()

print("✅ Helmet Detection Project structure created successfully!")
