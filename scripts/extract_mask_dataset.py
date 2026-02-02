import zipfile
import os

ZIP_PATH = "datasets/archive.zip"
EXTRACT_TO = "datasets/raw_mask"

os.makedirs(EXTRACT_TO, exist_ok=True)

with zipfile.ZipFile(ZIP_PATH, 'r') as zip_ref:
    zip_ref.extractall(EXTRACT_TO)

print("✅ Dataset extracted to datasets/raw_mask")
