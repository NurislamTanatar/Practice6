with open("sample.txt", "r") as file:
    print("Using read():")
    print(file.read())

with open("sample.txt", "r") as file:
    print("\nUsing readline():")
    print(file.readline())

with open("sample.txt", "r") as file:
    print("\nUsing readlines():")
    print(file.readlines())