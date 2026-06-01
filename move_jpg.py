import os
import shutil

source_folder = "images"
destination_folder = "jpg_files"

os.makedirs(destination_folder, exist_ok=True)

files = os.listdir(source_folder)

for file in files:
    if file.endswith(".jpg"):
        source_path = os.path.join(source_folder, file)
        destination_path = os.path.join(destination_folder, file)
        shutil.move(source_path, destination_path)

print("All .jpg files moved successfully")