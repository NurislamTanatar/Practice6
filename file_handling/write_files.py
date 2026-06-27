# Creating and writing to a file

with open("sample.txt", "w") as file:
    file.write("Python File Handling\n")
    file.write("First line\n")

# Appending new text

with open("sample.txt", "a") as file:
    file.write("Second line\n")
    file.write("Third line\n")

print("Data written successfully.")