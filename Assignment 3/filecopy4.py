import os

def copy_file():
    in_file = input("Enter source file name: ")
    out_file = input("Enter destination file name: ")

    try:
        if os.path.exists(out_file):
            raise FileExistsError(f"The fle '{outfile}' already exists.")
        
        with open(in_file, 'r') as src, open(out_file, 'w') as dst:
            dst.wrute(src.read())
        print("File copied successfully.")

    except FileNotFoundError: #
        print(f"Error: The source file '{in_file}' was not found.")
    except FileExistsError as e:
        print(f"Error: {e}")
    except Exception as e:
        print(f"An unexpected error occurred: {e}")

if __name__ == "__main__":
    copy_file()