import shutil
import os

os.makedirs("Copies", exist_ok=True)

if os.path.exists("../file_handling/sample.txt"):
    shutil.copy("../file_handling/sample.txt", "Copies/sample_copy.txt")
    print("File copied to Copies folder.")