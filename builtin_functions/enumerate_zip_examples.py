names = ["Alice", "Bob", "Charlie"]
ages = [20, 21, 22]

print("Enumerate:")
for index, name in enumerate(names):
    print(index, name)

print("\nZip:")
for name, age in zip(names, ages):
    print(name, age)

# Type conversion
number = "100"

print(type(number))

number = int(number)

print(type(number))