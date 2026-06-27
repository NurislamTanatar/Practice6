from functools import reduce

numbers = [1, 2, 3, 4, 5]

# map()
doubled = list(map(lambda x: x * 2, numbers))
print("Map:", doubled)

# filter()
even = list(filter(lambda x: x % 2 == 0, numbers))
print("Filter:", even)

# reduce()
total = reduce(lambda x, y: x + y, numbers)
print("Reduce:", total)

# Other built-in functions
print("Length:", len(numbers))
print("Sum:", sum(numbers))
print("Min:", min(numbers))
print("Max:", max(numbers))
print("Sorted:", sorted(numbers, reverse=True))