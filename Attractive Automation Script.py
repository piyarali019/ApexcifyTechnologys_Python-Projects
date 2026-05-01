import os
import shutil

# ✅ Use REAL folder path (VERY IMPORTANT)
source = r"C:\Users\User\Desktop\Task of Apecify Technology"
destination = r"C:\Users\User\Desktop\Task of Apecify Technology\jpg_files"

# Check source exists
if not os.path.exists(source):
    print("❌ Source folder not found!")
    exit()

# Create destination folder
if not os.path.exists(destination):
    os.makedirs(destination)

count = 0

for file in os.listdir(source):
    if file.lower().endswith(".jpg"):
        shutil.move(os.path.join(source, file),
                    os.path.join(destination, file))
        count += 1

print(f"✅ {count} JPG files moved successfully!")