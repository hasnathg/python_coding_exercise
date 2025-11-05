# Example 1: Adding items to a shopping list
# Add items to a list
shopping_list = []
items = ["milk", "bread", "eggs", "butter"]
i = 0
while i < len(items):
    shopping_list.append(items[i])
    print("Added:", items[i])
    i += 1
else:
    print("Shopping list complete:", shopping_list)


# Example 2: Checking if an item is in the list
# Check if an item exists
fruits = ["apple", "banana", "cherry"]
if "banana" in fruits:
    print("Item found in list.")
else:
    print("Item not in list.")


# Example 3: Removing items from a list
# Remove all items from the list
numbers = [1, 2, 3]
while numbers:
    removed = numbers.pop()
    print("Removed:", removed)
else:
    print("All items removed. List is empty:", numbers)


# Example 4: Counting occurrences of a number
# Count occurrences of 2
nums = [2, 3, 2, 4, 2]
count = 0
for n in nums:
    if n == 2:
        count += 1
else:
    print("2 appears", count, "times.")


# Example 5: Finding the maximum number
# Find the largest number using for-else
nums = [5, 12, 42, 3]
largest = nums[0]
for n in nums:
    if n > largest:
        largest = n
else:
    print("Largest number:", largest)


# Example 6: Sorting a list manually
# Sort numbers using a while loop (build a new sorted list)
nums = [3, 1, 4, 2]
sorted_list = []
while nums:
    m = nums[0]
    for x in nums:
        if x < m:
            m = x
    sorted_list.append(m)
    nums.remove(m)
else:
    print("Sorted list:", sorted_list)


# Example 7: Checking for duplicates
# Detect duplicates using for-else
nums = [1, 2, 3, 4, 3]
seen = set()
for n in nums:
    if n in seen:
        print("Duplicate found:", n)
        break
    seen.add(n)
else:
    print("No duplicates found.")


# Example 8: Reversing a list
# Reverse a list manually
nums = [1, 2, 3, 4]
rev = []
while nums:
    rev.append(nums.pop())
else:
    print("Reversed list:", rev)


# Example 9: Filtering even numbers
# Extract even numbers using for-else
nums = [1, 2, 3, 4, 5, 6]
evens = []
for n in nums:
    if n % 2 == 0:
        evens.append(n)
else:
    print("Even numbers:", evens)


# Example 10: Building a list of squares
# Generate squares of numbers 1 to 5
squares = []
n = 1
while n <= 5:
    squares.append(n * n)
    n += 1
else:
    print("Squares:", squares)
