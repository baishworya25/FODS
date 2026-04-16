'''
this script performs a safe file copy operation. It prompts the user for a source 
and destination filename, checks if the destination already exists to prevent
overwrittung, and handles common file-related erroes (like missing files)
using a try except block. 
'''
import os

def copy_file():
    # Prompt user for file names
    in_file = input("Enter source file name: ")
    out_file = input("Enter destination file name: ")

    try:
        # Check if the destination file already exists to avoid accidental overwrite
        if os.path.exists(out_file):
            # Manually raise an error if the file exists
            raise FileExistsError(f"The fle '{out_file}' already exists.")
        
        # Open source for reading ('r') and destination for writing ('w')
        # Using 'with' ensures files are closed automatically even if an error occurs
        with open(in_file, 'r') as src, open(out_file, 'w') as dst:
            # Read the entire content of the source and write it to the destination
            dst.write(src.read())
        print("File copied successfully.")

    except FileNotFoundError: 
        # triggered if the 'in_file' does not exist
        print(f"Error: The source file '{in_file}' was not found.")
    except FileExistsError as e:
        # triggered by our manual raise statement above
        print(f"Error: {e}")
    except Exception as e:
        # catch-all for any other unexpected issues (permissions, disk space, etc.)
        print(f"An unexpected error occurred: {e}")

# Entry print of the script 
if __name__ == "__main__":
    copy_file()