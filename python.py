my_list = []

# Append the elements 10, 20, 30, 40
my_list.append(10)
my_list.append(20)
my_list.append(30)
my_list.append(40)
print ("my list:", my_list)

# Step 3: Insert the value 15 at the second position (index 1)
my_list.insert(1, 15)
print("inserted list:", my_list)

# Step 4: Extend my_list with another list [50, 60, 70]
another_list = [50, 60, 70]
my_list.extend(another_list)
print("Extended:", my_list)

# Step 5: Remove the last element
my_list.pop(-1)
print("removed last element:", my_list)

# Step 6: Sort my_list in ascending order
my_list.sort()
print("Sorted list:", my_list)

# Step 7: Find and print the index of the value 30
index_of_30 = my_list.index(30)
print("Index of 30:", index_of_30)

# print the final list 
print("Final list:", my_list)
