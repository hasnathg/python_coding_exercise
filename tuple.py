# Example 1: Accessing elements of a tuple
# Access each item in a tuple
fruits = ("apple", "banana", "cherry")
for fruit in fruits:
    print("Fruit:", fruit)
else:
    print("All items printed.")


# Example 2: Checking if an item exists
# Check for an item in the tuple
fruits = ("apple", "banana", "cherry")
if "banana" in fruits:
    print("Banana is in the tuple.")
else:
    print("Banana not found.")


# Example 3: Tuple immutability
# Attempt to modify a tuple
colors = ("red", "blue", "green")
try_index = 1
if try_index < len(colors):
    print("Tuples are immutable. Cannot change:", colors[try_index])
else:
    print("Index out of range.")


# Example 4: Nested tuple access
# Access elements in nested tuple
nested = (1, 2, (3, 4))
if isinstance(nested[2], tuple):
    print("Nested element:", nested[2][0])
else:
    print("No nested tuple found.")


# Example 5: Using tuple in a while loop
# Print tuple items using while loop
colors = ("red", "blue", "green")
i = 0
while i < len(colors):
    print("Color:", colors[i])
    i += 1
else:
    print("Finished printing colors.")


# Example 6: Counting elements in a tuple
# Count how many times 'apple' occurs
fruits = ("apple", "banana", "apple", "cherry")
count = 0
for fruit in fruits:
    if fruit == "apple":
        count += 1
else:
    print("'Apple' occurs", count, "times.")


# Example 7: Comparing two tuples
# Compare two tuples
t1 = (1, 2, 3)
t2 = (1, 2, 3)
if t1 == t2:
    print("Tuples match.")
else:
    print("Tuples do not match.")


# Example 8: Finding the largest number in a tuple
# Find the largest number
nums = (3, 5, 9, 2)
largest = nums[0]
for n in nums:
    if n > largest:
        largest = n
else:
    print("Largest number:", largest)


# Example 9: Checking for empty tuple
# Check for empty tuple
t = ()
if len(t) == 0:
    print("Tuple is empty.")
else:
    print("Tuple has elements.")


# Example 10: Tuple unpacking
# Unpack tuple values
person = ("John", 25, "London")
if len(person) == 3:
    name, age, city = person
    print("Name:", name, "Age:", age, "City:", city)
else:
    print("Tuple does not have exactly 3 elements.")
