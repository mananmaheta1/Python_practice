# Creating a tuple
my_tuple = ("apple", "banana", "cherry", "apple")
print("Original Tuple:", my_tuple)

# Accessing elements
print("First Element:", my_tuple[0])
print("Last Element:", my_tuple[-1])

# Counting occurrences
print("Count of 'apple':", my_tuple.count("apple"))

# Finding index
print("Index of 'banana':", my_tuple.index("banana"))

# Tuple is immutable – but you can convert it to a list to modify
temp_list = list(my_tuple)
temp_list.append("orange")
my_tuple = tuple(temp_list)
print("Tuple after adding 'orange':", my_tuple)
