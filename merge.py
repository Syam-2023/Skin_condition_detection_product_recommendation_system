import os
import shutil

# Define the paths to your two image folders
# IMPORTANT: Use 'r' before the string to create a raw string.
source_dir1 = r'C:\Users\kunde\Downloads\Skin\HAM10000_images_part_1'
source_dir2 = r'C:\Users\kunde\Downloads\Skin\HAM10000_images_part_2'

# Define the path for the combined directory
destination_dir = r'C:\Users\kunde\Downloads\Skin\HAM10000_images_combined'

# Create the destination directory if it doesn't exist
if not os.path.exists(destination_dir):
    os.makedirs(destination_dir)

# Function to move all files from a source to a destination directory
def move_files(source, destination):
    for filename in os.listdir(source):
        source_path = os.path.join(source, filename)
        destination_path = os.path.join(destination, filename)
        
        # Check if the file is a file and not a subdirectory
        if os.path.isfile(source_path):
            try:
                # Move the file to the destination
                shutil.move(source_path, destination_path)
                print(f"Moved: {filename}")
            except shutil.Error as e:
                # Handle cases where the file already exists in the destination
                print(f"File already exists, skipping: {filename}")

# Call the function to move files from both source directories
move_files(source_dir1, destination_dir)
move_files(source_dir2, destination_dir)

print("\nAll files have been merged.")