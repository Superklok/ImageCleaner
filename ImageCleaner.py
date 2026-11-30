# ================================================================
# 100% Commercially Usable Image Cleaning Python Script v1.4.0
# Author: Trevor Morin | Superklok Labs ➔ superklok.com
# ================================================================

import os
from PIL import Image

def strip_metadata(folder_path):
    # Create an output folder so you do not overwrite your original files
    output_folder = os.path.join(folder_path, "cleaned_images")
    if not os.path.exists(output_folder):
        os.makedirs(output_folder)
        
    # Supported image formats
    valid_extensions = ('.png', '.jpg', '.jpeg', '.webp')
    
    # Loop through all files in the directory
    for filename in os.listdir(folder_path):
        if filename.lower().endswith(valid_extensions):
            file_path = os.path.join(folder_path, filename)
            output_path = os.path.join(output_folder, filename)
            
            try:
                with Image.open(file_path) as img:
                    # Create a new image object using the raw pixel data
                    # This completely discards the original metadata chunks
                    data = list(img.getdata())
                    clean_img = Image.new(img.mode, img.size)
                    clean_img.putdata(data)
                    
                    # Save the new clean image
                    clean_img.save(output_path)
                    print(f"Cleaned: {filename}")
            except Exception as e:
                print(f"Failed to process {filename}: {e}")

if __name__ == "__main__":
    # Change '.' to a specific path like "C:/Users/Name/Pictures" if needed
    current_directory = "." 
    print("Starting metadata removal...")
    strip_metadata(current_directory)
    print("Done! Cleaned images are in the 'cleaned_images' folder.")