import shutil
import os

# Copy file
shutil.copy("sample.txt", "backup.txt")
print("File copied.")

# Delete backup file
if os.path.exists("backup.txt"):
    os.remove("backup.txt")
    print("Backup deleted.")
else:
    print("File not found.")