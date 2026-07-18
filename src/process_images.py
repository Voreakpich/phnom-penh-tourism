import os
import glob

# pyrefly: ignore [missing-import]
from PIL import Image

photo_dir = r"c:\Users\MSI\.gemini\antigravity\scratch\phnom_penh_tourism\photos\photo"
assets_dir = r"c:\Users\MSI\.gemini\antigravity\scratch\phnom_penh_tourism\ui\assets"

os.makedirs(assets_dir, exist_ok=True)

def process_corner():
    files = glob.glob(os.path.join(photo_dir, "*Golden*"))
    if not files:
        files = glob.glob(os.path.join(photo_dir, "*removebg*"))
    if not files:
        files = glob.glob(os.path.join(photo_dir, "download (54).jpg"))
        
    if files:
        corner_file = files[0]
        print(f"Found corner image: {corner_file}")
        
        output_path = os.path.join(assets_dir, "corner.png")
        
        # Just copy and convert to PNG (it already has its background removed based on the filename)
        img = Image.open(corner_file)
        img.save(output_path)
        print("Copied corner image.")
    else:
        print("No corner image found.")

def copy_other_images():
    jpgs = glob.glob(os.path.join(photo_dir, "*.jpg"))
    # Filter out download(54) as it might be corner
    jpgs = [j for j in jpgs if "download" not in j]
    
    targets = ["palace.png", "city.png", "culture.png", "night.png", "river.png"]
    
    for i, target in enumerate(targets):
        if i < len(jpgs):
            # Just copy and rename to .png so the HTML works
            # We open with PIL and save as PNG
            img = Image.open(jpgs[i])
            img.save(os.path.join(assets_dir, target))
            print(f"Saved {jpgs[i]} as {target}")

if __name__ == "__main__":
    process_corner()
    copy_other_images()
