# Image Background Remover

A user-friendly macOS application that removes backgrounds from images using AI. This script features an intuitive GUI interface for flexible batch or single image processing.

## Purpose

This tool streamlines the background removal process with a native macOS interface. Users can process individual images or entire folders using AI-powered background detection without command-line configuration.

## Key Features

✨ **GUI-Based Interface**
- Native macOS file and folder selection dialogs
- No command-line configuration needed
- Intuitive prompts guide users through each step

🖼️ **Flexible Processing**
- Process a single image or entire folders at once
- Supports multiple image formats: JPEG, PNG, HEIC
- Automatic format detection (case-insensitive)

⚡ **Smart Processing**
- AI-powered background removal (U²-Net via rembg)
- Progress tracking in terminal during processing
- All processed images save to a single output folder
- Transparent PNG output format

💾 **Seamless Integration**
- Output folder automatically opens in Finder
- Processed files named with `_nobg.png` suffix
- Creates output folder if it doesn't exist

## System Requirements

- **OS**: macOS (10.14 or later recommended)
- **Python**: 3.7 or higher
- **Processor**: Apple Silicon or Intel (onnxruntime-silicon recommended for M1/M2/M3 Macs)

## Installation

### Step 1: Install Dependencies

```bash
pip install pillow pillow-heif rembg
```

**For Apple Silicon Macs (M1/M2/M3), also install:**
```bash
pip install onnxruntime-silicon
```

**For Intel Macs:**
```bash
pip install onnxruntime
```

### Complete Installation
```bash
pip install pillow pillow-heif rembg onnxruntime-silicon
```

## Usage

Run the script from the terminal:

```bash
python3 image_background_remover.py
```

### Workflow

1. **Select Input Type** - Choose single file or folder
   - Dialog asks: "Process a single file?"
   - Yes → Select one image
   - No → Select folder with multiple images

2. **Choose Input** - Browse and select your image(s) using native macOS file picker

3. **Select Output Location** - Choose where to save processed images
   - Folder creates automatically if needed

4. **Processing** - Script processes image(s)
   - Terminal shows progress: `[1/5] Processing: photo.jpg`
   - Each completed save shown: `✅ Saved: /path/to/output/photo_nobg.png`

5. **Completion** - Success dialog appears
   - Output folder automatically opens in Finder

## Supported Image Formats

- **JPEG** (.jpg, .jpeg)
- **PNG** (.png)
- **HEIC** (.heic) - Apple's modern image format

## File Output

**Output Format**: PNG with transparent background  
**Naming Convention**: `{original_filename}_nobg.png`

### Examples:
- Input: `vacation.jpg` → Output: `vacation_nobg.png`
- Input: `photo.heic` → Output: `photo_nobg.png`
- Input: `image.png` → Output: `image_nobg.png`

## How It Works

1. Creates native macOS dialogs for user input
2. Validates selected files and formats
3. Opens each image using PIL (Pillow)
4. Applies rembg AI model to remove backgrounds
5. Saves output as transparent PNG files
6. Displays progress in terminal with status indicators
7. Opens completed output folder in Finder

## Troubleshooting

| Issue | Solution |
|-------|----------|
| "No supported image files found" | Ensure images are in JPG, PNG, or HEIC format |
| Dialogs not appearing | Ensure tkinter is available (usually included with Python) |
| Permission denied | Check write permissions for output folder location |
| Processing hangs | Large images may take time. Check terminal for progress updates |
| onnxruntime errors | Install correct version: `onnxruntime-silicon` for Apple Silicon, `onnxruntime` for Intel |

## Performance Notes

- **Processing Time**: Varies by image resolution and system performance
- **Memory**: Large images (4K+) may require more RAM
- **Apple Silicon**: Optimized for M1/M2/M3 with onnxruntime-silicon
- **Batch Processing**: Multiple images process sequentially

## Version

**Current Version**: 0.0 (Alpha)  
**Last Updated**: February 2026

## Notes

- The script will not overwrite existing files—unique output names are required
- Background removal accuracy depends on image complexity and contrast
- All processing is local; no data is sent to external servers
- HEIC support requires pillow-heif library