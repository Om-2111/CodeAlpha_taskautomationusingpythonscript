import os
import shutil

# Paths
source_folder = r"C:\path\to\your\source\folder"
destination_folder = r"C:\path\to\your\destination\folder"

# Create destination folder if it doesn't exist
if not os.path.exists(destination_folder):
    os.makedirs(destination_folder)
    print(f"Created destination folder: {destination_folder}")

# Move all .jpg files
moved_files = 0
for filename in os.listdir(source_folder):
    if filename.lower().endswith(".jpg"):
        source_path = os.path.join(source_folder, filename)
        destination_path = os.path.join(destination_folder, filename)
        
        shutil.move(source_path, destination_path)
        moved_files += 1
        print(f"Moved: {filename}")

# Summary
if moved_files == 0:
    print("No .jpg files found in the source folder.")
else:
    print(f"✅ Successfully moved {moved_files} .jpg file(s) to {destination_folder}")
# End of script