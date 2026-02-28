import os
import subprocess
from pathlib import Path
import tkinter as tk
from tkinter import filedialog, messagebox, simpledialog
from rembg import remove
from PIL import Image
from pillow_heif import register_heif_opener

# Enable HEIC/HEIF support for Pillow
register_heif_opener()

# Supported formats (case-insensitive check)
supported_formats = ('.jpg', '.jpeg', '.png', '.heic')

def get_input_path():
    """Prompt user via GUI to select a file or folder for background removal."""
    root = tk.Tk()
    root.withdraw()  # Hide the root window
    root.attributes('-topmost', True)  # Keep dialog on top
    
    # Ask if user wants to process a file or folder
    choice = messagebox.askyesno(
        "Select Input Type",
        "Process a single file?\n\nYes = Single File\nNo = Entire Folder"
    )
    
    if choice:  # Single file
        file_path = filedialog.askopenfilename(
            title="Select an image file",
            filetypes=[
                ("Image Files", "*.jpg *.jpeg *.png *.heic *.JPG *.JPEG *.PNG *.HEIC"),
                ("All Files", "*.*")
            ]
        )
        if file_path:
            return [Path(file_path)]
        else:
            messagebox.showerror("Error", "No file selected.")
            root.destroy()
            return None
    else:  # Folder
        folder_path = filedialog.askdirectory(title="Select a folder containing images")
        if folder_path:
            path = Path(folder_path)
            files = sorted([f for f in path.iterdir() if f.suffix.lower() in supported_formats])
            if not files:
                messagebox.showerror("Error", "No supported image files found in the selected folder.")
                root.destroy()
                return None
            return files
        else:
            messagebox.showerror("Error", "No folder selected.")
            root.destroy()
            return None

def get_output_folder():
    """Prompt user via GUI to specify output folder."""
    root = tk.Tk()
    root.withdraw()  # Hide the root window
    root.attributes('-topmost', True)  # Keep dialog on top
    
    folder_path = filedialog.askdirectory(title="Select output folder for processed images")
    
    if folder_path:
        output_path = Path(folder_path)
        try:
            output_path.mkdir(parents=True, exist_ok=True)
            root.destroy()
            return output_path
        except Exception as e:
            messagebox.showerror("Error", f"Cannot create folder: {e}")
            root.destroy()
            return None
    else:
        messagebox.showerror("Error", "No output folder selected.")
        root.destroy()
        return None

# Get user inputs via GUI
root = tk.Tk()
root.withdraw()
root.attributes('-topmost', True)

input_files = get_input_path()
if input_files is None:
    root.destroy()
    exit()

output_dir = get_output_folder()
if output_dir is None:
    root.destroy()
    exit()

root.destroy()

total = len(input_files)

print("=" * 50)
print("🚀 Starting background removal...\n")

for i, input_path in enumerate(input_files, start=1):
    base_name = input_path.stem
    output_path = output_dir / f"{base_name}_nobg.png"

    print(f"[{i}/{total}] Processing: {input_path.name}")

    try:
        # Open and process image
        image = Image.open(input_path)
        output = remove(image)
        output.save(output_path)

        print(f"✅ Saved: {output_path}")

    except Exception as e:
        print(f"❌ Error processing {input_path.name}: {e}")

print("\n" + "=" * 50)
print("🎉 All done!")

# Show completion message and open folder
root = tk.Tk()
root.withdraw()
root.attributes('-topmost', True)

messagebox.showinfo(
    "Success",
    f"Background removal complete!\n\n{total} image(s) processed.\n\nOutput folder will now open in Finder."
)

root.destroy()

subprocess.run(["open", str(output_dir)])
