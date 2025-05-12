from PIL import Image
import os

# Set the paths
input_folder = "textures"  # Folder where your original images are stored
output_folder = os.path.join(os.getcwd(), "upscaled_textures")  # Ensure output is in the current directory
scale_factor = 32  # Scale by 32 to turn 16x16 into 512x512

# Create the output folder if it doesn't exist
if not os.path.exists(output_folder):
    os.makedirs(output_folder)

# Iterate through the images in the folder and subfolders
for root, dirs, files in os.walk(input_folder):
    for file in files:
        if file.endswith(".png"):  # You can change this to .jpg or other image types
            # Construct full file paths
            input_image_path = os.path.join(root, file)
            print(f"Found image: {input_image_path}")  # Debugging line to check if images are found

            # Create the same subfolder structure in the output folder
            relative_path = os.path.relpath(root, input_folder)
            output_image_folder = os.path.join(output_folder, relative_path)
            if not os.path.exists(output_image_folder):
                os.makedirs(output_image_folder)
            output_image_path = os.path.join(output_image_folder, file)

            # Open the image
            with Image.open(input_image_path) as img:
                # If the image has an alpha channel (RGBA), preserve transparency
                if img.mode == 'RGBA':
                    # Resize while keeping transparency (RGBA mode)
                    img = img.convert('RGBA')
                else:
                    # Otherwise, convert to RGB (for non-transparent images)
                    img = img.convert('RGB')
                
                # Calculate new size
                new_size = (img.width * scale_factor, img.height * scale_factor)
                # Upscale the image using nearest-neighbor resampling
                upscaled_img = img.resize(new_size, Image.NEAREST)
                # Save the upscaled image
                upscaled_img.save(output_image_path)

                print(f"Saving to: {output_image_path}")  # Debugging line to see where it's saving

print("Batch upscaling complete!")