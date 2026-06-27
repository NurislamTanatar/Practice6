import os

os.makedirs("Practice/Test", exist_ok=True)

print("Current directory:")
print(os.getcwd())

print("\nFiles and folders:")
print(os.listdir())