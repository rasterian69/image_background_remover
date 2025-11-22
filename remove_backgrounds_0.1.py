import os
import subprocess
from rembg import remove
from PIL import Image
from pillow_heif import register_heif_opener

# Enable HEIC/HEIF support for Pillow
register_heif_opener()

# Input and output directories
input_dir = "/Users/kevinkhan/Library/CloudStorage/OneDrive-na/KB/Education/python/JHoP background_remover/input"
output_dir = "/Users/kevinkhan/Library/CloudStorage/OneDrive-na/KB/Education/python/JHoP background_remover/output"

# Create output folder if it doesn't exist
os.makedirs(output_dir, exist_ok=True)

# Supported formats
supported_formats = ('.jpg', '.jpeg', '.png', '.heic', '.HEIC')

# Get list of image files
files = [f for f in os.listdir(input_dir) if f.endswith(supported_formats)]
total = len(files)

if total == 0:
    print("⚠️ No image files found in input directory.")
else:
    print(f"Found {total} image(s). Starting background removal...")

for i, filename in enumerate(files, start=1):
    input_path = os.path.join(input_dir, filename)
    base_name, _ = os.path.splitext(filename)
    output_path = os.path.join(output_dir, base_name + "_nobg.png")

    print(f"[{i}/{total}] Processing: {filename}")

    try:
        # Open the image (works for HEIC, JPEG, PNG, etc.)
        image = Image.open(input_path)
        # Remove background using AI
        output = remove(image)
        # Save result as PNG (with transparency)
        output.save(output_path)
        print(f"✅ Saved: {output_path}")
    except Exception as e:
        print(f"❌ Error processing {filename}: {e}")

print("🎉 All done! Opening output folder in Finder...")

# Open the output folder in Finder
subprocess.run(["open", output_dir])
