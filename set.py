# Example 1: Creating a set of unique items
# Create a set with duplicates to see uniqueness
fruits = {"apple", "banana", "apple", "orange"}
if len(fruits) == 3:
    print(fruits)
else:
    print("Size mismatch.")


# Example 2: Adding elements to a set
# Add elements to a set
numbers = set()
to_add = [1, 2, 3]
i = 0
while i < len(to_add):
    numbers.add(to_add[i])
    i += 1
else:
    print("Final set:", numbers)


# Example 3: Checking if an element exists
# Check if an item exists in a set
fruits = {"apple", "banana", "cherry"}
if "banana" in fruits:
    print("banana is in the set.")
else:
    print("banana not found.")


# Example 4: Removing elements from a set
# Remove all elements from a set
colors = {"red", "blue"}
while colors:
    colors.pop()
else:
    print("All items removed. Set is empty.")


# Example 5: Finding the union of two sets
# Union of two sets
set1 = {"apple", "banana"}
set2 = {"cherry", "banana", "orange"}
union_set = set1 | set2
if len(union_set) == 4:
    print(union_set)
else:
    print("Union size mismatch.")


# Example 6: Finding the intersection of sets
# Intersection of sets
set1 = {"apple", "banana"}
set2 = {"banana", "cherry"}
common = set1 & set2
if common:
    print(common)
else:
    print("No common elements.")


# Example 7: Difference between two sets
# Difference between two sets
set1 = {"apple", "banana"}
set2 = {"banana", "cherry"}
diff = set1 - set2
if diff:
    print(diff)
else:
    print("No difference found.")


# Example 8: Iterating through a set
# Iterate through set elements
items = {"pen", "book", "pencil"}
for item in items:
    print(item)
else:
    print("All elements printed.")


# Example 9: Checking if a set is empty
# Check if a set is empty
empty_set = set()
if not empty_set:
    print("Set is empty.")
else:
    print("Set has elements.")


# Example 10: Removing duplicates from a list using a set
# Remove duplicates from a list using set
nums = [1, 2, 2, 3, 4, 4]
unique_nums = list(set(nums))
if len(unique_nums) == 4:
    print(unique_nums)
else:
    print("Unexpected number of unique elements.")
