import os
from PIL import Image

# --- Configuration ---
input_folder = "input_images"     # Folder containing original images
output_folder = "resized_images"  # Folder to save resized images
resize_to = (800, 600)            # New size: (width, height)
output_format = "JPEG"            # Options: "JPEG", "PNG", etc.

# Create output directory if it doesn't exist
os.makedirs(output_folder, exist_ok=True)

# Supported image extensions
image_extensions = ('.jpg', '.jpeg', '.png', '.bmp', '.gif', '.tiff')

# --- Main Logic ---
for filename in os.listdir(input_folder):
    if filename.lower().endswith(image_extensions):
        try:
            # Open image
            img_path = os.path.join(input_folder, filename)
            with Image.open(img_path) as img:
                # Resize image
                img_resized = img.resize(resize_to)

                # Prepare output file path
                base_name = os.path.splitext(filename)[0]
                output_filename = f"{base_name}.{output_format.lower()}"
                output_path = os.path.join(output_folder, output_filename)

                # Save resized image
                img_resized.save(output_path, output_format)
                print(f"Resized and saved: {output_filename}")
        except Exception as e:
            print(f"Error processing {filename}: {e}")
