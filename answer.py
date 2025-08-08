# Creating an empty list
my_list = []

# Appending elements 10, 20, 30, 40
my_list.append(10)
my_list.append(20)
my_list.append(30)
my_list.append(40)

# Inserting value 15 at the second position (index 1)
my_list.insert(1, 15)

# Extending my_list with [50, 60, 70]
my_list.extend([50, 60, 70])

# Removing the last element
my_list.pop()

# Sorting my_list in ascending order
my_list.sort()

# Finding and print the index of value 30
index_30 = my_list.index(30)
print("Index of 30:", index_30)

# Printing the final list
print("Final list:", my_list)
